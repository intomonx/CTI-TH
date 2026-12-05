# Volt Typhoon · Persistent access to critical infrastructure IT

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Prioritize anomalous use of valid accounts on management systems serving critical infrastructure. Agencies confirmed compromise in IT environments and assessed a strategic risk to OT. Local OT disruption requires separate evidence. [S01](#s01)

**Priority.** Escalate activity spanning an edge login, an unusual privileged Windows session and access to an OT-adjacent management asset to the IT and operations leads.


> [!IMPORTANT]
> Investigate cross-zone access with the operations owner. Separate a reachable interface, a successful session and a verified change to a physical process.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| Mid-2021 onward | Microsoft traced its tracked cluster to activity from mid-2021. [S02](#s02) |
| 24 May 2023 | Microsoft disclosed targeting including Guam. [S02](#s02) |
| 7 February 2024 | Joint responders described multi-sector compromises and evidence of at least five years of access in some victims. Their evidence set differs from Microsoft’s. [S01](#s01) |

**Attribution.** The authoring agencies identified PRC state-sponsored Volt Typhoon and assessed pre-positioning for potential disruption. Intent is an assessment; the specific IT compromises are observations. [S01](#s01)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["Mid-2021 onward · Vendor tracking"]
    node_2["24 May 2023 · Vendor disclosure"]
    node_3["7 February 2024 · Joint assessment"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

Compromised perimeter infrastructure and valid accounts could give access to IT administration. Remote services, identity infrastructure and OT-adjacent jump hosts form separate trust boundaries. Native utilities and legitimate account use complicate binary-based detection. [S01](#s01) [S02](#s02)

| Component or authority | Trust decision and evidence |
|---|---|
| Edge and remote access infrastructure | Preserve device configurations, authentication, VPN and upstream flow. |
| Directory servers and privileged workstations | Baseline source workstations, duty times and approved directory maintenance. |
| OT-adjacent access gateways | Map authorized IT-to-OT paths with plant/site operators. |

```mermaid
flowchart TD
    node_1["External access infrastructure"]
    node_2["IT access boundary"]
    node_3["Privileged management session"]
    node_4["Directory and file services"]
    node_5["OT-adjacent gateway"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** This is multi-environment activity rather than a single product defect. Inventory vendor, model, firmware, remote access configuration, authentication dependencies and physical site for each relevant edge system. [S01](#s01)

**Exposure decision.** Determine which accounts can administer edge devices and cross zones. Use approved diagrams and passive records to establish reachability and use.

```mermaid
flowchart TD
    node_1["Edge and remote access infrastructure"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Unexpected management session"]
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
| Edge → valid IT account | Observed pattern | Use appliance auth and VPN session records. [S01](#s01) |
| Privileged IT access → credential resources | Observed | Review DC maintenance and unusual destination hosts. [S01](#s01) [S02](#s02) |
| IT → operational disruption | Assessed objective | An alarm or reachable controller is insufficient to establish a process change. [S01](#s01) |

**Indicators of compromise.** The advisory describes compromised proxy infrastructure. Use dated agency indicators in their original context. A residential IP, native executable or shared service is a low-specificity lead. [S01](#s01) [S02](#s02)

**Indicators of attack.** Unscheduled directory maintenance, a new source for a privileged account, unfamiliar management traffic crossing site boundaries and missing change authorization.

**Credential dependency.** VPN credentials, local administrative accounts, directory administrators and OT vendor support accounts have different rotation owners and operational dependencies.

```mermaid
flowchart TD
    node_1["Unexpected management session"]
    node_2["Directory and file services"]
    node_3["OT-adjacent gateway"]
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

- [ ] Preserve perimeter, directory and inter-zone evidence with synchronized UTC offsets.
- [ ] Restrict unapproved remote management and contain implicated IT credentials through independently trusted administrative paths.
- [ ] Coordinate any change to OT-adjacent equipment with site operations and safety personnel. Preserve configurations before replacement.
- [ ] Rebuild compromised access infrastructure as necessary and validate segmented access, credential rotation and approved support paths.

> [!CAUTION]
> Coordinate containment with site operations before changing a gateway supporting production. Verify fallback access and service continuity.

```mermaid
flowchart TD
    node_1["Contain unauthorized IT access"]
    node_2["Reconcile site and identity dependencies"]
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
| How was IT accessed? | Edge and VPN logs plus IdP events | SOHO proxies and NAT obscure operator identity. |
| What changed in IT? | Host, domain controller and admin audit | Approved native tools can resemble attacker activity. |
| Was OT affected? | Passive boundary flows, jump-host and operator records | IT sensor data alone cannot demonstrate OT actions. |

> [!WARNING]
> Long dwell times can exceed normal SOC retention. Report the oldest independent source for each site and avoid claiming the earliest retained event is the initial compromise.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** Include edge equipment without agents and OT-adjacent systems tracked by plant engineers. Validate normal management source/destination pairs per site. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory Windows management hosts

Identify monitored assets eligible for the case-specific exposure review.

**Platform and sources** · Microsoft Defender XDR · `DeviceInfo` [S03](#s03)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceInfo
| where Timestamp >= ago(30d)
| summarize arg_max(Timestamp, *) by DeviceId
| where OSPlatform startswith "WindowsServer"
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

Combine role, time, originating host and approved maintenance. A native utility name alone is unsuitable for an actor-specific alert.

### H02 · Review directory database maintenance utilities

Locate powerful directory maintenance activity on monitored hosts.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName =~ "ntdsutil.exe"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Captures a legitimate utility that merits source and role context. |
| Triage and pivots | Check DC role, administrator, approved backup and destination artifacts. |
| False positives and baseline | Review one unapproved start. Directory maintenance and tests can be legitimate. |
| Limitations | A process start alone does not establish credential collection. |
| ATT&CK | T1003 · OS Credential Dumping |

### H03 · Find directory database copies in file telemetry

Look for observed file operations on a sensitive directory database basename.

**Platform and sources** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents | where Timestamp >= ago(7d) and FileName =~ "ntds.dit"
| project Timestamp, DeviceName, FolderPath, ActionType, InitiatingProcessFileName, InitiatingProcessAccountName, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns file operations on candidates including normal database and backup files. |
| Triage and pivots | Review folder, writer, destination owner, change ticket and copy lineage. |
| False positives and baseline | Review one unexpected directory database copy; supported backup procedures generate benign records. |
| Limitations | Unavailable file telemetry or alternate names can hide staging. |
| ATT&CK | T1003 · OS Credential Dumping |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare against the same identity, asset class or approved client. Retain the previous baseline when provisioning or source coverage changes.

### H04 · Find first-seen destinations for management clients

Identify new per-device destinations associated with management clients.

**Platform and sources** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let events = DeviceNetworkEvents
| where Timestamp >= ago(30d)
| where InitiatingProcessFileName in~ ("mstsc.exe", "ssh.exe")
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
| Triage and pivots | Compare with approved jump hosts and site-zone destinations. |
| False positives and baseline | Pilot one new off-segment peer for a privileged workstation. Authorized vendor support may add peers. |
| Limitations | Appliance-originated connections are outside endpoint telemetry. |
| ATT&CK | T1021 · Remote Services |

### H05 · Review native proxy configuration activity

Identify potential changes to management traffic routing.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName =~ "netsh.exe" and ProcessCommandLine has "portproxy"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId, ProcessCommandLine, ProcessIntegrityLevel, AccountSid
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Selects a relevant administrative context; inspection and modification both match. |
| Triage and pivots | Validate whether state changed using preserved configuration and change control. |
| False positives and baseline | Review each unexpected invocation. Infrastructure and troubleshooting can be legitimate. |
| Limitations | Native tool usage does not prove a redirect was established. |
| ATT&CK | T1090 · Proxy |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

For each high-value account, scope local, domain, VPN and cloud uses independently. Confirm ownership through a trusted channel.

### H06 · Identify new remote logon sources

Find new sources for valid accounts on the IT jump host.

**Platform and sources** · Microsoft Defender XDR · `DeviceLogonEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let events = DeviceLogonEvents
| where Timestamp >= ago(30d) and DeviceId == device and isnotempty(RemoteIP) and isnotempty(AccountName)
| project Timestamp, DeviceId, DeviceName, AccountDomain, AccountName, RemoteIP, LogonType, ActionType, IsLocalAdmin, ReportId;
events | where Timestamp >= ago(1d)
| join kind=leftanti (events | where Timestamp < ago(1d) | distinct DeviceId, AccountDomain, AccountName, RemoteIP) on DeviceId, AccountDomain, AccountName, RemoteIP
| order by Timestamp asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Finds a previously unseen account/source tuple on the affected host, including unsuccessful attempts. |
| Triage and pivots | Inspect logon outcome, privilege, authentication method and source endpoint. Confirm whether the remote principal was authorized in the case interval. |
| False positives and baseline | One new pair starts triage. Compare 29 days of support, jump-host and service activity. |
| Limitations | Sensor coverage varies by platform. Reused addresses, legitimate remote activity and local-only access limit this lead. |
| ATT&CK | T1021 · Remote Services |

### H07 · Trace the exposed identity into Entra

Scope cloud use of a privileged account tied to the site case.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S08](#s08)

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
| Triage and pivots | Validate cloud entitlement and compare access with expected duties. |
| False positives and baseline | Review each unexpected success after the earliest exposure; compare 30 days of user devices, networks and scheduled work. |
| Limitations | Interactive sign-in data omits many app-only and previously issued token accesses. A local account may have no cloud identity. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Review file-server activity, administrative changes and approved boundary flows; obtain operations approval for any investigation that touches production equipment.

### H08 · Scope remote share activity

Determine which remote clients touched files on the scoped host during the Volt Typhoon investigation.

**Platform and sources** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceFileEvents | where Timestamp >= ago(7d) and DeviceId == device and isnotempty(ShareName)
| project Timestamp, DeviceName, ActionType, ShareName, RequestSourceIP, RequestAccountDomain, RequestAccountName, FolderPath, FileName, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Shares with file telemetry supply candidate requests and remote principals. |
| Triage and pivots | Resolve each share owner, operation and source account. Check server-side audit for read and write semantics. |
| False positives and baseline | Review unexplained operations near the incident. File servers, deployment and backup systems have high normal volume. |
| Limitations | Endpoint file events do not record every read or prove data left the environment. |
| ATT&CK | T1021.002 · SMB/Windows Admin Shares |

### H09 · Review downstream subscription changes

Check for control-plane changes by a verified cloud identity linked to the Volt Typhoon investigation.

**Platform and sources** · Microsoft Sentinel · `AzureActivity` [S09](#s09)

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
| where DeviceId == device and (FileName =~ "ntdsutil.exe")
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns matching post-control processes on the investigated endpoint. An unset cutoff intentionally returns no rows. |
| Triage and pivots | Verify any maintenance activity against the restored owner and approved admin path. |
| False positives and baseline | Review one recurrence, starting with 72 hours. Document approved validation activity and extend for sensor latency or offline assets. |
| Limitations | Edge persistence or stolen credentials can survive without the selected utility. |
| ATT&CK | T1003 · OS Credential Dumping |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Credential Access | T1003 · OS Credential Dumping [S10](#s10) | Review directory database maintenance utilities, Find directory database copies in file telemetry, Check for recurrence after recovery |
| Lateral Movement | T1021 · Remote Services [S11](#s11) | Find first-seen destinations for management clients, Identify new remote logon sources |
| Command and Control | T1090 · Proxy [S12](#s12) | Review native proxy configuration activity |
| Initial Access / Persistence / Privilege Escalation | T1078.004 · Cloud Accounts [S13](#s13) | Trace the exposed identity into Entra, Review downstream subscription changes |
| Lateral Movement | T1021.002 · SMB/Windows Admin Shares [S14](#s14) | Scope remote share activity |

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
    node_1["Unexpected management session"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Contain unauthorized IT access"]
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
> Use unexpected management session as the first evidence pivot. Preserve immutable IDs, original UTC records and source time zones before widening scope.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Account for affected management paths and document independent evidence for each site.
- [ ] Restore trusted edge configuration and replace compromised credentials jointly with asset owners.
- [ ] Validate IT/OT boundary policy and normal operating-state evidence.
- [ ] Retain long-term monitoring and formally assign residual risk for unavailable appliance logs.

**Outstanding intelligence and telemetry.** Local dwell time, operator intent, precise credential provenance and OT impact remain unverified without site evidence.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [Joint advisory AA24-038A · agency incident response findings](https://www.cisa.gov/sites/default/files/2024-03/aa24-038a_csa_prc_state_sponsored_actors_compromise_us_critical_infrastructure_3.pdf#page=3)

<a name="s02"></a>

**S02** · [Microsoft · US critical infrastructure investigation](https://www.microsoft.com/en-us/security/blog/2023/05/24/volt-typhoon-targets-us-critical-infrastructure-with-living-off-the-land-techniques/)

<a name="s03"></a>

**S03** · [Microsoft Learn · DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

<a name="s04"></a>

**S04** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceFileEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s07"></a>

**S07** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s08"></a>

**S08** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s09"></a>

**S09** · [Microsoft Learn · AzureActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)

<a name="s10"></a>

**S10** · [MITRE ATT&CK · OS Credential Dumping](https://attack.mitre.org/techniques/T1003/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Proxy](https://attack.mitre.org/techniques/T1090/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · SMB/Windows Admin Shares](https://attack.mitre.org/techniques/T1021/002/)
