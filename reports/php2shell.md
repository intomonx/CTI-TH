# PHP runtime (PHP2Shell) — CVE-2026-109618 / CVE-2026-109619

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

The PHP2Shell report covers two PHP runtime vulnerabilities in web-serving deployments. Different virtual hosts and worker pools may use different PHP builds.

**First decision.** Inventory the running PHP binary for each serving pool. Compare anomalous worker exits, new executable files and web-service child processes with deployment records.

<a name="sec-02"></a>

## 2. Incident Intelligence

Advisory dates: Oct 21 and Nov 19, 2026. Evidence E1:  E2: https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/?facet=app&mode=light. Source chronology is not an observed attack timeline. Independent source reconciliation pending.

Actor, geography and campaign attribution unresolved. Do not infer local targeting from public advisory or exploitation reports.

### Primary record check · 30 November 2026

| Identifier | Source | Published (UTC date) | Record updated | CNA CVSS |
|---|---|---|---|---|
| [CVE-2026-109618](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109618.json) | php | 2026-10-21 | 2026-11-24 | v4.0 9.2 |
| [CVE-2026-109619](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109619.json) | php | 2026-10-21 | 2026-11-24 | v4.0 9.2 |

> [!NOTE]
> The cited product record establishes the vulnerability. The incident scenarios below describe potential effects on an exposed deployment. Confirm build, reachability and observed activity separately.

<a name="sec-03"></a>

## 3. Technical Architecture

The CNA’s assessment for CVE-2026-109618 describes the conditions below. Check them against the deployed service and its trust boundaries. [CVE record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109618.json)

| Condition | CNA assessment |
|---|---|
| Access vector | Network |
| Privileges required | None |
| User interaction | None |
| Attack complexity | High |

```mermaid
flowchart TD
  node_client["Client or administrator"] --> node_boundary["Access boundary"]
  node_boundary --> node_app["PHP runtime (PHP2Shell)"]
  node_app --> node_dependencies["Dependent systems and identities"]
  node_app --> node_logs["Audit records"]
```

*Figure 1. Architecture and trust boundaries for PHP runtime (PHP2Shell).*

<a name="sec-04"></a>

## 4. Exposure Assessment

<details>
<summary>Product and version entries from the assigning authority</summary>

| Product and platform | Recorded status | Version or range |
|---|---|---|
| CVE-2026-109618 · PHP | affected | `8.2.*` before `8.2.35`, `8.3.*` before `8.3.36`, `8.4.*` before `8.4.27`, `8.5.*` before `8.5.12` |
| CVE-2026-109619 · PHP | affected | `8.2.*` before `8.2.35`, `8.3.*` before `8.3.36`, `8.4.*` before `8.4.27`, `8.5.*` before `8.5.12` |

Apply each row to its product and release branch. Version labels, including vendor-defined ranges, retain the authority's meaning. For backported fixes, match the distributor's build or package release. [CVE-2026-109618](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109618.json) · [CVE-2026-109619](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109619.json)

</details>

October fixed releases: 8.5.12, 8.4.27, 8.3.36 and 8.2.35 or vendor backports. Use current supported updates and review NCSC session-upload guidance. CVSS, EPSS and KEV not independently verified unless specifically attributed above; no inferred ransomware classification.

Inventory owner, actual running build, historical reachability and applicable controls for PHP runtime (PHP2Shell). Document affected, unaffected with evidence, and unknown separately.

**Defender XDR exposure lookup (php2shell-Q101).** Where Defender Vulnerability Management runs, this query lists onboarded devices it assesses as affected by CVE-2026-109618, CVE-2026-109619. Rows are exposure leads to confirm against the running build. An empty result does not prove absence: unonboarded hosts, containers and bundled copies are not inventoried. Microsoft Sentinel does not receive this table, so Sentinel coverage relies on the native inventory investigation. Schema: [DeviceTvmSoftwareVulnerabilities](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwarevulnerabilities-table).

### Exploitation evidence reviewed on 1 December 2026

| Identifier | Assigning authority and record update | SSVC exploitation field and assessment date | CISA KEV 2026.11.27 |
|---|---|---|---|
| [CVE-2026-109618](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109618.json) | php · 2026-11-24 | active (2026-10-21) | Listed · 2026-10-26 · due 2026-10-29 · ransomware use: Unknown |
| [CVE-2026-109619](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109619.json) | php · 2026-11-24 | active (2026-10-21) | Listed · 2026-10-26 · due 2026-10-29 · ransomware use: Unknown |

The SSVC column reports a dated assessment in the CVE record. A catalog listing establishes exploitation in the wild. An absent listing or an older assessment leaves exploitation unresolved unless a separate source establishes it. Local impact requires the asset and activity evidence below. [CISA catalog snapshot](https://github.com/cisagov/kev-data/blob/2e72167134c741e68926dacbbb632ab543b28f13/known_exploited_vulnerabilities.json)

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

Application availability and downstream data. Document affected services, dependencies, identities, data classes and business-owner recovery objectives.

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] The fixed branch releases were PHP 8.5.12, 8.4.27, 8.3.36 and 8.2.35. Deploy a supported update or verified distribution backport, restart workers and check the running version on every web node.

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

For Web tier, PHP workers, application database, workload identity, assess available logs, retention, UTC normalization and native audit coverage. Preserve originals and chain of custody. No environment access.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

### Scenario-to-platform coverage

**S1** · Unauthorized product or downstream activity may be visible in local records; not an observed IOC

- **Sentinel** · Native investigation or visibility gap. Sentinel has no native installed-software vulnerability table: DeviceTvmSoftwareVulnerabilities is Defender XDR only and is not streamed by the Defender XDR connector. Exposure of PHP runtime (PHP2Shell) is established from owner inventory. Evidence: Web tier, PHP workers, application database, workload identity. Hunts: H1.
- **Defender XDR** · Query available. Exact-CVE vulnerability inventory for host-installed PHP runtime (PHP2Shell). Evidence: DeviceTvmSoftwareVulnerabilities. Hunts: Q101.

**S2** · Unauthorized product or downstream activity may be visible in local records; not an observed IOC

- **Sentinel** · Native investigation or visibility gap. The cited sources describe no process, file, network or log artifact specific to exploitation of PHP runtime (PHP2Shell) for this scenario. A generic Sentinel behaviour query on the host would not separate exploitation from normal use, so the native investigation is primary and Sentinel data is a pivot on the hosts it identifies. Evidence: Web tier, PHP workers, application database, workload identity. Hunts: H1.
- **Defender XDR** · Native investigation or visibility gap. The cited sources describe no process, file, network or log artifact specific to exploitation of PHP runtime (PHP2Shell) for this scenario. A generic Defender XDR behaviour query on the host would not separate exploitation from normal use, so the native investigation is primary and Defender XDR data is a pivot on the hosts it identifies. Evidence: Web tier, PHP workers, application database, workload identity. Hunts: H1.

<a name="sec-09"></a>

## 9. Detection Engineering

> [!IMPORTANT]
> The KQL was checked offline. Run it first on a known asset and verify table coverage, time range and permissions before interpreting empty results. Queries with empty scope parameters require local values.

**Hunting queries**  [Vulnerable device inventory](../detections/Microsoft-Defender-XDR/php2shell/Q101.kql) (Defender XDR)

<details>
<summary>H1 · Product-native evidence correlation</summary>

- **Objective** · Determine exposure and investigate suspicious activity
- **Data** · Web tier, PHP workers, application database, workload identity
- **Lookback** · Current 7 days vs prior 30 days non-overlapping, extend to plausible exposure window subject to retention
- **Procedure** · Inventory running workers and image digests; correlate PHP errors or crashes with unusual worker child processes, changed application files and abnormal egress. Inspect secret-manager audit for affected workload identity.
- **Decision** · Compare to approved changes and correlate independent observations
- **False positives** · Approved maintenance and legitimate service operations
- **Blind spots** · Missing audit, short retention, unobserved actions
- **Follow-up** · Change ticket, source, account, related service and network records
- **Hypothesis** · Unauthorized product or downstream activity may be visible in local records; not an observed IOC
- **Intelligence and evidence** · E1; E2
- **Scenario** · S1; S2
- **IOC or IOA** · None recorded in the source record
- **ATT&CK mapping** · Pending; no observed mapping asserted
- **Platform** · Native
- **Native evidence fields** · Local audit field names pending; collect time, asset, actor, action and outcome where present
- **Asset scope and parameters** · Authorized PHP runtime (PHP2Shell) inventory only
- **Expected output** · Asset-specific leads with timestamp and actor where available; absence is not proof of safety
- **Tuning and exclusions** · Exclude only documented expected changes
- **Positive example** · Benign synthetic unapproved change with corroborating event, not executed
- **Negative example** · Benign synthetic approved maintenance, not executed
- **Edge case** · Missing audit field, not executed
- **Validation at time of drafting** · V0 conceptual; tests NOT EXECUTED
- **Prerequisites** · Read-only access, scoped assets, local field verification, UTC normalization
- **Frequency** · Analyst-run daily during triage
- **Severity and entities** · High only if corroborated; asset and actor where known
- **Response and escalation** · Preserve evidence and escalate to service owner and incident response upon corroboration

</details>

<details>
<summary>Q101 · Defender XDR exact-CVE exposure lookup</summary>

- **Objective** · List onboarded devices where Defender Vulnerability Management maps CVE-2026-109618, CVE-2026-109619 to installed PHP runtime (PHP2Shell) software.
- **Data** · Defender for Endpoint with Defender Vulnerability Management. This table is not streamed to Microsoft Sentinel by the Defender XDR connector.
- **Lookback** · Current assessment snapshot. Historical exposure needs retained build and deployment records (native investigation).
- **Decision** · Any row is an exposure lead; group by device and version.
- **False positives** · Stale assessment after patching, or a package present but not in use.
- **Blind spots** · Unonboarded hosts, unsupported distributions, containers, bundled or vendored copies, and software Defender Vulnerability Management does not inventory. An empty result is not evidence of absence.
- **Follow-up** · Confirm the running build on the host, the vendor fixed boundary and the serving interval; hand confirmed hosts to the impact investigation.
- **Hypothesis** · Hosts running an affected PHP runtime (PHP2Shell) build appear in DeviceTvmSoftwareVulnerabilities with the exact CVE ID.
- **Intelligence and evidence** · E1; schema https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwarevulnerabilities-table
- **Scenario** · S1
- **IOC or IOA** · Exposure artifact (CVE ID); no malicious indicator
- **ATT&CK mapping** · Exposure inventory; no ATT&CK technique asserted.
- **Platform** · Microsoft Defender XDR Advanced Hunting
- **Native evidence fields** · DeviceTvmSoftwareVulnerabilities: DeviceId, DeviceName, OSPlatform, SoftwareVendor, SoftwareName, SoftwareVersion, CveId, VulnerabilitySeverityLevel, RecommendedSecurityUpdate (all string).
- **Asset scope and parameters** · All onboarded devices; restrict to device groups that host PHP runtime (PHP2Shell) before triage. CVE list parameter: CVE-2026-109618, CVE-2026-109619.
- **Expected output** · One row per device, software and version with the recommended update; leads only, not compromise.
- **Tuning and exclusions** · No suppression. Exclude a device only with dated evidence that it no longer runs the product.
- **Positive example** · A device with CVE-2026-109618 in its assessment returns one row.
- **Negative example** · A device assessed only for other CVEs returns no row.
- **Edge case** · A device whose assessment has not run yet returns no row; its status stays unknown.
- **Validation at time of drafting** · V0 design; parser and schema binding are recorded in hunt validation; no fixture or tenant execution.
- **Prerequisites** · Read-only Advanced Hunting access and a Defender Vulnerability Management licence.
- **Frequency** · On demand during the incident, then after each remediation wave.
- **Severity and entities** · Exposure priority per device; entities: device, software, version.
- **Response and escalation** · Hand affected devices to the PHP runtime (PHP2Shell) owner for patching and to the impact investigation; escalate any corroborated compromise to incident response.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/php2shell/Q101.kql) · [DeviceTvmSoftwareVulnerabilities](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwarevulnerabilities-table)

```kusto
DeviceTvmSoftwareVulnerabilities
| where CveId in~ ("CVE-2026-109618", "CVE-2026-109619")
| summarize Devices = dcount(DeviceId), DeviceNames = make_set(DeviceName, 100),
    Versions = make_set(SoftwareVersion, 20)
    by CveId, SoftwareVendor, SoftwareName, VulnerabilitySeverityLevel, RecommendedSecurityUpdate
| order by Devices desc
```

</details>

<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

<details>
<summary>Q301 · New child images beneath a PHP worker · Defender XDR</summary>

**Objective and scope.** Investigate the PHP worker image for the affected site and execution mode. Enter the endpoint ID and the parent image name from service inventory. Use the process tree to check which instance spawned the child on a shared host.

**Data and logic.** Find child image and execution-account pairs under that parent in the last day which did not appear in the previous fourteen days. [DeviceProcessEvents schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

```kusto
let Device = "replace-with-device-id";
let Parent = "replace-with-service-image";
let WindowEnd = now();
let WindowStart = WindowEnd - 1d;
let Observations = DeviceProcessEvents
| where Timestamp >= WindowStart - 14d and Timestamp < WindowEnd
| where DeviceId == Device and InitiatingProcessFileName =~ Parent and isnotempty(FileName)
| project Timestamp, DeviceName, TimestampParent = InitiatingProcessCreationTime, InitiatingProcessId, ProcessId, FileName, AccountName, FolderPath;
let Prior = Observations | where Timestamp < WindowStart | distinct FileName, AccountName;
Observations
| where Timestamp >= WindowStart
| join kind=leftanti Prior on FileName, AccountName
| order by Timestamp desc
```

**Threshold and baseline.** Review each new pair or combination. First confirm that the baseline contains normal events for this asset. Extend it through a representative service cycle when retention allows.

**Triage.** Resolve the pool's runtime version and service user. Tie the process to the request and compare changes with the deployed application manifest.

**False positives and coverage.** Patching, maintenance helpers and a newly enabled integration can introduce a legitimate process. Requires a monitored OS and retained process telemetry. In-process execution and an attacker reusing a familiar child can evade this comparison.

**ATT&CK.** A match alone does not establish an adversary technique. Apply the evidence conditions in [MITRE ATT&CK Mapping](#sec-13) after corroboration.

</details>

Verify running build and control state after approved remediation, repeat native hunt daily for at least seven days adjusted for retention and risk, and review service health and old identity activity.

<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

**Analyst assessment.** Link a request to the running affected PHP worker pool and verify a consequential change or unexpected process. The mapping is conditional on that observation.

The mappings below describe investigation hypotheses or coverage. A matching event needs corroboration before attributing an adversary technique.

| Technique | Name | Tactic | Related hunt |
|---|---|---|---|
| [T1190](https://attack.mitre.org/techniques/T1190/) | Exploit Public-Facing Application | Initial Access | Native investigation; see evidence condition above |

<a name="sec-14"></a>

## 14. SOC Investigation and Response

SOC confirms asset/build, preserves logs, reviews authorized changes, corroborates suspicious observations with owner, and escalates independently supported compromise.

Apply vendor updates and restart all affected workers; use vendor WAF guidance as temporary mitigation; assess application credential exposure. Apply only through authorized change control; no live actions were recorded.

```mermaid
flowchart TD
    node_history["PHP runtime (PHP2Shell): historical inventory"] --> node_exposed{"Affected during the review window?"}
    node_exposed -->|Confirmed| node_logs["Correlate service and downstream audit records"]
    node_exposed -->|Uncertain| node_gap["Recover build, routing and retention evidence"]
    node_logs --> node_change{"Unexplained activity corroborated?"}
    node_change -->|Yes| node_ir["Preserve evidence and scope incident response"]
    node_change -->|No| node_verify["Record coverage and verify remediation"]
```

*Figure 2. Evidence and escalation decisions for PHP runtime (PHP2Shell).*

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Close with per-asset exposure disposition, reviewed suspicious activity, approved recovery and service test, residual risk acceptance and documented monitoring period. No local closure asserted.

<details>
<summary>Previous publication checks · 29 November 2026</summary>

The KQL block passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

</details>

### References and evidence registers

[Project security advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w) · [CVE-2026-109618](https://www.cve.org/CVERecord?id=CVE-2026-109618) · [CVE-2026-109619](https://www.cve.org/CVERecord?id=CVE-2026-109619)

<details>
<summary>Source register</summary>

E2: https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/?facet=app&mode=light

</details>

<details>
<summary>Evidence register</summary>

| ID | Finding and limitations | Source date | Reference |
|---|---|---|---|
| E2 | Related advisory; reconciliation pending | Unspecified | [Source](https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/?facet=app&mode=light) |

</details>

[Publication record and source revision](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/publications/2026-11-29/reports/php2shell.md) · [Detailed platform assessment](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/php2shell/coverage-assessment.json) · [Source evidence](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/php2shell/source-evidence.csv) · [Recorded hunt checks](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/php2shell/hunt-validation.json)

### Validation and remaining gaps · 1 December 2026

The report's Mermaid flowcharts passed offline syntax checks. Q301 uses documented Defender XDR fields and received an offline logic and schema review. Live query execution, tenant-specific parser output, event retention and case outcomes remain unverified. The CVE and CISA records above were checked for this edition. Older publication checks below apply to their dated editions.

### Earlier publication checks · 30 November 2026

All 1 KQL blocks passed offline syntax parsing. All 2 Mermaid figures rendered in the offline browser check. The reference check retrieved 7 of 9 distinct external URLs. Retrieval confirms access only. Attribution, affected local assets and the outcome of any activity depend on the evidence stated above. No query was run in a live tenant. Offline schema analysis used documented table columns.

<details>
<summary>References without a confirmed fresh retrieval</summary>

- https://www.cve.org/CVERecord?id=CVE-2026-109618
- https://www.cve.org/CVERecord?id=CVE-2026-109619

</details>
