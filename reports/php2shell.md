# PHP runtime (PHP2Shell) — CVE-2026-109618 / CVE-2026-109619

The PHP2Shell report covers two PHP runtime vulnerabilities in web-serving deployments. Different virtual hosts and worker pools may use different PHP builds.

## Investigate

Inventory the running PHP binary for each serving pool. Compare anomalous worker exits, new executable files and web-service child processes with deployment records.

## Respond

The fixed branch releases were PHP 8.5.12, 8.4.27, 8.3.36 and 8.2.35. Deploy a supported update or verified distribution backport, restart workers and check the running version on every web node.

## Disclosure timeline and confidence

Advisory dates: Oct 21 and Nov 19, 2026. Evidence E1:  E2: https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/?facet=app&mode=light. Source chronology is not an observed attack timeline. Independent source reconciliation pending.

Actor, geography and campaign attribution unresolved. Do not infer local targeting from public advisory or exploitation reports.

## Affected versions and exposure

October fixed releases: 8.5.12, 8.4.27, 8.3.36 and 8.2.35 or vendor backports. Use current supported updates and review NCSC session-upload guidance. CVSS, EPSS and KEV not independently verified unless specifically attributed above; no inferred ransomware classification.

Inventory owner, actual running build, historical reachability and applicable controls for PHP runtime (PHP2Shell). Document affected, unaffected with evidence, and unknown separately.

**Defender XDR exposure lookup (php2shell-Q101).** Where Defender Vulnerability Management runs, this query lists onboarded devices it assesses as affected by CVE-2026-109618, CVE-2026-109619. Rows are exposure leads to confirm against the running build. An empty result does not prove absence: unonboarded hosts, containers and bundled copies are not inventoried. Microsoft Sentinel does not receive this table, so Sentinel coverage relies on the native inventory investigation. Schema: [DeviceTvmSoftwareVulnerabilities](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwarevulnerabilities-table).

## Business impact and telemetry

Application availability and downstream data. Document affected services, dependencies, identities, data classes and business-owner recovery objectives.

For Web tier, PHP workers, application database, workload identity, assess available logs, retention, UTC normalization and native audit coverage. Preserve originals and chain of custody. No environment access.

## Incident response and recovery

SOC confirms asset/build, preserves logs, reviews authorized changes, corroborates suspicious observations with owner, and escalates independently supported compromise.

Apply vendor updates and restart all affected workers; use vendor WAF guidance as temporary mitigation; assess application credential exposure. Apply only through authorized change control; no live actions were recorded.

Verify running build and control state after approved remediation, repeat native hunt daily for at least seven days adjusted for retention and risk, and review service health and old identity activity.

Close with per-asset exposure disposition, reviewed suspicious activity, approved recovery and service test, residual risk acceptance and documented monitoring period. No local closure asserted.

## Publication evidence, 29 November 2026

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2026-109618 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109618.json) | 2026-10-26 | 2026-10-29 |
| CVE-2026-109619 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/109xxx/CVE-2026-109619.json) | 2026-10-26 | 2026-10-29 |

[CISA catalog 2026.11.27](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json). Dates apply to the catalog entry. EPSS values use the observation dates in the published report.

The KQL block passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

## Investigation diagrams

<details>
<summary>Architecture and trust boundaries</summary>

```mermaid
flowchart LR
  node_client["Client or administrator"] --> node_boundary["Access boundary"]
  node_boundary --> node_app["PHP runtime (PHP2Shell)"]
  node_app --> node_dependencies["Dependent systems and identities"]
  node_app --> node_logs["Audit records"]
```

</details>

## Scenario coverage

**S1** · Unauthorized product or downstream activity may be visible in local records; not an observed IOC

- **Sentinel** · Native investigation or visibility gap. Sentinel has no native installed-software vulnerability table: DeviceTvmSoftwareVulnerabilities is Defender XDR only and is not streamed by the Defender XDR connector. Exposure of PHP runtime (PHP2Shell) is established from owner inventory. Evidence: Web tier, PHP workers, application database, workload identity. Hunts: H1.
- **Defender XDR** · Query available. Exact-CVE vulnerability inventory for host-installed PHP runtime (PHP2Shell). Evidence: DeviceTvmSoftwareVulnerabilities. Hunts: Q101.

**S2** · Unauthorized product or downstream activity may be visible in local records; not an observed IOC

- **Sentinel** · Native investigation or visibility gap. The cited sources describe no process, file, network or log artifact specific to exploitation of PHP runtime (PHP2Shell) for this scenario. A generic Sentinel behaviour query on the host would not separate exploitation from normal use, so the native investigation is primary and Sentinel data is a pivot on the hosts it identifies. Evidence: Web tier, PHP workers, application database, workload identity. Hunts: H1.
- **Defender XDR** · Native investigation or visibility gap. The cited sources describe no process, file, network or log artifact specific to exploitation of PHP runtime (PHP2Shell) for this scenario. A generic Defender XDR behaviour query on the host would not separate exploitation from normal use, so the native investigation is primary and Defender XDR data is a pivot on the hosts it identifies. Evidence: Web tier, PHP workers, application database, workload identity. Hunts: H1.

## Hunting queries and procedures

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

</details>

## Sources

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
