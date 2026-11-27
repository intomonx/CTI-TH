# Changelog

## 2026-11-28 (IST) — v2.0 repository foundation

- Saved master instructions synchronized as a repository reference; added 24-section report template, 27-field hunt template and independent publication quality gate.
- Established non-destructive directories, report index, evidence/indicator/validation schemas, playbook and fixture templates, and offline structural QA foundation.
- Existing 14 report paths and content retained. Full report migration, independent source reconciliation and per-hunt validation remain work to be evidenced; no automatic promotion of publication class or maturity.

## 2026-11-28 (IST) — legacy artifact inventory and structural checks

- 14 original report paths and blob hashes preserved; 108 existing KQL blocks exported exactly (72 inferred Sentinel, 33 inferred Defender XDR, 3 unclassified), 55 Mermaid blocks inventoried, 133 source table rows staged in 14 CSV/JSON pairs.
- Created report-specific audit manifests and [remediation ledger](validation/Legacy-Report-Migration-Ledger.md). All 14 remain PARTIAL against v2.0; no validation maturity was promoted.
- Independent content integrity check: all 108 KQL blob hashes matched source blocks; all 14 report Git hashes matched snapshot. This verifies extraction, not query correctness or deployment.
- Strengthened offline QA to catch stale report hashes, exact query-block drift and source-row synchronization. Added read-only structural workflow; actual CI execution status must be checked separately.
