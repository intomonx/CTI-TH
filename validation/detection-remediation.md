# Detection completeness remediation — 28 November 2026

> v4.6 §§0.3–0.4 separates Intelligence Reviewed publication from full detection closure. This document's strict detection-validation requirements remain mandatory for Detection Validated and closure; missing runtime evidence alone does not block independently approved Intelligence Reviewed release. See the master policy and runbook. All older conflicting publication thresholds are superseded.

Baseline: 7f90c8bb5552d32d14812182ecb91adbaf779615. 111 registered reports, 93 without KQL. All baseline revisions remain OPEN for full scenario and evidence review; no new intelligence certification is implied.

## Required assessment format

Create validation/<report-id>/coverage-assessment.json only after inspecting each source-supported scenario. Use actual current report blob and evidence/manifest IDs. For each scenario, provide both Sentinel and Defender XDR decisions. Example structure (placeholders must be replaced with real evidence):

```json
{
  "report_id": "actual-report-id",
  "report_blob": "actual-current-git-blob",
  "scenarios": [
    {
      "scenario_id": "S01",
      "evidence_ids": ["E01"],
      "platforms": {
        "Sentinel": {
          "decision": "KQL",
          "rationale": "Threat-specific behavior and applicable telemetry rationale",
          "telemetry": "Documented connector, tables and typed fields; conditional on onboarding",
          "source_urls": ["https://example.invalid/replace-with-primary-source"],
          "schema_urls": ["https://learn.microsoft.com/replace-with-exact-schema"],
          "hunt_ids": ["Q01"],
          "alternative": "Native evidence if connector absent",
          "validation": "NOT EXECUTED"
        },
        "Defender XDR": {
          "decision": "NATIVE_OR_GAP",
          "rationale": "Specific reason documented endpoint/identity/cloud telemetry cannot address this scenario",
          "telemetry": "Actual native evidence or explicit visibility gap",
          "source_urls": ["https://example.invalid/replace-with-primary-source"],
          "schema_urls": [],
          "hunt_ids": ["H01"],
          "alternative": "Specific native procedure or evidence collection with owner",
          "validation": "NOT EXECUTED"
        }
      }
    }
  ]
}
```

For executed results include a validation_evidence reference to the recorded test result. An empty hunt list is permissible only for an explicit visibility gap; it is not detection coverage. No placeholder values or generic rationale in real assessments. The gate cannot assess semantic accuracy, evidence truth, or test authenticity; independent review remains mandatory.

Run `python3 tools/check_detection_coverage.py` for the incremental gate and `python3 tools/check_detection_coverage.py --require-backlog-clear` for full remediation completion. The latter must remain nonzero while any legacy finding or current-blob independent review is open. A passing incremental checker is not closure: it separates unchanged legacy findings from reports with complete design metadata awaiting independent review. The strict checker requires current-blob verification, a recorded verification timestamp and PASS for intelligence, detection, documentation and operational gates; runtime and production certification remain separate. Run existing `python3 tools/check_repository.py` as well. Keep the baseline immutable; it identifies existing debt by exact blob, not a waiver for new revisions. Retain earlier verification and approval records as history, not current certification.

Official schema starting points: [Defender advanced hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables), [Azure Monitor tables](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/tables-resourcetype), [Sentinel connectors](https://learn.microsoft.com/en-us/azure/sentinel/data-connectors-reference). Use exact per-table documentation for actual hunts.

Priority: KEV/active exploitation and urgent mitigations first, then Microsoft endpoint/email/identity, remaining zero-KQL records, then all other reports. Fix source evidence, all 24 sections, complete 27-field hunts, indicators, coverage, companion artifacts, fixtures and validation records in one coherent revision. Record real status, never invent results.


## v4.2 full-verification release gate

New IDs may not be published on main unless the full independent and detection-validation gate passes. Existing baseline IDs remain open until that same gate passes; partial improvements do not close them. All five independent gate assessments must be PASS for the current blob. Each scenario-coverage.csv row must be COVERED or FULL, and each platform assessment must have EXECUTED PASS with evidence. A native-only platform assessment may close only with a verified NOT_APPLICABLE disposition, specific rationale and tested native alternative; unresolved visibility gaps remain open. A report with zero applicable KQL may only close after independent confirmation of actual non-applicability on both platforms, never by padding.

In hunt-validation.json, record actual PASS checks for each KQL hunt: independent logic review, KQL parser, schema validation, positive fixture, negative fixture, edge fixture; minimum maturity V2, never assign V2 unless warranted. For native hunts record independent logic review and native procedure fixture. Each PASS evidence field references a repository JSON artifact for that specific hunt/check and current report blob. Required keys: report_id, report_blob, hunt_id, check, status (PASS), executed_at_utc, engine_version, method, result. Store actual engine output, fixture inputs/expected vs actual results, schema references and reviewer attribution alongside the artifact. Never manufacture evidence files to satisfy the checker; independent reviewer must inspect real output and test provenance. The gate is a metadata and traceability check, not a substitute for running a KQL engine or source review.

Microsoft TVM table ingestion constraint: https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwarevulnerabilities-table — Sentinel schema visibility is not native ingestion. Assess actual ingestion separately. Use Defender XDR TVM queries, native inventory or separately verified custom ingestion paths; do not claim a native Sentinel TVM query produces data.


## Attempt-first release

The scoped `--release-report-id REPORT_ID` check verifies final-path release metadata; `--report-id` and `--require-backlog-clear` still require actual detection closure. Record attempted unavailable checks under `check_attempts` and continue independent source/design review. No fabricated execution or approval.
