# GeoServer — CVE-2026-129243 / CVE-2026-120705 / CVE-2026-129244 / CVE-2026-129245 / CVE-2026-129242

**Published working report · 29 November 2026**

[Collection](../README.md) · [Scenario assessments](../../../validation/geoserver-nov-2026/coverage-assessment.json) · [Source revision](https://github.com/intomonx/CTI-TH/blob/6076059bcdb2ebaa1fa37e9a4e495e1dbe453bae/reports/GeoServer_CVE-2026-129243_28%20NOV%202026.md)

### Verification for this edition

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-129243 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | 2026-11-27 | 2026-11-30 |
| CVE-2026-120705 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | 2026-11-27 | 2026-11-30 |
| CVE-2026-129244 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | Absent from snapshot | — |
| CVE-2026-129245 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | Absent from snapshot | — |
| CVE-2026-129242 | [GeoServer advisory](https://geoserver.org/vulnerability/2026/11/23/cve-update.html) | Absent from snapshot | — |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. Historical EPSS values in the report retain their original observation date.

All 24 report sections and the source revision were checked. All 1 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

Independent approval of this issue and live validation remain open. Treat the scenarios and queries as investigation hypotheses. Confirm asset scope, telemetry coverage and event retention before drawing conclusions.

### Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| S1 · Unauthorized product or downstream activity may be visible in local records; not an observed IOC | Visibility gap; native geoserver-nov-2026-H1 | Query geoserver-nov-2026-Q101 |
| S2 · Unauthorized product or downstream activity may be visible in local records; not an observed IOC | Visibility gap; native geoserver-nov-2026-H1 | Visibility gap; native geoserver-nov-2026-H1 |

The linked assessment gives the required evidence and owner procedure for each platform. Research dates, test results and tier labels in the original analysis below refer to its source revision. The verification above applies to this published working edition.

---

> [!IMPORTANT]
> PROVISIONAL — EXTERNAL VERIFICATION PENDING. Not deployment-ready.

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
- [22. Incident closure criteria](#section-22)
- [23. References and unresolved intelligence gaps](#section-23)

<a name="section-00"></a>

## 00. Report metadata

ID geoserver-nov-2026; GeoServer; CVE-2026-129243, CVE-2026-120705, CVE-2026-129244, CVE-2026-129245, CVE-2026-129242. Publication/revision: 2026-11-28 IST, rev 1. Research date: 2026-11-28 UTC. Provisional; external verification pending.

<a name="section-01"></a>

## 01. Executive briefing

Upstream describes a group of service authorization and input-handling flaws. Canadian Cyber Centre reports KEV additions for the first two on November 27. Prioritize inventory and remediation. Potential impact: Mapping service availability and restricted geospatial data. Vulnerability or exposure is not proof of compromise.

<a name="section-02"></a>

## 02. Incident chronology and intelligence confidence

Advisory dates: Nov 23–27, 2026. Evidence E1: https://geoserver.org/vulnerability/2026/11/23/cve-update.html; E2: https://www.cyber.gc.ca/en/alerts-advisories/geoserver-security-advisory-av26-1207. Source chronology is not an observed attack timeline. Independent source reconciliation pending.

<a name="section-03"></a>

## 03. Vulnerability intelligence

Use supported security releases 3.0.2, 2.28.6 or 2.27.7 as applicable; confirm modules and branch-specific fixes. CVSS, EPSS and KEV not independently verified unless specifically attributed above; no inferred ransomware classification.

<a name="section-04"></a>

## 04. Threat actor and campaign intelligence

Actor, geography and campaign attribution unresolved. Do not infer local targeting from public advisory or exploitation reports.

<a name="section-05"></a>

## 05. Technical vulnerability analysis

Trust boundaries and potential impact: GIS gateway, GeoServer JVM, spatial data stores; Mapping service availability and restricted geospatial data. Validate architecture and privileges locally. No exploit testing or instructions.

<a name="section-06"></a>

## 06. Technical architecture and trust boundaries

Conceptual architecture (not validated):

```mermaid
flowchart LR
  node_client["Client or administrator"] --> node_boundary["Access boundary"]
  node_boundary --> node_app["GeoServer"]
  node_app --> node_dependencies["Dependent systems and identities"]
  node_app --> node_logs["Audit records"]
```

<a name="section-07"></a>

## 07. Exposure assessment and asset inventory

Inventory owner, actual running build, historical reachability and applicable controls for GeoServer. Document affected, unaffected with evidence, and unknown separately.

**Defender XDR exposure lookup (geoserver-nov-2026-Q101).** Where Defender Vulnerability Management runs, this query lists onboarded devices it assesses as affected by CVE-2026-129243, CVE-2026-120705, CVE-2026-129244, CVE-2026-129245, CVE-2026-129242. Rows are exposure leads to confirm against the running build. An empty result does not prove absence: unonboarded hosts, containers and bundled copies are not inventoried. Microsoft Sentinel does not receive this table, so Sentinel coverage relies on the native inventory investigation. Schema: [DeviceTvmSoftwareVulnerabilities](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwarevulnerabilities-table).

```kql
DeviceTvmSoftwareVulnerabilities
| where CveId in~ ("CVE-2026-129243", "CVE-2026-120705", "CVE-2026-129244", "CVE-2026-129245", "CVE-2026-129242")
| summarize Devices = dcount(DeviceId), DeviceNames = make_set(DeviceName, 100),
    Versions = make_set(SoftwareVersion, 20)
    by CveId, SoftwareVendor, SoftwareName, VulnerabilitySeverityLevel, RecommendedSecurityUpdate
| order by Devices desc
```

<a name="section-08"></a>

## 08. Attack scenarios and attack lifecycle

| Scenario | Evidence | Behavior | ATT&CK | Telemetry | Hunt | Coverage | Validation |
|---|---|---|---|---|---|---|---|
| S1 | E1 | Vulnerable configuration or access boundary | Pending | Inventory and audit | geoserver-nov-2026-H1 | Partial | V0 |
| S2 | E1/E2 | Potential unauthorized activity | Pending | Native correlated evidence | geoserver-nov-2026-H1 | Partial | V0 |

2 scoped scenarios, zero fully covered, 2 partial. Not exhaustive.

<a name="section-09"></a>

## 09. Business impact and blast radius

Mapping service availability and restricted geospatial data. Document affected services, dependencies, identities, data classes and business-owner recovery objectives.

<a name="section-10"></a>

## 10. Dedicated IOC and IOA intelligence register

No verified exact malicious indicators included; this is not a claim none exist. Full IP/domain/URL/hash/file/process/registry/service/DNS/TLS/email/certificate/package/cloud/persistence reconciliation pending. Analyst hypotheses are not source-observed IOCs. Never block on these alone.

<a name="section-11"></a>

## 11. Telemetry and forensic visibility

For GIS gateway, GeoServer JVM, spatial data stores, assess available logs, retention, UTC normalization and native audit coverage. Preserve originals and chain of custody. No environment access.

<a name="section-12"></a>

## 12. Indicator-based threat hunting

Use exact build/CVE inventory for exposure only; no empty malicious IOC queries or unverified indicators presented as detections.

<a name="section-13"></a>

## 13. Behavior-based threat hunting

Compare workspace/layer access rules and administrative changes to approved snapshots; correlate service access logs with abnormal restricted-dataset reads and database audit. Review JVM restarts and datastore account permissions. Treat findings as leads requiring corroboration.

<a name="section-14"></a>

## 14. Anomaly-based threat hunting

Compare current seven days against prior 30-day non-overlapping baseline where available; separate approved maintenance, service accounts and normal workload. Missing logs are a visibility gap.

<a name="section-15"></a>

## 15. Identity and downstream resource hunting

Review identities and dependent resources associated with GIS gateway, GeoServer JVM, spatial data stores; correlate privilege changes and access to sensitive resources with authorized tickets. Do not infer credential compromise without evidence.

<a name="section-16"></a>

## 16. Product-native forensic investigation

Native procedure geoserver-nov-2026-H1: Compare workspace/layer access rules and administrative changes to approved snapshots; correlate service access logs with abnormal restricted-dataset reads and database audit. Review JVM restarts and datastore account permissions. Use supported read-only exports. Collect timestamps, source, asset and actor where available.

<a name="section-17"></a>

## 17. Detection engineering

One V0 native hunt with 27-field structured specification in [canonical record](../../../intelligence/geoserver-nov-2026.json); no KQL exports or deployment readiness. Local field verification and tests outstanding.

<a name="section-18"></a>

## 18. SOC triage and investigation playbook

SOC confirms asset/build, preserves logs, reviews authorized changes, corroborates suspicious observations with owner, and escalates independently supported compromise.

<a name="section-19"></a>

## 19. Containment, remediation and recovery

Restrict unnecessary public services; preserve configuration and access logs; verify spatial datastore integrity and credentials. Apply only through authorized change control; no live actions performed by this task.

<a name="section-20"></a>

## 20. Post-remediation threat hunting

Verify running build and control state after approved remediation, repeat native hunt daily for at least seven days adjusted for retention and risk, and review service health and old identity activity.

<a name="section-21"></a>

## 21. Detection testing and validation

V0; parser/schema/synthetic/backtest/Mermaid rendering NOT EXECUTED. Gate results: intelligence PARTIAL; detection PARTIAL; validation NOT EXECUTED; documentation PARTIAL; operational PARTIAL. Fixture ideas are not executed tests.

<a name="section-22"></a>

## 22. Incident closure criteria

Close with per-asset exposure disposition, reviewed suspicious activity, approved recovery and service test, residual risk acceptance and documented monitoring period. No local closure asserted.

<a name="section-23"></a>

## 23. References and unresolved intelligence gaps

E1: https://geoserver.org/vulnerability/2026/11/23/cve-update.html

E2: https://www.cyber.gc.ca/en/alerts-advisories/geoserver-security-advisory-av26-1207

Accessed 2026-11-28. Remaining: full source/IOC reconciliation, semantic/body dedup beyond saved checkpoint, further scenarios, ATT&CK mapping, schema and Microsoft hunting, companion exports and independent gate review. [Review manifest](../../../validation/geoserver-nov-2026/provisional-review.json).
