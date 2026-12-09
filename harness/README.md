# Self-improvement harness

Adapted from `llm_paper_analysis/harness` (MIT license, copyright Varun M S; see repository LICENSE). No upstream session records or machine state were copied. Researcher identity remains `TO CONFIRM`, a placeholder rather than an attribution.

The implementation records one retro per session, extracts available token metrics from local Codex or Claude transcripts, reports quality and completion trends, groups recurring lessons for manual consolidation, validates identifiers and syncs agent instructions. Its identifier scanner is heuristic and cannot guarantee de-identification. Never put patient data in retros, logs or playbooks. Transcript access can fail or metrics can be unavailable; missing values do not prove zero usage. Metrics and price-weight assumptions are estimates, not billing records.

Install Python 3 and `python -m pip install -r requirements.txt`. Then run:

```text
python harness/harness.py retro --tool codex --session <unique-session-id> --outcome completed --task-type tooling --task "Describe the work" --score 4 --corrections 0 --rework 0 --checks "Describe checks" --waste none --lesson "quality | Describe the lesson | Describe evidence" --helped Q1 --handoff none
python harness/harness.py report
python harness/harness.py consolidate
python harness/harness.py sync
python harness/harness.py check
python -m unittest discover -s harness/tests
```

Retros are user-reviewable records. At five new retros, or for an urgent lesson, review the consolidation report, update the playbook as warranted, run sync and check, then run `consolidate --done --note "..."` to archive the reviewed records. `rate <session> <1-5> --note "..."` records a user score. Do not use real patient identifiers in any free-text field. User scores override self scores in reports. `--dry-run` previews a retro.

Edit `CLAUDE.md` and `harness/PLAYBOOK.md`, then run `sync`; `AGENTS.md` is generated. `GEMINI.md` imports it. The Claude and Codex hook configurations provide optional status and retro reminders where supported and trusted. They do not install Git hooks. The optional `.githooks/pre-commit` checks instruction synchronization when explicitly configured; the commit-msg hook does not add attribution. No hook approval, commit, push, or publication is automatic. See `harness/bin/hook.sh` for details. Set `HARNESS_RETRO=off` to disable the stop reminder.

The presentation workflow and evidence records are described in `WORKFLOW.md`; the self-improvement harness does not verify a presentation's medical content or visual quality.
