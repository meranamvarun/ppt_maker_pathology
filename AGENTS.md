# AGENTS.md
<!-- Generated from CLAUDE.md and harness/PLAYBOOK.md by `harness.py sync`; edit those files, not this one. -->

## Pathology presentations

Follow `harness/WORKFLOW.md` for each presentation. Create a project with `scripts/New-PresentationProject.ps1`. Use applicable presentation, PDF and journal-club skills. Follow the user's instructions and supplied template.

Check authoring availability before research. The user authorized native PowerPoint COM as the fallback when the artifact runtime is unavailable; see `harness/WORKFLOW.md`. A missing document-control session does not block this local route.

Distinguish a sample's style from its content. Verify old content against current evidence. Never invent facts, citations, images, stain labels, magnification or diagnostic performance. Preserve denominators, populations, units and uncertainty. Separate established practice from emerging findings. Protect patient privacy and respect image rights.

Make slides editable where feasible. Verify claims against sources and inspect every rendered slide for legibility, fit and template fidelity. Record limitations and checks not performed. Do not claim a systematic or complete search without evidence.

Edit this file and `harness/PLAYBOOK.md`, then run `harness/harness.py sync` and `check`.

## Self-improvement harness
Primary researcher: TO CONFIRM. AI tools assist, and do not replace clinical review.
- T1 Start from the current project's brief and handoff; search before reading large files.
- T2 Batch independent reads and keep output concise.
- T3 Verify required dependencies in the target environment, including an authoring backend before research; use the user-authorized PowerPoint fallback when the artifact runtime is unavailable.
- Q1 Verify claims, numbers, attribution, patient privacy and image provenance.
- Q2 After instruction edits run harness sync and check.
- Q3 Compare the deck with the request and inspect every rendered slide; document limitations.
- C1 Finish authorized work and checks. Do not automatically commit, push or publish.
- C2 Record a retro when files change; consolidate recurring lessons when due. Keep patient data out of retros.
