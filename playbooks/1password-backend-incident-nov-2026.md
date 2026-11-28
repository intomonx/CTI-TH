# 1Password backend and source-control security incident — November 2026 — generated SOC playbook

Research Draft; no actions executed.

## 18. SOC triage and investigation playbook

1. Verify vendor notice through known channel and identify impacted account owners.
2. Preserve authorized mail, audit, identity and change evidence.
3. Confirm event coverage with Q01 when authorized; run H01–H03 against scoped records.
4. Escalate corroborated unexplained recovery, privilege or release changes to IR.
5. Record per-account and service disposition; maintain privacy and access controls.

## 19. Containment, remediation and recovery

Vendor advises vigilance for unexpected 1Password-related contact and states routine customer account changes are not required on the disclosed facts [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Follow current official guidance, confirm suspicious notices independently, and have the account owner determine any targeted recovery or credential actions based on evidence. Preserve records before owner-approved changes; plan rollback and continuity for any affected owned integration. No remediation executed.

## 20. Post-remediation threat hunting

Monitor for at least 14 days following local disposition: unexpected recovery requests, administrative changes, unusual account activity and owner-confirmed release discrepancies. Record coverage and exceptions daily; extend where evidence gaps persist. Validate integration health and normal workflows after any authorized change.

## 21. Detection testing and validation

| Gate | Result |
|---|---|
| Intelligence | PARTIAL — vendor disclosure and docs retrieved; RCA and full IOC reconciliation pending |
| Detection | PARTIAL — 3 native hunts, 1 Sentinel visibility query; full scenario and tenant coverage pending |
| Validation | PARTIAL — scoped field, schema-contract and exact artifact checks; parser, synthetic and tenant tests NOT EXECUTED |
| Documentation | PARTIAL — 24 sections and 27 fields per hunt; full-tree QA and diagram render NOT EXECUTED |
| Operational | PARTIAL — owner workflow defined; actual local recovery evidence unavailable |

All V0. Fixture specifications are not executed. No automated alerting or deployment. Scoped bounded secret-pattern check and manual content review are not full repository QA. [Validation](../validation/1password-backend-incident-nov-2026/hunt-validation.json) · [Fixtures](../tests/1password-backend-incident-nov-2026/fixtures.json).

## 22. Incident closure

Close only after notification status, owners and scoped accounts are dispositioned; relevant logs are reviewed or gaps documented; unexplained findings are resolved or formally accepted; recovery workflow and business continuity checked; post-remediation monitoring completed. No local closure asserted.

