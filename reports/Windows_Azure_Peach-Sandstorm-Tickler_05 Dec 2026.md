# Peach Sandstorm · Tickler backdoor and Azure-hosted infrastructure

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Investigate the intersection of endpoint execution, password spraying and cloud-hosted traffic. Microsoft documented Tickler and adversary-controlled Azure infrastructure. A connection to Azure alone cannot identify the campaign. [S01](#s01)

**Priority.** Escalate a confirmed sample execution or a published exact-host match corroborated by process lineage and the incident interval.


> [!IMPORTANT]
> Distinguish an adversary-owned Azure subscription from a victim subscription. An affected customer usually cannot query the former’s control plane.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| April–May 2024 | Microsoft described password spraying against multiple sectors during this interval. [S01](#s01) |
| April–July 2024 | Microsoft observed Tickler deployment in a campaign against targets including satellite, government and oil and gas interests. [S01](#s01) |
| 28 August 2024 | Microsoft disclosed the samples and described disruption of associated infrastructure. [S01](#s01) [S02](#s02) |

**Attribution.** Microsoft tracks the Iran-based actor as Peach Sandstorm. Related reporting repeats that attribution; it is not an independent forensic observation of a customer incident. [S01](#s01) [S02](#s02)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["April–May 2024 · Identity activity"]
    node_2["April–July 2024 · Backdoor activity"]
    node_3["28 August 2024 · Disclosure"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

The case spans three evidence owners: tenant identity, a Windows execution host and external Azure resources used for communications. Microsoft documented multiple samples. File, process and network records are needed to distinguish delivery from installation and subsequent use. [S01](#s01)

| Component or authority | Trust decision and evidence |
|---|---|
| Windows endpoints | Resolve executable and DLL digests to original files and affected users. |
| Tenant authentication | Inspect spray-like failures, subsequent success and targeted roles. |
| External Azure endpoints | Preserve exact FQDN, connection time, process ID and proxy records. |

```mermaid
flowchart TD
    node_1["Identity or delivery activity"]
    node_2["Endpoint trust boundary"]
    node_3["Windows execution context"]
    node_4["External cloud endpoint"]
    node_5["Victim-side resources"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** Tickler is a malware campaign, with no vendor-defined Windows or Azure vulnerable build range. Threat exposure depends on delivery, execution and credentials. [S01](#s01)

**Exposure decision.** Use identity targeting and endpoint receipt as separate sets. Their overlap is valuable, but either can occur without the other.

```mermaid
flowchart TD
    node_1["Windows endpoints"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Tickler artifact or exact host"]
    node_1 --> node_2
    node_2 -->|No| node_3
    node_2 -->|Yes or unknown| node_4
    node_4 --> node_5
```

*Figure 3. Exposure assessment using local evidence.*

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

| Path or indicator | Evidence class | Investigation boundary |
|---|---|---|
| User-facing executable → endpoint execution | Observed sample | Check hash and user context. [S01](#s01) |
| Backdoor → external cloud service | Observed | Confirm destination ownership at the relevant time. [S01](#s01) |
| Endpoint identity → victim Azure resources | Conditional | Require a mapped identity, active role and local subscription audit. |

**Indicators of compromise.** Microsoft lists the executable SHA-256 `7eb2e9e8cd450fc353323fd2e8b84fbbdfe061a8441fd71750250752c577d198`, `sold.dll` SHA-256 `ccb617cc7418a3b22179e00d21db26754666979b4c4f34c7fda8c0082d08cec4` and historical host `supportsoftwarecenter.azurewebsites[.]net`. Do not treat legitimate companion files or an entire cloud domain as malicious. [S01](#s01)

**Indicators of attack.** A misleading document-like executable, an unrecognized DLL and per-process cloud traffic close in time. A spray against an account is a separate lead until it can be connected to a host.

**Credential dependency.** Map targeted passwords, successful sessions, compromised host users and workload account permissions separately. Any stolen token or downstream credential needs independent confirmation.

```mermaid
flowchart TD
    node_1["Tickler artifact or exact host"]
    node_2["External cloud endpoint"]
    node_3["Victim-side resources"]
    node_4["Verify resource access"]
    node_5["Identify exposed dependants"]
    node_1 --> node_2
    node_1 --> node_3
    node_2 --> node_4
    node_3 --> node_4
    node_4 --> node_5
```

*Figure 4. Downstream impact to verify before assigning scope.*

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] Preserve original suspicious files, process evidence, exact hostnames, proxy logs and sign-in records.
- [ ] Contain confirmed endpoints. Revoke verified compromised sessions and reset affected credentials through trusted administration.
- [ ] Remove persistence and inspect adjacent identities and hosts. Submit exact external resource indicators to the cloud provider.
- [ ] Verify clean restoration, endpoint health, legitimate cloud access and absence of recurring connections.

> [!CAUTION]
> Blocking all Azure App Service or Azure Storage endpoints can interrupt unrelated services. Use exact historical indicators with time and process context.

```mermaid
flowchart TD
    node_1["Contain affected identities and hosts"]
    node_2["Rotate exposed dependencies"]
    node_3["Validate replacement access"]
    node_4["Verify original access is contained"]
    node_5["Restore approved service"]
    node_1 --> node_2
    node_2 --> node_3
    node_2 --> node_4
    node_3 --> node_5
    node_4 --> node_5
```

*Figure 5. Containment and recovery sequence.*

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

| Investigation question | Data to preserve | Visibility limit |
|---|---|---|
| Which users were targeted? | Entra interactive sign-ins and source network | Low-rate distributed spray can evade thresholds. |
| Which payload ran? | File/process events and original sample | A DLL can run inside another process. |
| Was data transferred? | Endpoint egress, proxy and resource audit | Connections do not identify content or transfer direction. |

> [!WARNING]
> Shared cloud IPs and tenant boundaries make resolver/IP-only attribution unreliable. Save original hostnames.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** Start with managed Windows systems in exposed business units and compromised identities; include assets absent from EDR through endpoint management. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory Windows hosts

Identify monitored assets eligible for the case-specific exposure review.

**Platform and sources** · Microsoft Defender XDR · `DeviceInfo` [S03](#s03)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceInfo
| where Timestamp >= ago(30d)
| summarize arg_max(Timestamp, *) by DeviceId
| where OSPlatform startswith "Windows"
| project Timestamp, DeviceId, DeviceName, OSPlatform, OSBuild, MachineGroup, OnboardingStatus, SensorHealthState
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Keeps the most recent device record before testing platform or asset class. |
| Triage and pivots | Reconcile result with CMDB, network zones and the relevant application or firmware inventory. |
| False positives and baseline | Review all candidates including stale sensors. Managed devices routinely meet the platform condition. |
| Limitations | Platform alone provides an exposure denominator; it does not establish a vulnerable build or execution. |
| ATT&CK | Coverage measurement; no technique inferred. |


<a name="sec-09"></a>

## 9. Detection Engineering

Use exact digest and hostname hunts first. Evaluate cloud egress behavior against same-role endpoints and application deployment.

### H02 · Find the documented Tickler executable

Distinguish exact Tickler execution from deceptive double-extension candidates.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "7eb2e9e8cd450fc353323fd2e8b84fbbdfe061a8441fd71750250752c577d198" or FileName endswith ".pdf.exe"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | An exact digest is high specificity; the extension pattern is behavioral. |
| Triage and pivots | Recover the binary; compare hash and file origin with user receipt. |
| False positives and baseline | One exact match merits investigation. Training exercises and benign files can match the weaker pattern. |
| Limitations | A DLL or renamed sample may produce neither condition. |
| ATT&CK | T1204.002 · Malicious File |

### H03 · Search for the published artifact digest

Locate retained file evidence for one source-verified campaign artifact.

**Platform and sources** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(30d) and SHA256 =~ "ccb617cc7418a3b22179e00d21db26754666979b4c4f34c7fda8c0082d08cec4"
| project Timestamp, DeviceId, DeviceName, ActionType, FileName, FolderPath, SHA256, InitiatingProcessFileName, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Compares the complete SHA-256 digest with file event metadata. |
| Triage and pivots | Preserve the artifact and event ID. Check execution and downstream activity on each matching device. |
| False positives and baseline | One exact match merits review. Security scanners, quarantine and forensic collections can create benign sightings. |
| Limitations | Hash population and retention vary. A match proves observed file content, not execution; variants can differ. |
| ATT&CK | T1105 · Ingress Tool Transfer |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare against the same identity, asset class or approved client. Retain the previous baseline when provisioning or source coverage changes.

### H04 · Find first-seen destinations for candidate downloader

Identify new per-device destinations associated with candidate downloader.

**Platform and sources** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let events = DeviceNetworkEvents
| where Timestamp >= ago(30d)
| where InitiatingProcessSHA256 =~ "7eb2e9e8cd450fc353323fd2e8b84fbbdfe061a8441fd71750250752c577d198" or InitiatingProcessFileName endswith ".pdf.exe"
| where isnotempty(RemoteIP)
| project Timestamp, DeviceId, DeviceName, RemoteIP, RemoteUrl, RemotePort, InitiatingProcessFileName;
events | where Timestamp >= ago(1d)
| join kind=leftanti (events | where Timestamp < ago(1d) | distinct DeviceId, RemoteIP) on DeviceId, RemoteIP
| summarize FirstSeen=min(Timestamp), LastSeen=max(Timestamp), Ports=make_set(RemotePort, 12), Names=make_set(RemoteUrl, 8) by DeviceId, DeviceName, RemoteIP, InitiatingProcessFileName
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | A device/destination pair appears in the last day and was absent in the preceding 29 days for the selected process class. |
| Triage and pivots | Check actual FQDN and process hash; preserve external cloud resource details. |
| False positives and baseline | One new destination from a verified sample warrants triage; generic double-extension matches need enrichment. |
| Limitations | DLL activity may originate from a differently named host. |
| ATT&CK | T1071.001 · Web Protocols |

### H05 · Review descendants of the document-like executable

Scope any secondary process execution after the initial lead.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where InitiatingProcessSHA256 =~ "7eb2e9e8cd450fc353323fd2e8b84fbbdfe061a8441fd71750250752c577d198" or InitiatingProcessFileName endswith ".pdf.exe"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId, ProcessCommandLine, ProcessIntegrityLevel, AccountSid
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Captures direct children; parent hash distinguishes the published sample from other parents. |
| Triage and pivots | Collect child and parent hashes and trace any persistence changes. |
| False positives and baseline | Review one unexpected child. Benign wrappers may launch installers. |
| Limitations | In-process loading can leave no child. |
| ATT&CK | T1105 · Ingress Tool Transfer |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Determine whether spray-like failures were followed by a permitted sign-in and whether the account was subsequently used on an affected device.

### H06 · Review authentication failures across accounts

Identify spray-like failure clusters and test for successful follow-on sign-ins in Peach Sandstorm’s target population.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
SigninLogs
| where TimeGenerated >= ago(7d) and ResultType == "50126"
| where isnotempty(IPAddress) and isnotempty(UserPrincipalName)
| summarize Users=dcount(UserPrincipalName), Attempts=count(), Examples=make_set(UserPrincipalName, 5) by IPAddress, bin(TimeGenerated, 6h)
| where Users >= 3
| order by Users desc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Groups invalid-credential results across distinct users sharing a source in a six-hour window. |
| Triage and pivots | Inspect identities individually for subsequent success and corroborate with risk events and known corporate egress. |
| False positives and baseline | Three users is a pilot threshold. Shared NAT and broken clients inflate counts; compare 30 days per egress. |
| Limitations | Distributed, low-volume activity can fall below threshold. This does not identify the password attempted. |
| ATT&CK | T1110.003 · Password Spraying |

### H07 · Trace the exposed identity into Entra

Trace any exposed employee account into the tenant.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let userId = "REPLACE_WITH_ENTRA_OBJECT_ID";
SigninLogs
| where TimeGenerated >= ago(7d) and UserId =~ userId
| project TimeGenerated, UserId, UserPrincipalName, IPAddress, AppDisplayName, ResourceDisplayName, AuthenticationRequirement, ResultType, SessionId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns recorded cloud sign-ins for an identity independently tied to the investigation. |
| Triage and pivots | Verify user intent, logon device and subsequent app access. |
| False positives and baseline | Review each unexpected success after the earliest exposure; compare 30 days of user devices, networks and scheduled work. |
| Limitations | Interactive sign-in data omits many app-only and previously issued token accesses. A local account may have no cloud identity. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Examine client-side connections to identified cloud infrastructure, then review victim Azure changes only for identities with verified permissions.

### H08 · Look for a published cloud hostname

Find endpoint connections referencing two specific historical Azure websites.

**Platform and sources** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceNetworkEvents | where Timestamp >= ago(30d)
| where RemoteUrl in~ ("supportsoftwarecenter.azurewebsites.net", "centersoftwaresupports.azurewebsites.net")
| project Timestamp, DeviceId, DeviceName, RemoteUrl, RemoteIP, RemotePort, InitiatingProcessFileName, InitiatingProcessSHA256, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Exact host equality avoids broad cloud-domain matching. |
| Triage and pivots | Confirm incident timing and process; inspect proxy and endpoint evidence for transfer details. |
| False positives and baseline | Review each exact historical hit. Sandbox lookups and security research can create traffic. |
| Limitations | Requires hostname-only RemoteUrl; full URLs, direct IPs, retired hosts and sensor gaps can cause misses. |
| ATT&CK | T1071.001 · Web Protocols |

### H09 · Review downstream subscription changes

Check for control-plane changes by a verified cloud identity linked to the Tickler incident.

**Platform and sources** · Microsoft Sentinel · `AzureActivity` [S08](#s08)

<details>
<summary>Show hunting query</summary>

```kusto
let caller = "analyst-replace@example.invalid";
AzureActivity | where TimeGenerated >= ago(7d) and Caller =~ caller
| project TimeGenerated, SubscriptionId, OperationNameValue, ActivityStatusValue, ResourceId, CallerIpAddress, CorrelationId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Enumerates retained management operations matching the recorded caller. Start, failure and completion records may share a correlation ID. |
| Triage and pivots | Resolve caller UPN or object ID and check final status, affected resource and any grant against change control. |
| False positives and baseline | Investigate one unexpected successful change; infrastructure deployment can generate many approved records. |
| Limitations | Conditional extension requiring Azure privileges. Service-mediated changes and resource data-plane reads need separate telemetry. |
| ATT&CK | T1078.004 · Cloud Accounts |

### H10 · Check for recurrence after recovery

Look for the original execution lead after the documented control time.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let cutoff = datetime(null); // Replace null with the effective control time in UTC.
DeviceProcessEvents
| where isnotnull(cutoff) and Timestamp between (cutoff .. (cutoff+72h))
| where DeviceId == device and (SHA256 =~ "7eb2e9e8cd450fc353323fd2e8b84fbbdfe061a8441fd71750250752c577d198" or FileName endswith ".pdf.exe")
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns matching post-control processes on the investigated endpoint. An unset cutoff intentionally returns no rows. |
| Triage and pivots | Compare the hash of any recurring process against the original sample. |
| False positives and baseline | Review one recurrence, starting with 72 hours. Document approved validation activity and extend for sensor latency or offline assets. |
| Limitations | A DLL or independently installed persistence can survive without a new initial executable. |
| ATT&CK | T1204.002 · Malicious File |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Execution | T1204.002 · Malicious File [S09](#s09) | Find the documented Tickler executable, Check for recurrence after recovery |
| Command and Control | T1105 · Ingress Tool Transfer [S10](#s10) | Search for the published artifact digest, Review descendants of the document-like executable |
| Command and Control | T1071.001 · Web Protocols [S11](#s11) | Find first-seen destinations for candidate downloader, Look for a published cloud hostname |
| Credential Access | T1110.003 · Password Spraying [S12](#s12) | Review authentication failures across accounts |
| Initial Access / Persistence / Privilege Escalation | T1078.004 · Cloud Accounts [S13](#s13) | Trace the exposed identity into Entra, Review downstream subscription changes |

These mappings describe the behavior each hunt tests. Assign a technique to a local incident only after confirming the behavior in its source records.

<a name="sec-14"></a>

## 14. SOC Investigation and Response

| Disposition | Decision and handoff |
|---|---|
| Exposure only | The asset owner validates the prerequisite and records exposure and logging coverage. |
| Suspected compromise | The SOC correlates the timeline with a second sensor, preserves primary records and contacts the system owner. |
| Confirmed impact | Incident command coordinates the scoped containment and downstream owner actions listed in section 6. |

```mermaid
flowchart TD
    node_1["Tickler artifact or exact host"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Contain affected identities and hosts"]
    node_5["Verify recovery and impact"]
    node_6["Reopen on recurrence"]
    node_1 --> node_2
    node_2 -->|Insufficient| node_3
    node_2 -->|Corroborated| node_4
    node_4 --> node_5
    node_5 -->|Unexplained reuse| node_6
```

*Figure 6. SOC decision tree for escalation and closure.*

> [!TIP]
> Use tickler artifact or exact host as the first evidence pivot. Preserve immutable IDs, original UTC records and source time zones before widening scope.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Document malware and persistence removal, including unaffected legitimate companion files.
- [ ] Validate exact-host containment and trusted cloud service continuity.
- [ ] Reconcile targeted versus compromised identities and investigate resource actions.
- [ ] Assign provider and customer telemetry gaps; reopen on verified sample or unexplained C2 recurrence.

**Outstanding intelligence and telemetry.** Individual delivery paths, external cloud resource logs and contents transferred remain customer-specific. Public attribution does not establish any particular tenant compromise.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [Microsoft Threat Intelligence · Tickler investigation and indicators](https://www.microsoft.com/en-us/security/blog/2024/08/28/peach-sandstorm-deploys-new-custom-tickler-malware-in-long-running-intelligence-gathering-operations/)

<a name="s02"></a>

**S02** · [BleepingComputer · reporting on the Microsoft investigation](https://www.bleepingcomputer.com/news/security/APT33-Iranian-hacking-group-uses-new-tickler-malware-to-backdoor-us-govt-defense-orgs/)

<a name="s03"></a>

**S03** · [Microsoft Learn · DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

<a name="s04"></a>

**S04** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceFileEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s07"></a>

**S07** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s08"></a>

**S08** · [Microsoft Learn · AzureActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)

<a name="s09"></a>

**S09** · [MITRE ATT&CK · Malicious File](https://attack.mitre.org/techniques/T1204/002/)

<a name="s10"></a>

**S10** · [MITRE ATT&CK · Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Web Protocols](https://attack.mitre.org/techniques/T1071/001/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Password Spraying](https://attack.mitre.org/techniques/T1110/003/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)
