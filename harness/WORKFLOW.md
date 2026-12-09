# Presentation workflow

## Scope and inputs

Before research, check that a supported authoring backend works. Prefer the presentation skill's artifact runtime when its dependency loader is exposed and `@oai/artifact-tool` imports successfully. Record observed failures without speculating about provisioning. Do not install a similarly named npm package or fabricate the missing platform loader.

The user authorized installed PowerPoint as a fallback on 2026-12-10, overriding the presentation skill's exclusive artifact-library requirement when that runtime is unavailable. Use local PowerShell COM automation (`PowerPoint.Application`) to author editable PPTX files and render slides. This route does not require Node, the workspace dependency loader, or a connected document-control session. Run `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/Test-PowerPointRuntime.ps1 -SmokeTest` to verify activation, editable-text round trip and PNG export. A restricted shell may require an approved escalation for installed Office access. This check writes only synthetic content under `projects/runtime-check/working` by default.

Use project-specific authoring scripts in `working`, preserve templates and source decks, save to a new file, and close only presentations created or opened by the script. Do not quit a user's existing PowerPoint instance. Follow the remaining presentation skill design, evidence and QA requirements. Render each slide through PowerPoint's `Slide.Export`, inspect every PNG, and record the backend and checks in `qa.md`. The smoke test alone does not validate an actual deck. If neither backend works, report the exact failure and preserve a handoff rather than treating an outline as a finished presentation.

Record topic, audience, purpose, duration or slide count, geography and whether the sample supplies style, content or both. Document reasonable defaults. For journal club obtain the actual paper. Inspect supplied slides for structure, palette, fonts and layout. Extract paper and PDF content with applicable skills. Preserve original inputs.

## Research

Search at the time of the request. Record date, databases, queries, date coverage and selection choices in `research.md`. Consult current classification and professional guidelines where relevant, PubMed, primary studies and high-quality reviews. Check updates, corrections and retractions. Assess study design, population, limitations and applicability; recent does not automatically mean stronger. Verify citation metadata and source text for consequential claims. Document disagreements, restricted access and jurisdiction-dependent recommendations.

Maintain `evidence.md` with each substantive claim, source locator, exact supporting data, evidence status and slide. Trace numbers to original denominators and distinguish source results from calculations. Qualify or omit claims if reliable support is unavailable.

## Outline and images

Plan the narrative and evidence in `outline.md`. For a topic consider clinical context, classification, morphology, differential diagnosis, IHC/molecular findings, pitfalls and relevant updates as appropriate. For journal club include methods, results, limitations and critical appraisal, preserving the study's numbers. Follow the requested sample structure where appropriate.

Record each visual in `assets.md` with source, reuse rights, attribution, modifications and slide. Use authentic sourced photomicrographs for diagnostic morphology. Label stain and magnification only when known. Never represent generated imagery as actual histology. Protect patient privacy and do not assume a citation grants reuse rights.

## Build and review

Follow the applicable presentation skill and template workflow. Keep text, tables and charts editable where practical. Cite external claims and images in slide notes or on slides as appropriate and include references. Render and inspect every slide for clipping, overlap, legibility, image distortion and accurate labels. Recheck source support for major claims and numerical results. Review fidelity to the sample when requested. Complete `qa.md`, including failed checks and unresolved limitations. The project script checks only documentation structure, not truth or visual quality.

## Handoff

Place the final deck in `output`. Report the research cutoff, material evidence gaps, reuse restrictions and any unverified or placeholder content. Do not claim checks that were not performed. The presentation is educational and does not replace local clinical protocols or specialist judgment.
