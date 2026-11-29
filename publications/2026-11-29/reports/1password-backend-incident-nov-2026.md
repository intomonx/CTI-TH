# 1Password backend and source-control security incident — November 2026

**Published working report · 29 November 2026**

[Collection](../README.md) · [Scenario assessments](../../../validation/1password-backend-incident-nov-2026/coverage-assessment.json) · [Source revision](https://github.com/intomonx/CTI-TH/blob/6076059bcdb2ebaa1fa37e9a4e495e1dbe453bae/drafts/reports/1Password_Backend_Security_Incident_28%20NOV%202026.md)

### Verification for this edition

1Password reported that an attacker copied some customer account metadata. The operator reported that customers’ vault contents and the keys protecting them remained secure. [Primary source](https://1password.com/blog/update-on-nov-2026-security-incident)

All 24 report sections and the source revision were checked. All 1 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

Independent approval of this issue and live validation remain open. Treat the scenarios and queries as investigation hypotheses. Confirm asset scope, telemetry coverage and event retention before drawing conclusions.

### Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S01 · Unexpected recovery or invitation requests | Visibility gap; native H03 | Visibility gap; native H03 |
| S02 · Account and privileged access changes | Visibility gap; native H03 | Visibility gap; native H03 |
| S03 · Source-control and release provenance review | Visibility gap; native H03 | Visibility gap; native H03 |
| S04 · Sentinel event coverage for investigation | Query Q01 | Visibility gap; native H03 |

The linked assessment gives the required evidence and owner procedure for each platform. Research dates, test results and tier labels in the original analysis below refer to its source revision. The verification above applies to this published working edition.

---

> [!IMPORTANT]
> RESEARCH DRAFT — EXTERNAL VERIFICATION PENDING. Not deployment-ready.

## Navigation

- [00. Report metadata](#section-00)
- [01. Executive briefing](#section-01)
- [02. Incident chronology and intelligence confidence](#section-02)
- [03. Vulnerability intelligence](#section-03)
- [04. Threat actor and campaign intelligence](#section-04)
- [05. Technical vulnerability analysis](#section-05)
- [06. Technical architecture and trust boundaries](#section-06)
- [07. Exposure assessment and asset inventory](#section-07)
- [08. Attack scenarios and attack lifecycle](#section-08)
- [09. Business impact and blast radius](#section-09)
- [10. Dedicated IOC and IOA intelligence register](#section-10)
- [11. Telemetry and forensic visibility](#section-11)
- [12. Indicator-based threat hunting](#section-12)
- [13. Behavior-based threat hunting](#section-13)
- [14. Anomaly-based threat hunting](#section-14)
- [15. Identity and downstream resource hunting](#section-15)
- [16. Product-native forensic investigation](#section-16)
- [17. Detection engineering](#section-17)
- [18. SOC triage and investigation playbook](#section-18)
- [19. Containment, remediation and recovery](#section-19)
- [20. Post-remediation threat hunting](#section-20)
- [21. Detection testing and validation](#section-21)
- [22. Incident closure](#section-22)
- [23. References and unresolved intelligence gaps](#section-23)

<a name="section-00"></a>

## 00. Report metadata

| Field | Value |
|---|---|
| Stable ID | 1password-backend-incident-nov-2026 |
| Product | 1Password service; customer Business telemetry and owned CI/CD assessed separately |
| Incident / CVE | Vendor incident; no assigned CVE established |
| Date / revision | 28 Nov 2026 IST; rev 1 |
| Research cutoff | 28 Nov 2026 UTC (date precision) |
| Tier | RESEARCH DRAFT — EXTERNAL VERIFICATION PENDING |
| Confidence | High for vendor statements; unknown for local exposure and actor |
| Gates | Intelligence PARTIAL; Detection PARTIAL; Validation PARTIAL; Documentation PARTIAL; Operational PARTIAL |
| Hunts | H01–H03 and Q01 V0; NOT DEPLOYMENT READY |
| Promotion | None; independent review and approval pending |

<a name="section-01"></a>

## 01. Executive briefing

Vendor reports a backend intrusion involving corporate source control and CI/CD; some customer account metadata was copied. It states that encrypted customer vault contents and protecting keys were unaffected [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Treat this as an identity and software-delivery trust concern, not evidence of vault theft. Prioritize customer notification verification, phishing preparedness and account activity review; separate the vendor's infrastructure from owned systems.

<a name="section-02"></a>

## 02. Incident chronology and intelligence confidence

- 19 Nov 2026: vendor began investigating indications of compromised corporate GitHub access [E01](https://1password.com/blog/update-on-nov-2026-security-incident).
- 25 Nov: public incident disclosure [E01](https://1password.com/blog/update-on-nov-2026-security-incident).
- 28 Nov: scoped source review for this report; RCA still pending in the retrieved disclosure.

Evidence: [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E02](https://support.1password.com/events-reporting/) [E03](https://support.1password.com/1password-sentinel-integration/) [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_DataConnectorDefinition.json) [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization). Independent forensic confirmation and precise exposure interval remain open.

<a name="section-03"></a>

## 03. Vulnerability intelligence

This is an incident report, not an established product CVE. CVE, CWE, CVSS, EPSS, KEV and patch version: not assigned or not established in retrieved evidence; no invented score. Ransomware association unknown. The vendor reports containment and clean service restoration [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Assess local account exposure only via verified vendor notices and owned audit evidence; no generic vulnerable client version asserted.

<a name="section-04"></a>

## 04. Threat actor and campaign intelligence

No actor identity, motive, geography or targeting attribution established from retrieved vendor evidence [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Account-recovery phishing and downstream identity misuse are defensive hypotheses, not a confirmed campaign. No third-party attribution asserted.

<a name="section-05"></a>

## 05. Technical vulnerability analysis

The disclosed incident involved an employee source-control account and unauthorized backend changes [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Defensive lesson: separate source-control identity, build permissions and production trust; check provenance and authorized release paths. Root cause details are pending. No exploit mechanism, secret values or reproduction instructions supplied.

<a name="section-06"></a>

## 06. Technical architecture and trust boundaries

Conceptual trust boundaries; not a reconstruction of proprietary vendor infrastructure.

```mermaid
flowchart LR
  A[Corporate source control] --> B[Build and release]
  B --> C[Service backend]
  C --> D[Account metadata]
  E[Customer device] --> F[Encrypted vault]
  E --> G[Customer identity and audit]
  G --> H[Authorized SIEM]
```

Keep customer audit evidence separate from vendor infrastructure. Treat vault contents and account metadata as separate data classes.

<a name="section-07"></a>

## 07. Exposure assessment and asset inventory

List owned Business accounts, admins, recovery owners, provisioning integrations, identity provider, approved CI/CD, and audit retention. Verify vendor notices using known channels; only owners can assess account scope. Use customer Events Reporting when configured [E02](https://support.1password.com/events-reporting/). Do not access vendor systems, collect vault contents or infer customer exposure from service usage.

<a name="section-08"></a>

## 08. Attack scenarios and attack lifecycle

| ID | Scenario | Evidence | Hunt | Status |
|---|---|---|---|---|
| S01 | Unexpected recovery or invitation requests | [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E02](https://support.1password.com/events-reporting/) | H01 | Partial; hypothetical local behavior |
| S02 | Account and privileged access changes | [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E02](https://support.1password.com/events-reporting/) [E03](https://support.1password.com/1password-sentinel-integration/) | H02 | Partial; hypothetical local behavior |
| S03 | Source-control and release provenance review | [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) | H03 | Partial; hypothetical local behavior |
| S04 | Sentinel event coverage for investigation | [E02](https://support.1password.com/events-reporting/) [E03](https://support.1password.com/1password-sentinel-integration/) [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_DataConnectorDefinition.json) | Q01 | Partial; visibility gap |

Four candidate investigations, not a validated incident lifecycle. No local persistence, compromise or exfiltration asserted.

<a name="section-09"></a>

## 09. Business impact and blast radius

The vendor describes affected account information as including contact and account metadata, and some invitation/recovery link data; it says vaults were not affected [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Assess privacy and social-engineering risk separately from encrypted secret exposure. Local owners map recovery dependencies, privileged groups, provisioning and business continuity; document RTO/RPO and escalation paths without storing personal data here.

<a name="section-10"></a>

## 10. Dedicated IOC and IOA intelligence register

No malicious atomic indicators published in this scoped disclosure. Full independent public IOC search remains pending. All entries below are analyst hypotheses, not vendor-observed customer compromise.

| ID | Class | Value | Evidence |
|---|---|---|---|
| I01 | behavioral_ioa | Unsolicited 1Password recovery or invitation request with unexplained identity activity | [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E02](https://support.1password.com/events-reporting/) |
| I02 | behavioral_ioa | Unexpected 1Password administrative or privileged access change | [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E02](https://support.1password.com/events-reporting/) [E03](https://support.1password.com/1password-sentinel-integration/) |
| I03 | behavioral_ioa | Unapproved source-control or CI release provenance change in an owned environment | [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) |

No blocking or first/last-seen claims. [JSON](../../../indicators/1password-backend-incident-nov-2026/indicators.json) · [CSV](../../../indicators/1password-backend-incident-nov-2026/indicators.csv).

<a name="section-11"></a>

## 11. Telemetry and forensic visibility

| Evidence | Source | Gap |
|---|---|---|
| Sign-in, audit, item usage | Owned 1Password Events Reporting [E02](https://support.1password.com/events-reporting/) | Confirm retention and event availability |
| Sentinel | OnePasswordEventLogs_CL; TimeGenerated, log_source [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_DataConnectorDefinition.json) | Confirm installed schema, scope and ingest delay |
| Mail and IdP | Authorized local logs | Exact connector and fields unknown |
| Source-control audit | Owned GitHub organization [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) | Confirm audit scope and CI coverage |

Document UTC time, collector, source, SHA-256, scope and custody transfers in restricted case storage. Never place user identifiers, raw events or secrets in this repository.

<a name="section-12"></a>

## 12. Indicator-based threat hunting

No verified malicious IP, domain or file hash to match. Do not use an empty IOC query or block official 1Password services. Use independently verified local indicators only with time and asset scope.

<a name="section-13"></a>

## 13. Behavior-based threat hunting

H01 investigates unsolicited account recovery/invitation requests; H02 reviews account and privilege changes; H03 reviews analogous owned source-control delivery risks. Each requires corroborating evidence and an approved change baseline; do not equate an unusual event with incident attribution.

<a name="section-14"></a>

## 14. Anomaly-based threat hunting

Compare 19–28 Nov UTC with 20 Oct–18 Nov UTC, where retained; distinguish approved provisioning, recovery and administrative activity from unexplained changes. Q01 checks current event-category coverage and does not detect attacks. No baseline completeness asserted.

<a name="section-15"></a>

## 15. Identity and downstream resource hunting

Prioritize account-recovery owners and privileged identities. Review unexplained sign-in, group, access and recovery events through authorized records. Coordinate with IdP owner; avoid requesting or exposing passwords, Secret Keys or recovery material. Vendor reports internal credential rotation and no evidence of customer account takeovers in its investigation [E01](https://1password.com/blog/update-on-nov-2026-security-incident); do not infer local safety from that statement.

<a name="section-16"></a>

## 16. Product-native forensic investigation

These complete read-only procedures are native unless marked Sentinel. No tenant accessed or live action performed.

### H01

| Field | Value |
|---|---|
| ID / title | H01 — Unexpected recovery or invitation requests |
| Objective | Identify account-related social engineering and possible recovery abuse |
| Hypothesis | Exposed contact metadata may enable convincing phishing; no customer campaign asserted |
| Evidence | E01 E02 |
| Scenario | S01 |
| IOC/IOA | I01 (analyst-derived behavior, not malicious IOC) |
| ATT&CK (status) | No observed ATT&CK mapping asserted |
| Platform | Native read-only investigation |
| Telemetry | User reports, message metadata, sign-in attempts and account audit records |
| Fields or native evidence | Use actual local event fields, action, actor, outcome and time; verify coverage |
| Scope and parameters | Owned 1Password Business accounts and approved mail/identity records |
| Lookback / baseline | 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only) |
| Procedure or query | Compare unsolicited provisioning/recovery requests to owner-confirmed tickets and trusted vendor notifications; correlate with account activity in authorized logs. Do not open unexpected links. |
| Logic / threshold | Unapproved recovery plus corroborating identity activity merits escalation; message alone is not account takeover. |
| Expected result and interpretation | Correlated lead or visibility gap; absence is not proof of safety |
| Investigation pivots | Restricted message ID, pseudonymous account, event time, approved ticket |
| False positives | Legitimate invitation or help-desk recovery |
| False negatives | Off-platform phishing, unavailable logs |
| Tuning | Use trusted channel and owner confirmation, not display name |
| Positive fixture | Synthetic unexpected request plus unexplained account change |
| Negative fixture | Synthetic approved recovery |
| Edge fixture | Synthetic missing mail headers |
| Maturity / validation | V0 conceptual, execution NOT EXECUTED |
| Prerequisites | Owner authorization, read-only evidence, UTC normalization and retention |
| Frequency | Daily during 14-day watch |
| Severity / entities | Medium, high when corroborated; account and message |
| SOC response | Preserve evidence and escalate through identity IR |

### H02

| Field | Value |
|---|---|
| ID / title | H02 — Account and privileged access changes |
| Objective | Identify unusual sign-in, group or vault access activity |
| Hypothesis | Potential identity abuse may cause unexplained privileged changes; not observed locally |
| Evidence | E01 E02 E03 |
| Scenario | S02 |
| IOC/IOA | I02 (analyst-derived behavior, not malicious IOC) |
| ATT&CK (status) | No observed ATT&CK mapping asserted |
| Platform | Native read-only investigation |
| Telemetry | Events Reporting sign-in attempts, audit and item usage; approved IdP records |
| Fields or native evidence | Use actual local event fields, action, actor, outcome and time; verify coverage |
| Scope and parameters | Owned 1Password Business tenant |
| Lookback / baseline | 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only) |
| Procedure or query | Review account and group changes and item-usage deviations against prior authorized activity and change records. Validate actor, timestamp, action, outcome in actual event fields; never collect vault contents. |
| Logic / threshold | Unexplained privileged change or unusual access with corroboration triggers investigation. Missing data means unknown. |
| Expected result and interpretation | Correlated lead or visibility gap; absence is not proof of safety |
| Investigation pivots | Account, group, vault identifier held privately, timestamp, change ticket |
| False positives | Approved administrative changes and onboarding |
| False negatives | Retention gaps or uncollected activity |
| Tuning | Disjoint baseline; exclude only approved changes |
| Positive fixture | Synthetic unapproved privilege change with sign-in anomaly |
| Negative fixture | Synthetic approved group update |
| Edge fixture | Synthetic missing actor ID |
| Maturity / validation | V0 conceptual, execution NOT EXECUTED |
| Prerequisites | Owner authorization, read-only evidence, UTC normalization and retention |
| Frequency | Daily and after owner recovery |
| Severity / entities | High for corroborated privilege abuse; account and group |
| SOC response | Escalate to account owner and IR; preserve relevant event IDs |

### H03

| Field | Value |
|---|---|
| ID / title | H03 — Source-control and release provenance review |
| Objective | Assess analogous compromise risk in the organization's own delivery systems |
| Hypothesis | Unexpected source-control access or release provenance may expose an owned build; hypothetical, not a claim about customer compromise |
| Evidence | E01 E05 |
| Scenario | S03 |
| IOC/IOA | I03 (analyst-derived behavior, not malicious IOC) |
| ATT&CK (status) | No observed ATT&CK mapping asserted |
| Platform | Native read-only investigation |
| Telemetry | Organization audit, repository history, reviewed changes, CI run and artifact provenance |
| Fields or native evidence | Use actual local event fields, action, actor, outcome and time; verify coverage |
| Scope and parameters | Authorized GitHub organization and its own CI/CD pipelines |
| Lookback / baseline | 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only) |
| Procedure or query | Compare release commits and build provenance to approved changes; inspect unexplained repository access, workflow/permission changes and artifacts. Reconcile with change owner and IdP events. Do not access vendor systems or secret values. |
| Logic / threshold | An unapproved release or permissions change with independent evidence is a lead; ordinary code changes are not evidence of compromise. |
| Expected result and interpretation | Correlated lead or visibility gap; absence is not proof of safety |
| Investigation pivots | Repository, commit, build ID, change owner, timestamp |
| False positives | Approved automation and releases |
| False negatives | Incomplete Git audit and CI retention |
| Tuning | Use owner-maintained scope and verified release reference |
| Positive fixture | Synthetic release with unapproved workflow change |
| Negative fixture | Synthetic approved signed release |
| Edge fixture | Synthetic missing CI audit history |
| Maturity / validation | V0 conceptual, execution NOT EXECUTED |
| Prerequisites | Owner authorization, read-only evidence, UTC normalization and retention |
| Frequency | Per release plus daily review |
| Severity / entities | High for confirmed provenance discrepancy; repo and build |
| SOC response | Escalate to engineering security owner; preserve artifacts, no live modification |

### Q01

| Field | Value |
|---|---|
| ID / title | Q01 — Sentinel event coverage for investigation |
| Objective | Establish whether the expected account event categories are present across the incident window |
| Hypothesis | Missing or inconsistent telemetry limits investigation; counts alone do not establish compromise |
| Evidence | E02 E03 E04 |
| Scenario | S04 |
| IOC/IOA | No indicator; visibility only |
| ATT&CK (status) | No observed ATT&CK mapping asserted |
| Platform | Microsoft Sentinel |
| Telemetry | OnePasswordEventLogs_CL; TimeGenerated and log_source from connector definition |
| Fields or native evidence | TimeGenerated, log_source (public connector definition); local schema not tested |
| Scope and parameters | A dedicated authorized workspace containing only in-scope account data; default disabled |
| Lookback / baseline | 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only) |
| Procedure or query | Run only with approval in dedicated workspace after setting ApprovedDedicatedWorkspace true; inspect daily event counts. Compare each expected event category to connector health and retention; missing rows mean unknown, not zero activity. Query is a visibility check, not an alert. |
| Logic / threshold | Review counts by category and day; do not interpret as attack signal. Missing categories require ingestion/retention review. |
| Expected result and interpretation | Correlated lead or visibility gap; absence is not proof of safety |
| Investigation pivots | Day, category, count and connector status |
| False positives | Legitimate low usage, disabled event categories, ingest delay |
| False negatives | Missing table, partial ingestion, shared workspace |
| Tuning | Keep default false until scope confirmed; adjust dates and confirm expected data types |
| Positive fixture | Synthetic authorized records within window |
| Negative fixture | Synthetic records outside window or disabled scope |
| Edge fixture | Synthetic missing event category or empty dataset |
| Maturity / validation | V0 conceptual, execution NOT EXECUTED |
| Prerequisites | Authorized read-only dedicated workspace, connector confirmed, scope enabled by owner |
| Frequency | Once per investigation and daily if needed |
| Severity / entities | Informational visibility; workspace and category |
| SOC response | Route coverage gaps to monitoring owner before concluding no compromise |

<a name="section-17"></a>

## 17. Detection engineering

Vendor documents Sentinel integration [E03](https://support.1password.com/1password-sentinel-integration/); connector reference supplies exact table and category names [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_DataConnectorDefinition.json). Q01 is a read-only coverage aid with disabled-by-default scope, not an incident detection or deployment-ready rule. Set its scope true only in an owner-confirmed dedicated workspace. It returns counts, not personal event data. If a category is absent, confirm telemetry coverage instead of claiming zero activity. Parser and tenant validation NOT EXECUTED.

```kql
let ApprovedDedicatedWorkspace = false; // Set true only after owner confirms the workspace contains only in-scope account data.
let Start = datetime(2026-11-19T00:00:00Z);
let End = datetime(2026-11-29T00:00:00Z);
OnePasswordEventLogs_CL
| where ApprovedDedicatedWorkspace and TimeGenerated >= Start and TimeGenerated < End
| where log_source in ('signinattempts', 'auditevents', 'itemusages')
| summarize EventCount=count() by log_source, bin(TimeGenerated, 1d)
| order by TimeGenerated asc
```

[Exact KQL export](../../../detections/Microsoft-Sentinel/1password-backend-incident-nov-2026/Q01.kql). Defender XDR-specific event schema and detection mappings not verified; use native investigations until confirmed.

<a name="section-18"></a>

## 18. SOC triage and investigation playbook

1. Verify vendor notice through known channel and identify impacted account owners.
2. Preserve authorized mail, audit, identity and change evidence.
3. Confirm event coverage with Q01 when authorized; run H01–H03 against scoped records.
4. Escalate corroborated unexplained recovery, privilege or release changes to IR.
5. Record per-account and service disposition; maintain privacy and access controls.

<a name="section-19"></a>

## 19. Containment, remediation and recovery

Vendor advises vigilance for unexpected 1Password-related contact and states routine customer account changes are not required on the disclosed facts [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Follow current official guidance, confirm suspicious notices independently, and have the account owner determine any targeted recovery or credential actions based on evidence. Preserve records before owner-approved changes; plan rollback and continuity for any affected owned integration. No remediation executed.

<a name="section-20"></a>

## 20. Post-remediation threat hunting

Monitor for at least 14 days following local disposition: unexpected recovery requests, administrative changes, unusual account activity and owner-confirmed release discrepancies. Record coverage and exceptions daily; extend where evidence gaps persist. Validate integration health and normal workflows after any authorized change.

<a name="section-21"></a>

## 21. Detection testing and validation

| Gate | Result |
|---|---|
| Intelligence | PARTIAL — vendor disclosure and docs retrieved; RCA and full IOC reconciliation pending |
| Detection | PARTIAL — 3 native hunts, 1 Sentinel visibility query; full scenario and tenant coverage pending |
| Validation | PARTIAL — scoped field, schema-contract and exact artifact checks; parser, synthetic and tenant tests NOT EXECUTED |
| Documentation | PARTIAL — 24 sections and 27 fields per hunt; full-tree QA and diagram render NOT EXECUTED |
| Operational | PARTIAL — owner workflow defined; actual local recovery evidence unavailable |

All V0. Fixture specifications are not executed. No automated alerting or deployment. Scoped bounded secret-pattern check and manual content review are not full repository QA. [Validation](../../../validation/1password-backend-incident-nov-2026/hunt-validation.json) · [Fixtures](../../../tests/1password-backend-incident-nov-2026/fixtures.json).

<a name="section-22"></a>

## 22. Incident closure

Close only after notification status, owners and scoped accounts are dispositioned; relevant logs are reviewed or gaps documented; unexplained findings are resolved or formally accepted; recovery workflow and business continuity checked; post-remediation monitoring completed. No local closure asserted.

<a name="section-23"></a>

## 23. References and unresolved intelligence gaps

- [E01](https://1password.com/blog/update-on-nov-2026-security-incident) — 1Password incident disclosure; publication 2026-11-25; accessed 28 Nov 2026 UTC. First-party account, not independent customer or vendor forensic evidence.
- [E02](https://support.1password.com/events-reporting/) — 1Password Events Reporting; publication not stated; accessed 28 Nov 2026 UTC. Customer telemetry only; does not provide vendor backend evidence.
- [E03](https://support.1password.com/1password-sentinel-integration/) — 1Password Sentinel integration; publication not stated; accessed 28 Nov 2026 UTC. Confirm deployed connector/version and permissions locally.
- [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_DataConnectorDefinition.json) — Microsoft Sentinel connector definition; publication not stated; accessed 28 Nov 2026 UTC. Public schema references only; tenant parser and schema not executed.
- [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) — GitHub organization audit documentation; publication not stated; accessed 28 Nov 2026 UTC. Only authorized organization records; not access to vendor's corporate account.

**Open gaps:** vendor RCA, independently verified exposure dates and affected account scope, comprehensive public IOC reconciliation, local tenant fields and coverage, parser/fixture/renderer/full-tree QA and independent review. No approved revision recorded. Rev 1 initial publication 28 Nov 2026 IST.

[Canonical record](../../../intelligence/1password-backend-incident-nov-2026.json) · [Evidence JSON](../../../validation/1password-backend-incident-nov-2026/evidence.json) · [Evidence CSV](../../../validation/1password-backend-incident-nov-2026/source-evidence.csv) · [Coverage](../../../validation/1password-backend-incident-nov-2026/scenario-coverage.csv) · [Manifest](../../../validation/1password-backend-incident-nov-2026/manifest.json) · [Playbook](../../../playbooks/1password-backend-incident-nov-2026.md).
