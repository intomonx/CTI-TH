# CTI & Threat Hunting — v4.6

Evidence-backed defensive intelligence, SOC investigations, DFIR and detection engineering.

**Start here:** [Report catalog](reports/index.md) · [Master operating policy v4.6](templates/CTI-TH-Master-Policy.md) · [Quality inventory](validation/report-inventory.json) · [Review ledger](validation/Report-Quality-Ledger.md) · [All-report verification](state/verification.json) · [Remediation baseline](validation/v4-remediation.md)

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

**Mandatory detection completeness:** [coverage gate and remediation](validation/detection-remediation.md) · [frozen existing-report backlog](validation/detection-remediation-baseline.json). Every new or revised report must assess Sentinel and Defender XDR applicability per scenario, provide applicable KQL and exact exports, complete 27-field hunts and companion artifacts, and disclose actual validation. Unchanged legacy revisions remain OPEN, not certified. Run `python3 tools/check_detection_coverage.py --require-backlog-clear` for the all-report completion check.

The machine-readable [inventory](validation/report-inventory.json) is the authority for counts and report status; the report catalog provides navigation. Do not independently maintain a second report list in this README. Exactly two genuinely new, independently approved and main-verified reports per run is the success target and ceiling. Fewer than two is NOT MET with the actual shortfall and blockers. Prioritize new publication until two are confirmed or reasonable alternatives are exhausted or materially blocked; then use remaining capacity for existing-report remediation and repository maintenance. New IDs stage off main until independently approved at Intelligence Reviewed or higher; unrelated legacy detection gaps do not block an eligible release. Every report remains subject to independent, evidence-backed review. All 24 sections and 27 hunt fields remain required. Legacy partial reviews are not certified; intelligence review is not production readiness.

The v3 migration is incremental. Existing report and query URLs are retained. Exact duplicate standalone exports are retired; manifests link to canonical definitions, and historical copies can be exported on demand. Shared hunts are not product-specific evidence. See [migration status](validation/v3-migration.md). Run python3 tools/check_repository.py for offline structural checks; actual available validation evidence must be reviewed independently. Do not probe targets or expose private telemetry.

[Changelog](CHANGELOG.md)

Latest research drafts are listed in the [draft index](drafts/index.md), together with their validation status.

Latest addition: [Java SE and OpenJDK — CVE-2026-114938 (Java4Shell)](drafts/reports/Java_OpenJDK_CVE-2026-114938_28%20NOV%202026.md) — Research Draft, independent review pending.
