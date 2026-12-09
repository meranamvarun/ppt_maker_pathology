# Local PDF and image extraction

Adapted from `llm_paper_analysis/extraction/run.py` and `pipeline.py`; see [UPSTREAM-LICENSE.txt](UPSTREAM-LICENSE.txt). Exam-specific question parsing and corpus data were not copied.

Install `requirements.txt` and install Tesseract separately, including English language data. Run from the repository root:

```powershell
python -m parsing path/to/paper.pdf --output projects/my-project/extraction
python -m parsing path/to/image.png --output projects/my-project/image-extraction
```

The output directory must not exist. PDF pages use native text by default, with OCR for empty or obviously corrupted text. `--ocr always` forces OCR; `--ocr never` disables it for PDFs. `--tesseract PATH` selects the executable, and `--dpi 300` controls rendering and OCR coordinate scaling. Image inputs always use OCR. Outputs include source SHA-256, page text, word coordinates, rendered OCR pages, and OCR TSV and diagnostic sidecars. Failed OCR is recorded as unresolved. Preserve originals and store outputs in a private project directory: they may contain copyrighted text or patient information.

OCR and native extraction are unreviewed. Automatic routing can miss scanned content on pages that also contain native text; inspect the original and use forced OCR where needed. Word clustering assumes a simple single-column layout and may interleave columns or tables. Image OCR reads text only; it does not interpret histology, identify figures, establish stain or magnification, or determine reuse rights. Image coordinates depend on the supplied DPI. Review extracted text and figures against the source.

For a PDF page range, add `--first-page 211 --last-page 218` (1-based, inclusive). The temporary renal project wrapper uses this option and runs the renderer in Python, without loading Windows PDF components into PowerShell. Install the Python dependencies before use.
