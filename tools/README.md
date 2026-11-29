# Report maintenance

Run these commands from the repository root. Use the report inventory to locate the active revision and the master policy for release requirements. [Inventory](../validation/report-inventory.json) · [Master policy](../templates/CTI-TH-Master-Policy.md)

The [publication runbook](../docs/runbooks/publication.md) describes the handoff between author and reviewer. Python regression tests live in [unit_tests](unit_tests/). Report-specific detection fixtures live in [tests](../tests/).

## Find the next gap

`python3 tools/report_gaps.py` shows the reports closest to release and their outstanding work. Add `--report-id ID` for one report, `--tier detection` for detection-validation requirements, or `--json` for machine-readable output.

## Edit and verify

Edit the canonical record in `intelligence/<id>.json`. Regenerate its report and companion artifacts, refresh live revision pointers, and inspect the diff.

```sh
python3 tools/generate_reports.py --write
python3 tools/sync_report_hashes.py
python3 tools/check_repository.py
python3 -m unittest discover -s tools -p 'test_*.py'
```

Running the generator without `--write` compares generated files byte-for-byte. Structural QA checks report paths and hashes, headings and anchors, JSON and CSV consistency, query exports and coverage metadata. For execution evidence, install the local QA dependencies once with `(cd tools/qa && npm install)`, then run `python3 tools/run_checks.py`. It records parser, schema, rendering and available source-check results for the exact revision.

| Check | Command |
|---|---|
| Intelligence Reviewed release metadata for a staged final revision | `python3 tools/check_detection_coverage.py --release-report-id ID` |
| Full detection closure for one report | `python3 tools/check_detection_coverage.py --report-id ID` |
| Full detection closure across the repository | `python3 tools/check_detection_coverage.py --require-backlog-clear` |

The review policy requires local, no-cost checks. GitHub Actions and the isolated Kusto emulator are disabled. An unavailable check retains its recorded execution status. [Detection requirements](../validation/detection-remediation.md)

## Owner review and promotion

After reviewing the exact report and its sources, the owner records the decision and evidence. Add `--promote` to move an approved draft into the report catalog.

```sh
python3 tools/run_checks.py
python3 tools/approve.py --report-id ID --approver "Your Name" --note "What you reviewed"
python3 tools/check_repository.py
```

Approvals are revision-specific. Follow the master policy for the publication target, independent review and higher assurance tiers. [Approval register](../state/approvals.json) · [Verification ledger](../state/verification.json)

## Repair and migration tools

| Tool | Purpose |
|---|---|
| `sync_report_hashes.py --check` | Check live revision pointers. Use `--rebind-assessments` after an intentional review of the association. |
| `fix_table_citations.py --check` | Find citations outside their intended Markdown table cells. Running it without `--check` edits the canonical records. |
| `build_coverage_assessments.py` | Build scenario assessments from product telemetry classes and add applicable Defender exposure lookups. |
| `export_legacy_queries.py --output /path/outside/repository` | Recreate retired duplicate exports from their canonical definitions and verify their hashes. |
| `migrate_legacy_v3.py` | Reproduce the legacy-to-v3 migration. |
| `apply_draft_rewrites.py` | Apply the recorded product-specific rewrites. |

[Shared queries](../detections/library/README.md) · [Migration history](../docs/history/v3-migration.md) · [Repair record](../validation/repair-2026-11-29.md)
