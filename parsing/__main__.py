"""Extract PDF page text or OCR a local image into a new output directory."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

from .core import needs_ocr, ocr_page, word_lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, required=True, help='New output directory')
    parser.add_argument('--first-page', type=int, default=1, help='First PDF page (1-based)')
    parser.add_argument('--last-page', type=int, help='Last PDF page (inclusive)')
    parser.add_argument('--dpi', type=int, default=300)
    parser.add_argument('--tesseract', default=shutil.which('tesseract') or r'C:\Program Files\Tesseract-OCR\tesseract.exe')
    parser.add_argument('--ocr', choices=('auto', 'always', 'never'), default='auto')
    args = parser.parse_args()
    if args.first_page < 1 or (args.last_page is not None and args.last_page < args.first_page):
        parser.error('page range must be positive and ordered')
    if args.source.suffix.lower() != '.pdf' and (args.first_page != 1 or args.last_page is not None):
        parser.error('page ranges apply only to PDF inputs')
    if args.dpi < 72:
        parser.error('dpi must be at least 72')
    if not args.source.is_file():
        parser.error('source must be an existing file')
    if args.source.suffix.lower() != '.pdf' and args.ocr == 'never':
        parser.error('image inputs require OCR')
    if args.source.suffix.lower() == '.pdf':
        try:
            import pdfplumber
            import pypdfium2 as pdfium
        except ImportError as exc:
            parser.error(f'PDF dependencies unavailable: {exc}. Install requirements.txt')
    args.output.mkdir(parents=True, exist_ok=False)
    source_hash = hashlib.sha256(args.source.read_bytes()).hexdigest()
    results = []
    if args.source.suffix.lower() == '.pdf':
        with pdfplumber.open(args.source) as pdf, pdfium.PdfDocument(str(args.source)) as rendered:
            last_page = args.last_page if args.last_page is not None else len(pdf.pages)
            if last_page > len(pdf.pages) or args.first_page > len(pdf.pages):
                parser.error(f'page range exceeds PDF page count ({len(pdf.pages)})')
            for index in range(args.first_page - 1, last_page):
                page = pdf.pages[index]
                n = index + 1
                words = page.extract_words(expand_ligatures=False)
                lines = word_lines(words)
                native = {'pdf_page': n, 'width': float(page.width), 'height': float(page.height),
                          'method': 'pdfplumber_native', 'native_words': words, 'lines': lines,
                          'text': '\n'.join(line['text'] for line in lines), 'issues': []}
                if args.ocr == 'always' or (args.ocr == 'auto' and needs_ocr(native['text'])):
                    image_path = args.output / f'page-{n:04d}.png'
                    image_page = rendered[index]
                    try:
                        image_page.render(scale=args.dpi / 72).to_pil().save(image_path)
                    finally:
                        image_page.close()
                    result = ocr_page(n, image_path, args.tesseract, args.dpi, native, args.output / f'page-{n:04d}.json')
                else:
                    result = native
                results.append(result)
    else:
        # Copy input into the new directory so OCR sidecars never modify the original location.
        image_path = args.output / ('image' + args.source.suffix.lower())
        shutil.copyfile(args.source, image_path)
        results.append(ocr_page(1, image_path, args.tesseract, args.dpi, {'source_type': 'image'}, args.output / 'image.json'))
    (args.output / 'pages.jsonl').write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in results), encoding='utf-8')
    (args.output / 'manifest.json').write_text(json.dumps({'source': str(args.source), 'sha256': source_hash,
        'dpi': args.dpi, 'ocr': args.ocr, 'first_page': args.first_page, 'last_page': args.last_page, 'pages': len(results), 'status': 'unreviewed'}, indent=2), encoding='utf-8')
    print(f'Extracted {len(results)} page(s) to {args.output}; results require review.')


if __name__ == '__main__':
    main()
