# Hex.pm registry security incident — CVE-2026-129514

Hex reported unauthorized execution on its registry servers on 23 November. The operator found no unexpected package modifications. Gaps in read logging left some confidentiality questions open.

## Investigate

For a dependent build, compare package identity and checksums with trusted release records. For registry accounts, review publishing activity and sessions separately from package integrity.

## Respond

Follow the operator's password, two-factor and client-update guidance. Use the official package service and verify the registry-signing transition before relying on a mirror.

## Disclosure timeline and confidence

| Date (UTC) | Source-supported event |
|---|---|
| 23 Nov 2026 | Operator detected exploitation, blocked traffic and deployed a correction [E01](https://hex.pm/blog/security-incident-on-hexpm) |
| 24 Nov 2026 | Operator disclosure and CNA/advisory publication [E01](https://hex.pm/blog/security-incident-on-hexpm) [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) |
| 27 Nov 2026 | EPSS snapshot [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) |

Evidence register: [E01](https://hex.pm/blog/security-incident-on-hexpm) [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html). No independent customer forensic evidence supplied; attribution and signing-transition status unresolved.

Actor, campaign, geography, motivation and victim distribution are unknown in reviewed operator/CNA sources [E01](https://hex.pm/blog/security-incident-on-hexpm) [E02](https://cna.erlef.org/cves/CVE-2026-129514.html). Do not attribute activity to any prior supply-chain campaign. Customer phishing and dependency misuse are defensive hypotheses, not observed findings.

## Affected versions and exposure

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

Using existing CMDB, approved release records and CI configuration, enumerate owned Hex consumers and any self-hosted registry. Record running server revision, verified fix ancestry, package sources, signature verification settings, account owners, log retention and dependent services. Compare against CNA range [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) and client configuration guidance [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html). Assign affected, unaffected, patched-with-evidence or unknown; no live probing.

## Business impact and telemetry

Operator found no unexpected package modifications, but unlogged database reads and some private reads could not be ruled out [E01](https://hex.pm/blog/security-incident-on-hexpm). Assess conditional confidentiality exposure separately from supply-chain integrity. Business owners map builds, release signing, package publishing identities, repositories and dependent production systems. Record RTO/RPO locally; no customer outage asserted.

| Evidence plane | Required existing evidence | Gap / alternative |
|---|---|---|
| Registry owner | Deployment provenance, errors, approved releases | Confirm retention and running revision |
| Consumer CI | Build metadata, lock history, source configuration | Compare signed/approved release records |
| Account | Package releases, ownership and identity audit | Ask owner for restricted records if missing |
| Email | Reported messages and identity events | Use approved support verification |

For each acquisition record collector role, UTC timestamp, source, scope, SHA-256 and transfers in restricted case storage; no personal data or secrets in repo. No actual connector/table schema verified; native procedures used.

## Incident response and recovery

1. Identify service owner and classify registry versus consumer exposure.
2. Preserve approved deployment, CI, package and account records.
3. Run H01–H04 read-only when authorized; record gaps and scope.
4. Escalate unexplained integrity or account change to incident response with corroboration.
5. Track affected builds and owners; avoid organization-wide conclusions from a single missing record.

Operator recommends account password/2FA reset and using the official package service rather than untrusted mirrors while registry-signing changes were pending [E01](https://hex.pm/blog/security-incident-on-hexpm). Verify latest vendor guidance before owner-approved changes. Self-hosted owners review patched ancestry, plan safe change and rollback. Consumers preserve evidence, independently verify build provenance, quarantine suspicious artifacts through authorized process, then rebuild from approved dependencies if warranted. No actual containment or changes performed.

For at least 14 days after owner-approved recovery, review unexpected release/ownership events, package provenance and identity recovery anomalies daily; extend if gaps persist. Record dates, covered assets, source retention and findings. Review trusted registry configuration after upgrades; do not relax signature checks.

Close a local case only after every scoped registry/build/account owner records disposition, provenance or patch evidence is verified, unexplained findings resolved or formally accepted, monitoring interval completed, and recovery/continuity tested by the owner. No closure asserted in this draft.

## Publication evidence, 29 November 2026

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-129514 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/129xxx/CVE-2026-129514.json) | Absent from snapshot | — |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. EPSS values use the observation dates in the published report.

This revision contains no KQL exports.

## Investigation diagrams

<details>
<summary>Architecture and trust boundaries</summary>

```mermaid
flowchart LR
  A[Registry client] --> B[Registry service]
  B --> C[Package storage]
  B --> D[Account data]
  A --> E[Build pipeline]
  E --> F[Deployed artifact]
  B --> G[Audit and error records]
```

</details>

## Scenario coverage

**S01** · Self-hosted registry integrity

- **Sentinel** · Native investigation or visibility gap. Provider-side incident. Customer Sentinel data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Self-hosted registry integrity. Hunts: H02.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Self-hosted registry integrity. Hunts: H02.

**S02** · Package provenance and build integrity

- **Sentinel** · Native investigation or visibility gap. Provider-side incident. Customer Sentinel data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Package provenance and build integrity. Hunts: H02.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Package provenance and build integrity. Hunts: H02.

**S03** · Registry account and publishing activity

- **Sentinel** · Native investigation or visibility gap. Provider-side incident. Customer Sentinel data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Registry account and publishing activity. Hunts: H02.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Registry account and publishing activity. Hunts: H02.

**S04** · Phishing and downstream identity review

- **Sentinel** · Native investigation or visibility gap. Provider-side incident. Customer Sentinel data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Phishing and downstream identity review. Hunts: H02.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Phishing and downstream identity review. Hunts: H02.

## Hunting queries and procedures

<details>
<summary>Shared hunt specifications</summary>

| Applies to | Field | Archived guidance |
|---|---|---|
| All hunts | ATT&CK (status) | Not asserted; no observed ATT&CK mapping from this review |
| All hunts | Platform | Native read-only investigation |
| All hunts | Fields or native evidence | Use actual local field names for event time, asset/account, action, outcome and relevant provenance; schema unverified |
| All hunts | Expected result and interpretation | Correlated lead with source and timestamp; absence does not establish safety |
| All hunts | Validation at time of drafting | V0 — conceptual; execution NOT EXECUTED |
| All hunts | Prerequisites | Authorized read-only evidence, owner, UTC timestamps, coverage and retention checks |
| H03, H04 | Evidence | E01 |

</details>

<details>
<summary>H01 · Self-hosted registry integrity</summary>

- **Objective** · Identify affected or unverified registry deployments
- **Data** · Release records, build provenance, running revision, service owner
- **Lookback** · 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained
- **Procedure** · Compare running revision to approved fixed ancestry using existing release records; mark unverified ancestry unknown. Review registry errors and approved deployments with service owner.
- **Decision** · Affected or unknown ancestry requires investigation; error alone is not compromise.
- **False positives** · Approved backport; different registry implementation
- **Blind spots** · Incomplete inventory or build provenance
- **Follow-up** · Build ID, asset, time, change ticket
- **Hypothesis** · A deployed source revision may predate the fixed build
- **Evidence** · E02 E03
- **Scenario** · S01
- **IOC/IOA** · I01 (contextual exposure/behavior, not malicious IOC)
- **Scope and parameters** · Owned registry and deployment inventory
- **Tuning** · Only compare vendor-confirmed lineage; no live probing
- **Positive fixture** · Synthetic pre-fix build in inventory
- **Negative fixture** · Synthetic verified fixed deployment
- **Edge fixture** · Synthetic missing running revision
- **Frequency** · Daily until exposure disposition
- **Severity / entities** · High for affected exposed owned server; service and owner
- **SOC response** · Escalate to registry owner for patch decision and forensic review

</details>

<details>
<summary>H02 · Package provenance and build integrity</summary>

- **Objective** · Identify untrusted dependency acquisition or unexplained integrity changes
- **Data** · CI artifact metadata, dependency lock history, approved repository configuration, preserved logs
- **Lookback** · 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained
- **Procedure** · Compare dependency source, lockfile and approved repository/signature configuration to prior trusted build. Investigate integrity mismatch with release owner; do not fetch suspicious artifacts.
- **Decision** · Unapproved source or unexplained integrity mismatch is a lead; corroborate before declaring compromise.
- **False positives** · Approved dependency update or authorized internal repository
- **Blind spots** · Missing logs or compromised baseline
- **Follow-up** · Project, package version, build ID, source, approval
- **Hypothesis** · A consumer could have downloaded from an untrusted mirror or used weakened integrity controls; not observed in incident
- **Evidence** · E01 E05
- **Scenario** · S02
- **IOC/IOA** · I02 (contextual exposure/behavior, not malicious IOC)
- **Scope and parameters** · Owned Hex consumer CI projects
- **Tuning** · Require independent trusted reference; distinguish public registry from private internal repositories
- **Positive fixture** · Synthetic unexpected mirror and unexplained checksum mismatch
- **Negative fixture** · Synthetic approved package change with matching provenance
- **Edge fixture** · Synthetic absent checksum or truncated logs
- **Frequency** · Per build review and daily during triage
- **Severity / entities** · High for confirmed mismatch; project and build
- **SOC response** · Quarantine affected build artifacts through authorized owner and preserve records

</details>

<details>
<summary>H03 · Registry account and publishing activity</summary>

- **Objective** · Review account and package-management anomalies after potential data exposure
- **Data** · Available account records, release history, organization administration and IdP logs
- **Lookback** · 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained
- **Procedure** · Compare release and ownership changes to authorized CI and change tickets; check identity events around unexplained changes; confirm vendor notification via known channel.
- **Decision** · Unapproved release or ownership change requires independent corroboration; unavailable records remain unknown.
- **False positives** · Legitimate release or owner transfer
- **Blind spots** · Unlogged reads; incomplete account history
- **Follow-up** · Account alias in restricted case, package, version, release time, owner
- **Hypothesis** · Credential or session misuse may manifest in unusual package ownership or releases; hypothetical
- **Scenario** · S03
- **IOC/IOA** · I03 (contextual exposure/behavior, not malicious IOC)
- **Scope and parameters** · Owned Hex organizations and package accounts
- **Tuning** · Exclude documented approved operations; keep separate baseline
- **Positive fixture** · Synthetic unexpected ownership change with missing ticket
- **Negative fixture** · Synthetic approved release by known maintainer
- **Edge fixture** · Synthetic missing ownership history
- **Frequency** · Daily for 14 days after recovery decisions, adjusted by owner
- **Severity / entities** · High for unapproved release with corroboration; package and owner
- **SOC response** · Escalate to package owner and IR; follow vendor account recovery guidance

</details>

<details>
<summary>H04 · Phishing and downstream identity review</summary>

- **Objective** · Find suspicious registry-themed requests and unauthorized account recovery
- **Data** · Mail security records, user reports, identity and ticket history
- **Lookback** · 23–28 Nov 2026 UTC, extend as justified; compare with 24 Oct–22 Nov UTC non-overlapping baseline if retained
- **Procedure** · Review suspicious Hex-themed messages reported by users; compare sender authentication and request context with verified vendor channel. Correlate unexpected recovery or sign-in events using local identity records.
- **Decision** · Suspicious message plus unexplained identity event is higher-priority lead; no automated block from theme alone.
- **False positives** · Legitimate vendor notification or approved recovery
- **Blind spots** · Unavailable mail telemetry or off-platform social engineering
- **Follow-up** · Message ID, recipient pseudonym, identity event time, support ticket
- **Hypothesis** · Potentially disclosed account metadata may support social engineering; no observed campaign asserted
- **Scenario** · S04
- **IOC/IOA** · I04 (contextual exposure/behavior, not malicious IOC)
- **Scope and parameters** · Owned email and identity environment, known Hex maintainers
- **Tuning** · Use known sender validation and approved ticket context; do not retain secrets
- **Positive fixture** · Synthetic unsolicited reset-themed email and unexpected recovery
- **Negative fixture** · Synthetic verified vendor notice and no identity anomaly
- **Edge fixture** · Synthetic message without headers
- **Frequency** · Daily during 14-day monitoring window
- **Severity / entities** · Medium initially, high with corroboration; account and message
- **SOC response** · Preserve headers in restricted storage; route to identity IR

</details>

## Indicators and observables

[Open the 4 indicator records](../indicators/hex-pm-security-incident-nov-2026.json). Classifications in the original register include 3 behavioral ioa, 1 exposure.

## Sources

[hex.pm](https://hex.pm/blog/security-incident-on-hexpm) · [CVE-2026-129514](https://www.cve.org/CVERecord?id=CVE-2026-129514)

<details>
<summary>Source register</summary>

- [E01](https://hex.pm/blog/security-incident-on-hexpm) — Hex operator; publication 2026-11-24; accessed 28 Nov 2026 UTC. First-party incident findings; not customer telemetry.

- [E02](https://cna.erlef.org/cves/CVE-2026-129514.html) — EEF CNA; publication 2026-11-24; accessed 28 Nov 2026 UTC. Source repository version range is not the Hex client version.

- [E03](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) — Hex vendor advisory; publication 2026-11-24; accessed 28 Nov 2026 UTC. Same project disclosure; not independent forensic verification.

- [E04](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) — FIRST EPSS; publication not stated; accessed 28 Nov 2026 UTC. Predictive score does not negate confirmed exploitation.

- [E05](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html) — Hex client configuration documentation; publication not stated; accessed 28 Nov 2026 UTC. Current public documentation; local version and settings not assessed.

- Official KEV feed: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json (HTTP 403 on this run).

</details>

<details>
<summary>Evidence register</summary>

| ID | Finding and limitations | Source date | Reference |
|---|---|---|---|
| E01 | Operator reports exploitation on Nov 23, patched service, credential rotation, no unexpected package writes found; unlogged reads leave confidentiality unresolved. Registry signing transition was pending in the disclosure. First-party incident findings; not customer telemetry. | 2026-11-24 | [Source](https://hex.pm/blog/security-incident-on-hexpm) |
| E02 | CVE-2026-129514, CWE-502, CVSS 4.0 10.0; actively exploited against the hosted registry; affected source range and fix identified. Source repository version range is not the Hex client version. | 2026-11-24 | [Source](https://cna.erlef.org/cves/CVE-2026-129514.html) |
| E03 | GHSA-9pmm-hf4r-27pg confirms patched hosted service date and fixed source commit. Same project disclosure; not independent forensic verification. | 2026-11-24 | [Source](https://github.com/hexpm/hexpm/security/advisories/GHSA-9pmm-hf4r-27pg) |
| E04 | 2026-11-27 score 0.031620000; percentile 0.887520000. Predictive score does not negate confirmed exploitation. | Unknown; observed 2026-11-28 | [Source](https://api.first.org/data/v1/epss?cve=CVE-2026-129514) |
| E05 | Client supports registry signature verification; review local configuration for disabled verification. Current public documentation; local version and settings not assessed. | Unknown; observed 2026-11-28 | [Source](https://hex.hexdocs.pm/Mix.Tasks.Hex.Config.html) |

</details>

[Publication record and source revision](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/publications/2026-11-29/reports/hex-pm-security-incident-nov-2026.md) · [Detailed platform assessment](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/hex-pm-security-incident-nov-2026/coverage-assessment.json) · [Source evidence](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/hex-pm-security-incident-nov-2026/source-evidence.csv) · [Recorded hunt checks](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/hex-pm-security-incident-nov-2026/hunt-validation.json)
