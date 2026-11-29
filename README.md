# CTI & Threat Hunting — v4.7

[Read the 29 November working edition · 111 full reports](publications/2026-11-29/README.md). Each report includes its source checks, platform coverage and outstanding review items.

Evidence-backed defensive intelligence, SOC investigations, DFIR and detection engineering.

**Start here:** [Report catalog](reports/index.md) · [Master operating policy v4.7](templates/CTI-TH-Master-Policy.md) · [Quality inventory](validation/report-inventory.json) · [Review ledger](validation/Report-Quality-Ledger.md) · [All-report verification](state/verification.json) · [Remediation baseline](validation/v4-remediation.md)

> [!NOTE]
> **Current state (29 Nov 2026):** 111 reports, 27 in `reports/` and 84 in `drafts/reports/`. None is independently approved yet. Release is waiting for owner approval in [`state/approvals.json`](state/approvals.json). 78 drafts are labelled templated advisory summaries. See the [repair record](validation/repair-2026-11-29.md) for what went wrong, what was fixed and what remains open.

## Repository organization

| Area | Purpose |
|---|---|
| [reports](reports/) | Reviewed and legacy reports, stable original paths |
| [drafts](drafts/index.md) | Evidence-backed drafts awaiting independent verification |
| [detections](detections/) | Platform exports and [shared query library](detections/library/README.md) |
| [indicators](indicators/) | IOC/IOA provenance, staging and reviewed exports |
| [playbooks](playbooks/) | SOC response and recovery |
| [validation](validation/) | Evidence, scenario coverage and actual validation status |
| [schemas](schemas/) | Versioned data contracts |
| [templates](templates/) | Report and hunt specifications |
| [state](state/) | Candidate checkpoints and report identity registry |
| [tools](tools/) | Deterministic generation and structural QA |
| [tests](tests/) | Benign test fixtures |

## Quality and release policy

**Tier-specific release v4.6:** independently approved Intelligence Reviewed reports can be published with explicitly unexecuted detection tests and documented design gaps. Full Detection Validated and production readiness require real execution evidence. No paid infrastructure or automatic certification. Attempt every applicable check first, record genuine blockers and alternatives, and defer unavailable optional runtime checks for Intelligence Reviewed only.

**Mandatory detection completeness:** [coverage gate and remediation](validation/detection-remediation.md) · [frozen existing-report backlog](validation/detection-remediation-baseline.json). Every new or revised report must assess Sentinel and Defender XDR applicability per scenario, provide applicable KQL and exact exports, complete 27-field hunts and companion artifacts, and disclose actual validation. Unchanged legacy revisions remain OPEN, not certified. Run `python3 tools/check_detection_coverage.py --require-backlog-clear` for the all-report completion check. In-place editorial fixes to legacy reports stay in the open backlog and do not need a new assessment (policy §0.5).

The machine-readable [inventory](validation/report-inventory.json) is the authority for counts and report status; the report catalog provides navigation. Do not independently maintain a second report list in this README. Exactly two genuinely new, independently approved and main-verified reports per run is the success target and ceiling. Fewer than two is NOT MET with the actual shortfall and blockers. Prioritize new publication until two are confirmed or reasonable alternatives are exhausted or materially blocked; then use remaining capacity for existing-report remediation and repository maintenance. New IDs stage off main until independently approved at Intelligence Reviewed or higher; unrelated legacy detection gaps do not block an eligible release. Every report remains subject to independent, evidence-backed review. All 24 sections and 27 hunt fields remain required. Legacy partial reviews are not certified; intelligence review is not production readiness.

The v3 migration is incremental. Existing report and query URLs are retained. Exact duplicate standalone exports are retired; manifests link to canonical definitions, and historical copies can be exported on demand. Shared hunts are not product-specific evidence. See [migration status](validation/v3-migration.md). Run python3 tools/check_repository.py for offline structural checks; actual available validation evidence must be reviewed independently. Do not probe targets or expose private telemetry.

## Editing a report

1. Edit the canonical record in `intelligence/<id>.json` (v3 records), or edit the report directly for legacy reports.
2. Run `python3 tools/generate_reports.py --write`, then `python3 tools/sync_report_hashes.py`.
3. Run `python3 tools/check_repository.py` and `python3 -m unittest discover -s tools -p 'test_*.py'`.

## Releasing a report (owner only)

After you have read a report and its sources and decided it is fit to publish:

```
python3 tools/run_checks.py
python3 tools/approve.py --report-id <id> --approver "Your Name" --note "What you reviewed" [--promote]
python3 tools/check_repository.py
```

`approve.py` records your five gate results and an approval bound to the exact report revision. `--promote` also moves a draft into `reports/` and updates both indexes. The authoring agent never runs this step.

## Fixing what a report is missing

Run `python3 tools/report_gaps.py`. It lists every gap across all reports with the step that fixes it, in release order, and the reports nearest to release. `python3 tools/report_gaps.py --report-id <id>` shows one report's gaps and fix steps; add `--tier detection` for Detection Validated gaps. The tool is read-only. Fix each gap, then follow the editing steps above.

An edit keeps the report OPEN and invalidates earlier review of that revision (policy §0.5).

[Changelog](CHANGELOG.md) · [Draft index](drafts/index.md)
