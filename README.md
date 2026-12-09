# Pathology presentation maker

This agent workflow produces evidence-based pathology presentations from a topic, reference deck, or both. Research, interpretation, authoring and visual review require an agent and appropriate tools; the scripts do not generate decks or verify medical claims.

Create a project in PowerShell: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/New-PresentationProject.ps1 -Name renal-tumours`. Put supplied files in its `input` folder. The agent completes the brief and follows [AGENTS.md](AGENTS.md) and [the workflow](harness/WORKFLOW.md). The user can provide the topic or sample in conversation. Run `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Test-PresentationProject.ps1 -Name renal-tumours` to check for missing files, placeholders and a PPTX. This is a structural check, not clinical or visual validation. The execution-policy option applies only to the launched process.

Place the final editable PPTX in `projects/<name>/output/`. Project files are ignored by Git. Do not commit identifiable patient data or copyrighted full texts without permission. Research is performed when a topic is supplied; this repository does not contain a current literature review.

The optional [self-improvement harness](harness/README.md) tracks session lessons, quality and completion, and synchronizes agent instructions. It requires Python and PyYAML. Hook activation depends on the agent environment and does not configure Git automatically.

Local PDF text extraction and image OCR tools are documented in [parsing/README.md](parsing/README.md).

If the OpenAI presentation runtime is unavailable, the workflow supports the user-authorized native PowerPoint fallback. Verify it with `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Test-PowerPointRuntime.ps1 -SmokeTest`. This creates a synthetic editable PPTX, reopens it and exports a PNG under `projects/runtime-check/working`. Inspect that PNG to complete visual verification. It requires installed PowerPoint and local COM access, but no connected document session or Node packages. See [the workflow](harness/WORKFLOW.md) for authoring and review requirements.

## Setup

Use Python 3 and install the local dependencies:

```powershell
python -m pip install -r requirements.txt
```

OCR additionally requires Tesseract with English language data. Native PowerPoint authoring requires Windows, installed Microsoft PowerPoint and COM access. The preferred artifact runtime is supplied by the agent environment when available; it is not installed through `requirements.txt`.

## Project layout

```text
source_data/                 Local papers, manuals and images (ignored)
sample_pdfs/                 Reference PowerPoint decks
projects/<name>/
  input/                    Preserved project inputs
  working/                  Authoring scripts, extraction and slide renders
  output/                   Final editable presentations
  brief.md                  Scope, audience and assumptions
  research.md               Search log, source access and cutoff
  evidence.md               Claim-to-source ledger
  assets.md                 Image provenance and reuse information
  outline.md                Slide sequence
  qa.md                     Checks, failures and limitations
```

`source_data/` and `projects/` remain local and are excluded from Git, including source PDFs, generated presentations and intermediate renders. Reference decks supply style or content only as specified by the presentation brief; their medical content still needs verification.

## Current local presentation

The renal tumor grossing project contains an 18-slide editable seminar covering partial and radical nephrectomy, specimen orientation, sampling, margins, staging and CAP reporting. Its sources are the supplied Tata grossing manual, printed pages 205-212, and CAP Kidney Resection protocol 4.3.0.0, supplemented by ISUP sampling consensus. Research cutoff: 10 December 2026.

The final local deck is `projects/renal-tumor-grossing/output/Renal_Tumor_Grossing.pptx`. It was reopened and rendered with native PowerPoint, and all slides were visually inspected. The requested Pathology Outlines page was inaccessible and was included as further reading only. Clinical specialist review remains pending. The deck and source files are not distributed through this repository.

## Repository checks

```powershell
python harness/harness.py check
python -m unittest discover -s harness/tests
```

After changes to `CLAUDE.md` or `harness/PLAYBOOK.md`, run `python harness/harness.py sync` before `check`. Project checks validate workflow structure; they do not establish medical accuracy or slide quality. Commits, pushes and publication require an explicit user request.
