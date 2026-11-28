# Hex.pm registry security incident — CVE-2026-129514 — generated SOC playbook

Research draft; no actions executed.

## 18. SOC triage and investigation playbook

1. Identify service owner and classify registry versus consumer exposure.
2. Preserve approved deployment, CI, package and account records.
3. Run H01–H04 read-only when authorized; record gaps and scope.
4. Escalate unexplained integrity or account change to incident response with corroboration.
5. Track affected builds and owners; avoid organization-wide conclusions from a single missing record.

## 19. Containment, remediation and recovery

Operator recommends account password/2FA reset and using the official package service rather than untrusted mirrors while registry-signing changes were pending [E01](https://hex.pm/blog/security-incident-on-hexpm). Verify latest vendor guidance before owner-approved changes. Self-hosted owners review patched ancestry, plan safe change and rollback. Consumers preserve evidence, independently verify build provenance, quarantine suspicious artifacts through authorized process, then rebuild from approved dependencies if warranted. No actual containment or changes performed.

## 20. Post-remediation threat hunting

For at least 14 days after owner-approved recovery, review unexpected release/ownership events, package provenance and identity recovery anomalies daily; extend if gaps persist. Record dates, covered assets, source retention and findings. Review trusted registry configuration after upgrades; do not relax signature checks.

## 21. Detection testing and validation

| Gate | Result and basis |
|---|---|
| Intelligence | PARTIAL — source-backed CNA and operator facts, full IOC/KEV and latest signing status pending |
| Detection | PARTIAL — four native V0 procedures; full scenario denominator and Microsoft mappings unverified |
| Validation | PARTIAL — scoped structural/schema field checks and consistency only; local execution NOT EXECUTED |
| Documentation | PARTIAL — 24 sections and 27 fields/hunt; full CI and Mermaid render NOT EXECUTED |
| Operational | PARTIAL — actionable owner workflow, local recovery evidence unavailable |

Fixture specifications (positive, negative, edge) are not executed. No parser, tenant, backtest, Mermaid or live tests run. Scoped draft checks use deterministic serialization, schema-contract checks and bounded secret-pattern scan plus manual review; not a full repository QA result. [Validation](../../validation/hex-pm-security-incident-nov-2026/hunt-validation.json) · [Fixtures](../../tests/hex-pm-security-incident-nov-2026/fixtures.json).

## 22. Incident closure

Close a local case only after every scoped registry/build/account owner records disposition, provenance or patch evidence is verified, unexplained findings resolved or formally accepted, monitoring interval completed, and recovery/continuity tested by the owner. No closure asserted in this draft.

