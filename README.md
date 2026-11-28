# CTI & Threat Hunting — v4.0

Evidence-backed defensive intelligence, SOC investigations, DFIR and detection engineering.

**Start here:** [Report catalog](reports/index.md) · [Master operating policy v4.0](templates/CTI-TH-Master-Policy.md) · [Quality inventory](validation/report-inventory.json) · [Review ledger](validation/Report-Quality-Ledger.md) · [All-report verification](state/verification.json) · [Remediation baseline](validation/v4-remediation.md)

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

The machine-readable [inventory](validation/report-inventory.json) is the authority for counts and report status; the report catalog provides navigation. Do not independently maintain a second report list in this README. Up to ten genuinely new individually eligible and main-verified reports per run is the ceiling; zero is valid. New publication is the primary objective: approximately 50% new reports, 40% existing-report remediation, 10% repository maintenance. Evidence-backed drafts may be published when all Draft Floor requirements pass; unrelated legacy defects do not automatically block eligible new reports. Every report remains subject to independent, evidence-backed review. All 24 sections and 27 hunt fields remain required. Legacy partial reviews are not certified; intelligence review is not production readiness.

The v3 migration is incremental. Existing report and query URLs are retained. Exact duplicate standalone exports are retired; manifests link to canonical definitions, and historical copies can be exported on demand. Shared hunts are not product-specific evidence. See [migration status](validation/v3-migration.md). Run python3 tools/check_repository.py for offline structural checks; actual CI results and executed validation evidence must be reviewed independently. Do not probe targets or expose private telemetry.

[Changelog](CHANGELOG.md)

Latest research draft: [IBM Aspera Faspex CVE-2026-123218](drafts/reports/IBM_Aspera_Faspex_CVE-2026-123218_28%20NOV%202026.md) — V0; independent review pending. See the draft index for all drafts.
