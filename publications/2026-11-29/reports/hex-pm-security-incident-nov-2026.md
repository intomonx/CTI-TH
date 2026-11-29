# Hex.pm registry security incident — CVE-2026-129514

**Published working report · 29 November 2026**

[Collection](../README.md) · [Scenario assessments](../../../validation/hex-pm-security-incident-nov-2026/coverage-assessment.json) · [Source revision](https://github.com/intomonx/CTI-TH/blob/6076059bcdb2ebaa1fa37e9a4e495e1dbe453bae/drafts/reports/Hex_pm_CVE-2026-129514_28%20NOV%202026.md)

### Verification for this edition

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-129514 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/129xxx/CVE-2026-129514.json) | Absent from snapshot | — |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. Historical EPSS values in the report retain their original observation date.

All 24 report sections and the source revision were checked. This revision contains no KQL exports.

Independent approval of this issue and live validation remain open. Treat the scenarios and queries as investigation hypotheses. Confirm asset scope, telemetry coverage and event retention before drawing conclusions.

### Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S01 · Self-hosted registry integrity | Visibility gap; native H02 | Visibility gap; native H02 |
| S02 · Package provenance and build integrity | Visibility gap; native H02 | Visibility gap; native H02 |
| S03 · Registry account and publishing activity | Visibility gap; native H02 | Visibility gap; native H02 |
| S04 · Phishing and downstream identity review | Visibility gap; native H02 | Visibility gap; native H02 |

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
| Stable ID | hex-pm-security-incident-nov-2026 |
| Product | Hex.pm registry server; Hex consumers assessed separately |
| CVE/advisory | CVE-2026-129514 / GHSA-9pmm-hf4r-27pg |
| Publication / revision | 28 Nov 2026 IST; rev 1 |
| Research cutoff | 28 Nov 2026 UTC (date precision) |
| Tier | RESEARCH DRAFT — EXTERNAL VERIFICATION PENDING |
| Confidence | High for operator/CNA statements; unknown for local exposure and attribution |
| Gates | Intelligence PARTIAL; Detection PARTIAL; Validation PARTIAL; Documentation PARTIAL; Operational PARTIAL |
| Hunt maturity | H01–H04 V0, NOT DEPLOYMENT READY |
| Promotion history | None; independent verification and approval required |

<a name="section-01"></a>

## 01. Executive briefing

Operator confirms a registry-server compromise on 23 Nov, not a confirmed malicious package release [E01](https://hex.pm/blog/security-incident-on-hexpm). CNA identifies critical CVE-2026-129514 [E02](https://cna.erlef.org/cves/CVE-2026-129514.html). Prioritize registry owners, maintainers and build-system owners. Separate actual vendor incident from possible consumer exposure: assess dependency origin and provenance, follow official account guidance, and retain evidence. A clean build alone does not exclude account exposure.

<a name="section-02"></a>

## 02. Incident chronology and intelligence confidence

| Date (UTC) | Source-supported event |
|---|---|
| 23 Nov 2026 | Operator detected exploitation, blocked traffic and deployed a correction [E01](https://hex.pm/blog/security-incident-on-hexpm) |
| 24 Nov 2026 | Operator disclosure and CNA/advisory publication [E01](https://hex.pm/blog/security-incident-on-hexpm) [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) |
| 27 Nov 2026 | EPSS snapshot [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) |

Evidence register: [E01](https://hex.pm/blog/security-incident-on-hexpm) [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html). No independent customer forensic evidence supplied; attribution and signing-transition status unresolved.

<a name="section-03"></a>

## 03. Vulnerability intelligence

| Field | Value |
|---|---|
| CWE | CWE-502 [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) |
| CNA CVSS | 4.0 10.0; CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:A [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) |
| EPSS | 0.03162 (3.162%), percentile 0.88752, 27 Nov [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) |
| KEV | Unknown: official feed retrieval returned 403; due date unknown |
| Affected hosted service | 2016-02-23 to before 2026-11-23 [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) |
| Affected server source | ab1bbcef7cc8395d1056d3b1aa6a174353492d59 to before 379b0a29bcc95164249f38ad7d772a37a8ff9533 [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) |
| Fixed server source | 379b0a29bcc95164249f38ad7d772a37a8ff9533 [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) |
| Client version | Not the same version range; verify vendor release guidance |
| Ransomware | Unknown |

No local build or patch state asserted. EPSS is predictive, not evidence against actual exploitation.

<a name="section-04"></a>

## 04. Threat actor and campaign intelligence

Actor, campaign, geography, motivation and victim distribution are unknown in reviewed operator/CNA sources [E01](https://hex.pm/blog/security-incident-on-hexpm) [E02](https://cna.erlef.org/cves/CVE-2026-129514.html). Do not attribute activity to any prior supply-chain campaign. Customer phishing and dependency misuse are defensive hypotheses, not observed findings.

<a name="section-05"></a>

## 05. Technical vulnerability analysis

The CNA describes unsafe deserialization in registry request handling, allowing unauthenticated server-side execution [E02](https://cna.erlef.org/cves/CVE-2026-129514.html). This affects registry server trust boundaries, not automatically every downstream dependency or client. No reproduction instructions, exploit payloads or probing provided.

<a name="section-06"></a>

## 06. Technical architecture and trust boundaries

Conceptual analyst architecture, not an assertion of local topology.

```mermaid
flowchart LR
  A[Registry client] --> B[Registry service]
  B --> C[Package storage]
  B --> D[Account data]
  A --> E[Build pipeline]
  E --> F[Deployed artifact]
  B --> G[Audit and error records]
```

Trust boundaries: registry service and data stores; registry to consuming build; build to deployment. Inventory owners at each boundary.

<a name="section-07"></a>

## 07. Exposure assessment and asset inventory

Using existing CMDB, approved release records and CI configuration, enumerate owned Hex consumers and any self-hosted registry. Record running server revision, verified fix ancestry, package sources, signature verification settings, account owners, log retention and dependent services. Compare against CNA range [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) and client configuration guidance [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html). Assign affected, unaffected, patched-with-evidence or unknown; no live probing.

<a name="section-08"></a>

## 08. Attack scenarios and attack lifecycle

| Scenario | Evidence | Investigation | Coverage |
|---|---|---|---|
| S01 Self-hosted registry integrity | [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) | H01 | Partial — V0; source-reported incident, local exposure hypothetical |
| S02 Package provenance and build integrity | [E01](https://hex.pm/blog/security-incident-on-hexpm) [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html) | H02 | Partial — V0; hypothesis only |
| S03 Registry account and publishing activity | [E01](https://hex.pm/blog/security-incident-on-hexpm) | H03 | Partial — V0; hypothesis only |
| S04 Phishing and downstream identity review | [E01](https://hex.pm/blog/security-incident-on-hexpm) | H04 | Partial — V0; hypothesis only |

Four candidate scenarios, none independently validated. No inferred persistence, exfiltration or customer compromise.

<a name="section-09"></a>

## 09. Business impact and blast radius

Operator found no unexpected package modifications, but unlogged database reads and some private reads could not be ruled out [E01](https://hex.pm/blog/security-incident-on-hexpm). Assess conditional confidentiality exposure separately from supply-chain integrity. Business owners map builds, release signing, package publishing identities, repositories and dependent production systems. Record RTO/RPO locally; no customer outage asserted.

<a name="section-10"></a>

## 10. Dedicated IOC and IOA intelligence register

No malicious atomic IOCs published in this scoped evidence set; full public IOC reconciliation remains pending. The commit IDs in §03 are software provenance, not malicious file hashes.

| ID | Class | Value | Evidence | Handling |
|---|---|---|---|---|
| I01 | exposure | Registry deployed revision before confirmed fix or unknown ancestry | [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) | enrich; not a blocklist |
| I02 | behavioral_ioa | Unapproved dependency source or unexplained package integrity mismatch | [E01](https://hex.pm/blog/security-incident-on-hexpm) [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html) | hunt; not a blocklist |
| I03 | behavioral_ioa | Unapproved package release or ownership change | [E01](https://hex.pm/blog/security-incident-on-hexpm) | hunt; not a blocklist |
| I04 | behavioral_ioa | Unexpected Hex-themed recovery request with independent identity anomaly | [E01](https://hex.pm/blog/security-incident-on-hexpm) | hunt; not a blocklist |

First/last seen and campaign are null. [JSON](../../../indicators/hex-pm-security-incident-nov-2026/indicators.json) · [CSV](../../../indicators/hex-pm-security-incident-nov-2026/indicators.csv).

<a name="section-11"></a>

## 11. Telemetry and forensic visibility

| Evidence plane | Required existing evidence | Gap / alternative |
|---|---|---|
| Registry owner | Deployment provenance, errors, approved releases | Confirm retention and running revision |
| Consumer CI | Build metadata, lock history, source configuration | Compare signed/approved release records |
| Account | Package releases, ownership and identity audit | Ask owner for restricted records if missing |
| Email | Reported messages and identity events | Use approved support verification |

For each acquisition record collector role, UTC timestamp, source, scope, SHA-256 and transfers in restricted case storage; no personal data or secrets in repo. No actual connector/table schema verified; native procedures used.

<a name="section-12"></a>

## 12. Indicator-based threat hunting

Do not deploy an empty IOC query or block official package infrastructure. Where local security tooling contains independently verified incident indicators, use approved time-scoped exact matching, asset scope and source provenance. This draft contains no malicious atomic indicators; H01–H04 cover exposure and behavior hypotheses.

<a name="section-13"></a>

## 13. Behavior-based threat hunting

H01 reviews registry build provenance; H02 reviews dependency integrity. Use actual build history rather than interpreting generic process or network alerts as incident evidence. H03 covers unauthorized package-management changes; correlate independently before escalating.

<a name="section-14"></a>

## 14. Anomaly-based threat hunting

Use 23–28 Nov UTC as current window, 24 Oct–22 Nov UTC as disjoint comparison window when retained. Compare approved versus unexpected package releases, source configuration changes and recovery events. New projects and approved changes are expected exceptions; missing baseline means unknown, not anomalous.

<a name="section-15"></a>

## 15. Identity and downstream resource hunting

H03/H04: package maintainers and service owners review unexpected release, ownership, recovery and sign-in changes; correlate approved tickets and known release identities. Vendor reports replacing infrastructure credentials after the incident [E01](https://hex.pm/blog/security-incident-on-hexpm); local credentials are not presumed compromised. No credential testing, exposure of tokens or changes performed.

<a name="section-16"></a>

## 16. Product-native forensic investigation

All investigations are scoped to owned systems and existing records. Use these four complete analyst-authored native hunt specifications; no live execution performed.

### H01

| Field | Value |
|---|---|
| ID / title | H01 — Self-hosted registry integrity |
| Objective | Identify affected or unverified registry deployments |
| Hypothesis | A deployed source revision may predate the fixed build |
| Evidence | E02 E03 |
| Scenario | S01 |
| IOC/IOA | I01 (contextual exposure/behavior, not malicious IOC) |
| ATT&CK (status) | Not asserted; no observed ATT&CK mapping from this review |
| Platform | Native read-only investigation |
| Telemetry | Release records, build provenance, running revision, service owner |
| Fields or native evidence | Use actual local field names for event time, asset/account, action, outcome and relevant provenance; schema unverified |
| Scope and parameters | Owned registry and deployment inventory |
| Lookback / baseline | 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained |
| Procedure or query | Compare running revision to approved fixed ancestry using existing release records; mark unverified ancestry unknown. Review registry errors and approved deployments with service owner. |
| Logic / threshold | Affected or unknown ancestry requires investigation; error alone is not compromise. |
| Expected result and interpretation | Correlated lead with source and timestamp; absence does not establish safety |
| Investigation pivots | Build ID, asset, time, change ticket |
| False positives | Approved backport; different registry implementation |
| False negatives | Incomplete inventory or build provenance |
| Tuning | Only compare vendor-confirmed lineage; no live probing |
| Positive fixture | Synthetic pre-fix build in inventory |
| Negative fixture | Synthetic verified fixed deployment |
| Edge fixture | Synthetic missing running revision |
| Maturity / validation | V0 — conceptual; execution NOT EXECUTED |
| Prerequisites | Authorized read-only evidence, owner, UTC timestamps, coverage and retention checks |
| Frequency | Daily until exposure disposition |
| Severity / entities | High for affected exposed owned server; service and owner |
| SOC response | Escalate to registry owner for patch decision and forensic review |

### H02

| Field | Value |
|---|---|
| ID / title | H02 — Package provenance and build integrity |
| Objective | Identify untrusted dependency acquisition or unexplained integrity changes |
| Hypothesis | A consumer could have downloaded from an untrusted mirror or used weakened integrity controls; not observed in incident |
| Evidence | E01 E05 |
| Scenario | S02 |
| IOC/IOA | I02 (contextual exposure/behavior, not malicious IOC) |
| ATT&CK (status) | Not asserted; no observed ATT&CK mapping from this review |
| Platform | Native read-only investigation |
| Telemetry | CI artifact metadata, dependency lock history, approved repository configuration, preserved logs |
| Fields or native evidence | Use actual local field names for event time, asset/account, action, outcome and relevant provenance; schema unverified |
| Scope and parameters | Owned Hex consumer CI projects |
| Lookback / baseline | 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained |
| Procedure or query | Compare dependency source, lockfile and approved repository/signature configuration to prior trusted build. Investigate integrity mismatch with release owner; do not fetch suspicious artifacts. |
| Logic / threshold | Unapproved source or unexplained integrity mismatch is a lead; corroborate before declaring compromise. |
| Expected result and interpretation | Correlated lead with source and timestamp; absence does not establish safety |
| Investigation pivots | Project, package version, build ID, source, approval |
| False positives | Approved dependency update or authorized internal repository |
| False negatives | Missing logs or compromised baseline |
| Tuning | Require independent trusted reference; distinguish public registry from private internal repositories |
| Positive fixture | Synthetic unexpected mirror and unexplained checksum mismatch |
| Negative fixture | Synthetic approved package change with matching provenance |
| Edge fixture | Synthetic absent checksum or truncated logs |
| Maturity / validation | V0 — conceptual; execution NOT EXECUTED |
| Prerequisites | Authorized read-only evidence, owner, UTC timestamps, coverage and retention checks |
| Frequency | Per build review and daily during triage |
| Severity / entities | High for confirmed mismatch; project and build |
| SOC response | Quarantine affected build artifacts through authorized owner and preserve records |

### H03

| Field | Value |
|---|---|
| ID / title | H03 — Registry account and publishing activity |
| Objective | Review account and package-management anomalies after potential data exposure |
| Hypothesis | Credential or session misuse may manifest in unusual package ownership or releases; hypothetical |
| Evidence | E01 |
| Scenario | S03 |
| IOC/IOA | I03 (contextual exposure/behavior, not malicious IOC) |
| ATT&CK (status) | Not asserted; no observed ATT&CK mapping from this review |
| Platform | Native read-only investigation |
| Telemetry | Available account records, release history, organization administration and IdP logs |
| Fields or native evidence | Use actual local field names for event time, asset/account, action, outcome and relevant provenance; schema unverified |
| Scope and parameters | Owned Hex organizations and package accounts |
| Lookback / baseline | 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained |
| Procedure or query | Compare release and ownership changes to authorized CI and change tickets; check identity events around unexplained changes; confirm vendor notification via known channel. |
| Logic / threshold | Unapproved release or ownership change requires independent corroboration; unavailable records remain unknown. |
| Expected result and interpretation | Correlated lead with source and timestamp; absence does not establish safety |
| Investigation pivots | Account alias in restricted case, package, version, release time, owner |
| False positives | Legitimate release or owner transfer |
| False negatives | Unlogged reads; incomplete account history |
| Tuning | Exclude documented approved operations; keep separate baseline |
| Positive fixture | Synthetic unexpected ownership change with missing ticket |
| Negative fixture | Synthetic approved release by known maintainer |
| Edge fixture | Synthetic missing ownership history |
| Maturity / validation | V0 — conceptual; execution NOT EXECUTED |
| Prerequisites | Authorized read-only evidence, owner, UTC timestamps, coverage and retention checks |
| Frequency | Daily for 14 days after recovery decisions, adjusted by owner |
| Severity / entities | High for unapproved release with corroboration; package and owner |
| SOC response | Escalate to package owner and IR; follow vendor account recovery guidance |

### H04

| Field | Value |
|---|---|
| ID / title | H04 — Phishing and downstream identity review |
| Objective | Find suspicious registry-themed requests and unauthorized account recovery |
| Hypothesis | Potentially disclosed account metadata may support social engineering; no observed campaign asserted |
| Evidence | E01 |
| Scenario | S04 |
| IOC/IOA | I04 (contextual exposure/behavior, not malicious IOC) |
| ATT&CK (status) | Not asserted; no observed ATT&CK mapping from this review |
| Platform | Native read-only investigation |
| Telemetry | Mail security records, user reports, identity and ticket history |
| Fields or native evidence | Use actual local field names for event time, asset/account, action, outcome and relevant provenance; schema unverified |
| Scope and parameters | Owned email and identity environment, known Hex maintainers |
| Lookback / baseline | 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained |
| Procedure or query | Review suspicious Hex-themed messages reported by users; compare sender authentication and request context with verified vendor channel. Correlate unexpected recovery or sign-in events using local identity records. |
| Logic / threshold | Suspicious message plus unexplained identity event is higher-priority lead; no automated block from theme alone. |
| Expected result and interpretation | Correlated lead with source and timestamp; absence does not establish safety |
| Investigation pivots | Message ID, recipient pseudonym, identity event time, support ticket |
| False positives | Legitimate vendor notification or approved recovery |
| False negatives | Unavailable mail telemetry or off-platform social engineering |
| Tuning | Use known sender validation and approved ticket context; do not retain secrets |
| Positive fixture | Synthetic unsolicited reset-themed email and unexpected recovery |
| Negative fixture | Synthetic verified vendor notice and no identity anomaly |
| Edge fixture | Synthetic message without headers |
| Maturity / validation | V0 — conceptual; execution NOT EXECUTED |
| Prerequisites | Authorized read-only evidence, owner, UTC timestamps, coverage and retention checks |
| Frequency | Daily during 14-day monitoring window |
| Severity / entities | Medium initially, high with corroboration; account and message |
| SOC response | Preserve headers in restricted storage; route to identity IR |

<a name="section-17"></a>

## 17. Detection engineering

Native hunts only; Microsoft Sentinel/Defender schemas and mappings for this specific registry/CI data have not been verified. No KQL blocks provided rather than inventing tables. For eventual engineering, map normalized local event fields with owner approval, require ingestion coverage and use independently tested filters. Entity and severity guidance is in each hunt. All V0, not deployment-ready.

<a name="section-18"></a>

## 18. SOC triage and investigation playbook

1. Identify service owner and classify registry versus consumer exposure.
2. Preserve approved deployment, CI, package and account records.
3. Run H01–H04 read-only when authorized; record gaps and scope.
4. Escalate unexplained integrity or account change to incident response with corroboration.
5. Track affected builds and owners; avoid organization-wide conclusions from a single missing record.

<a name="section-19"></a>

## 19. Containment, remediation and recovery

Operator recommends account password/2FA reset and using the official package service rather than untrusted mirrors while registry-signing changes were pending [E01](https://hex.pm/blog/security-incident-on-hexpm). Verify latest vendor guidance before owner-approved changes. Self-hosted owners review patched ancestry, plan safe change and rollback. Consumers preserve evidence, independently verify build provenance, quarantine suspicious artifacts through authorized process, then rebuild from approved dependencies if warranted. No actual containment or changes performed.

<a name="section-20"></a>

## 20. Post-remediation threat hunting

For at least 14 days after owner-approved recovery, review unexpected release/ownership events, package provenance and identity recovery anomalies daily; extend if gaps persist. Record dates, covered assets, source retention and findings. Review trusted registry configuration after upgrades; do not relax signature checks.

<a name="section-21"></a>

## 21. Detection testing and validation

| Gate | Result and basis |
|---|---|
| Intelligence | PARTIAL — source-backed CNA and operator facts, full IOC/KEV and latest signing status pending |
| Detection | PARTIAL — four native V0 procedures; full scenario denominator and Microsoft mappings unverified |
| Validation | PARTIAL — scoped structural/schema field checks and consistency only; local execution NOT EXECUTED |
| Documentation | PARTIAL — 24 sections and 27 fields/hunt; full CI and Mermaid render NOT EXECUTED |
| Operational | PARTIAL — actionable owner workflow, local recovery evidence unavailable |

Fixture specifications (positive, negative, edge) are not executed. No parser, tenant, backtest, Mermaid or live tests run. Scoped draft checks use deterministic serialization, schema-contract checks and bounded secret-pattern scan plus manual review; not a full repository QA result. [Validation](../../../validation/hex-pm-security-incident-nov-2026/hunt-validation.json) · [Fixtures](../../../tests/hex-pm-security-incident-nov-2026/fixtures.json).

<a name="section-22"></a>

## 22. Incident closure

Close a local case only after every scoped registry/build/account owner records disposition, provenance or patch evidence is verified, unexplained findings resolved or formally accepted, monitoring interval completed, and recovery/continuity tested by the owner. No closure asserted in this draft.

<a name="section-23"></a>

## 23. References and unresolved intelligence gaps

- [E01](https://hex.pm/blog/security-incident-on-hexpm) — Hex operator; publication 2026-11-24; accessed 28 Nov 2026 UTC. First-party incident findings; not customer telemetry.
- [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) — EEF CNA; publication 2026-11-24; accessed 28 Nov 2026 UTC. Source repository version range is not the Hex client version.
- [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) — Hex vendor advisory; publication 2026-11-24; accessed 28 Nov 2026 UTC. Same project disclosure; not independent forensic verification.
- [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) — FIRST EPSS; publication not stated; accessed 28 Nov 2026 UTC. Predictive score does not negate confirmed exploitation.
- [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html) — Hex client configuration documentation; publication not stated; accessed 28 Nov 2026 UTC. Current public documentation; local version and settings not assessed.
- Official KEV feed: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json (HTTP 403 on this run).

**Open gaps:** current registry-signing migration and client release; complete public indicator and related advisory reconciliation; independent customer evidence, attribution, source build applicability, exact local schemas and scope; Microsoft-specific mappings; actual detection, renderer and full-tree QA. Review related CVEs separately; do not treat them as aliases. Research Draft, independent review and revision-specific approval pending.

[Canonical record](../../../intelligence/hex-pm-security-incident-nov-2026.json) · [Evidence JSON](../../../validation/hex-pm-security-incident-nov-2026/evidence.json) · [Evidence CSV](../../../validation/hex-pm-security-incident-nov-2026/source-evidence.csv) · [Coverage](../../../validation/hex-pm-security-incident-nov-2026/scenario-coverage.csv) · [Manifest](../../../validation/hex-pm-security-incident-nov-2026/manifest.json) · [Playbook](../../../playbooks/hex-pm-security-incident-nov-2026.md).

Revision 1: initial publication, 28 Nov 2026 IST.
