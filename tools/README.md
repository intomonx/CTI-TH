# Offline structural QA

Run from repository root: `python3 tools/check_repository.py`. Python standard library only; no network access, no execution of KQL/Mermaid, no production access. The script checks fence/details balance, explicit anchors, JSON parsing, extracted-query consistency and paired source-row CSV/JSON consistency. It is a foundation, not the full v2 gate; separate IOC attribution, KQL parser/schema, Mermaid rendering, scenario coverage, secret scanning, broken links and environment validations are still required.

The historical structural workflow (retired under v4.4) used read-only contents permissions and no credentials or production access. Exact report Git blob and KQL block multiset checks prevent silent drift; source-row CSV/JSON pairs must remain synchronized. This does not enforce full publication readiness. Review workflow run results separately; no CI execution is claimed simply by creating it.

For migrated reports, structural checks enforce ordered 00–23 sections, v2 navigation anchors and candidate scenario/evidence/query ID integrity. Passing these checks does not establish full source reconciliation or the 27-field hunt review.

Canonical layout checks reject unexpected root Markdown, noncanonical manifest/source paths, and inventory path/hash drift.

## v3 canonical generation

Run `python3 tools/generate_reports.py` to compare all canonical views byte-for-byte. `--write` regenerates only registered report artifacts. Run `python3 tools/check_repository.py` for legacy structural and v3 data checks. The v3 checker implements the currently used schema keyword subset, checks reviewed indicator CSV/JSON and references, pilot hunt validation, canonical generation and shared-query equivalence. It is not a general JSON Schema implementation, parser, detection test, source review or environment validation. Legacy staging records are not certified. No live execution.

## Retired duplicate exports

Nine standalone copies are no longer tracked; manifests reference canonical files directly. `python3 tools/export_legacy_queries.py --output /path/outside/repository` recreates historical copies on demand, verifying source blob hashes and refusing different-content overwrites. QA rejects retired files and exact duplicate KQL across the detection tree. Query IDs and scenario associations remain intact.

## v4 draft path foundation

`python3 -m unittest discover -s tools -p test_report_paths.py` tests the pure path/banner helper on benign inputs. Both canonical locations are recognized; draft banner and duplicate reserved filename checks are required. This is not a Draft Floor Gate or full integration certification. Ten historical record shapes still require lossless mapping and regression review. Do not treat these tests as source or detection validation.

## v4.4 no-cost operation

GitHub Actions and isolated Kusto emulator prerequisites are disabled by user instruction. Run original QA locally only when an authorized no-cost runtime is available. No paid compute or automatic workflow triggers. Missing execution evidence stays NOT EXECUTED and blocks full verification, not source/design remediation.

## v4.6 attempt-first checks

Run `python3 -m unittest discover -s tools -p test_release_gate.py` for synthetic approval-metadata regressions. `python3 tools/check_detection_coverage.py --release-report-id REPORT_ID` checks Intelligence Reviewed metadata for a staged final revision, while `--report-id REPORT_ID` or `--require-backlog-clear` require full detection closure. Attempt applicable no-cost checks first; unavailable optional runtime evidence is documented for the lower tier. Neither checker authenticates reviewers or executes KQL.

## v4.7 repair tools

- `python3 tools/sync_report_hashes.py [--check] [--rebind-assessments]` refreshes live revision pointers after an intentional report edit. It never rewrites historical audits, the frozen baseline, approvals or `revision_hash_verified`.
- `python3 tools/fix_table_citations.py [--check]` moves citations that spilled into an invisible extra table cell to a `Source:` line in canonical records. Regenerate afterwards.
- `python3 tools/report_gaps.py [--report-id ID] [--tier detection] [--json]` lists what each report is missing and the fix step for each gap, in release order. Read-only; it never approves or edits.
- `python3 -m unittest discover -s tools -p 'test_*.py'` runs all synthetic regressions (26 tests), including the legacy-revision and table-citation tests.

## Release and authoring tools (29 Nov 2026)

- `python3 tools/run_checks.py` runs every no-cost check (structural QA, Kusto parser and schema binding against `tools/kql/schemas`, Mermaid render in local Chrome, CVE record/CVSS/KEV comparison) and writes revision-bound results. One-time setup: `(cd tools/qa && npm install)`.
- `python3 tools/build_coverage_assessments.py` writes Sentinel / Defender XDR coverage assessments from `validation/product-telemetry-classes.json` and adds exact-CVE Defender XDR exposure lookups for host software.
- `python3 tools/migrate_legacy_v3.py` migrated the 14 legacy reports losslessly to v3 records.
- `python3 tools/apply_draft_rewrites.py` applies product-specific section rewrites from `validation/draft-rewrites-*.json`.
- `python3 tools/approve.py` is for the owner only: it records an exact-revision review and approval, and with `--promote` moves a draft into `reports/`.
