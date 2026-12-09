"""Reusable extraction primitives adapted from llm_paper_analysis/extraction/run.py."""
import csv
import io
import json
import os
import re
import subprocess


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def needs_ocr(text):
    """Flag obvious missing or corrupted native text, not all OCR needs."""
    return (not text.strip() or bool(re.search(r'\(cid:\d+\)', text)) or '\ufffd' in text
            or sum(ord(c) < 32 and c not in '\r\n\t' for c in text) / max(1, len(text)) > .1)

def word_lines(words):
    """Cluster words by baseline; preserve bounding boxes and word evidence."""
    groups = []
    for w in sorted(words, key=lambda w: (w['top'], w['x0'])):
        group = next((g for g in reversed(groups[-4:]) if abs(g[0]['top']-w['top']) <= 3), None)
        if group is None:
            groups.append([w])
        else:
            group.append(w)
    result = []
    for i, group in enumerate(groups):
        group.sort(key=lambda w: w['x0'])
        result.append({'line_id': f'l{i:04d}', 'text': ' '.join(w['text'] for w in group),
                       'bbox': [min(w['x0'] for w in group), min(w['top'] for w in group),
                                max(w['x1'] for w in group), max(w['bottom'] for w in group)]})
    return result


def ocr_page(n, image_path, tesseract, dpi, native, cache_file, psm=3):
    try:
        proc = subprocess.run([tesseract, str(image_path), 'stdout', '-l', 'eng', '--dpi', str(dpi),
                               '--psm', str(psm), 'tsv'], capture_output=True, timeout=180,
                              env={**os.environ, 'OMP_THREAD_LIMIT': '1'})
        tsv = proc.stdout.decode('utf-8', errors='replace')
        image_path.with_suffix(f'.psm{psm}.tsv').write_text(tsv, encoding='utf-8')
        image_path.with_suffix(f'.psm{psm}.stderr.txt').write_bytes(proc.stderr)
        if proc.returncode:
            raise RuntimeError(f'Tesseract exit {proc.returncode}')
        scale = 72 / dpi
        words = []
        for row in csv.DictReader(io.StringIO(tsv), delimiter='\t', quoting=csv.QUOTE_NONE):
            if row.get('level') != '5' or not row.get('text', '').strip():
                continue
            x, y, w, h = (int(row[k]) * scale for k in ('left', 'top', 'width', 'height'))
            words.append({'text': row['text'], 'x0': x, 'top': y, 'x1': x+w, 'bottom': y+h,
                          'confidence': float(row['conf']), 'ocr_block': row['block_num'],
                          'ocr_paragraph': row['par_num'], 'ocr_line': row['line_num']})
        # Geometry-based clustering assumes a simple single-column layout.
        lines = word_lines(words)
        text = '\n'.join(x['text'] for x in lines)
        issues = ['ocr_requires_visual_review']
        if not words:
            issues.append('no_ocr_text_blankness_unverified')
        if any(w['confidence'] < 60 for w in words):
            issues.append('low_confidence_ocr_words')
        result = {**native, 'method': f'tesseract_eng_psm{psm}', 'ocr_psm': psm, 'lines': lines, 'text': text,
                  'ocr_words': words, 'issues': issues}
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.TimeoutExpired) as exc:
        result = {**native, 'method': 'unresolved', 'lines': [], 'text': '',
                  'issues': ['ocr_failed', str(exc)]}
    save(image_path.with_suffix(f'.ocr-psm{psm}.json'), result)
    save(cache_file, result)
    return result
