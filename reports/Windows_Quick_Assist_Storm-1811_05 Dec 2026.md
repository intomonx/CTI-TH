# Storm-1811 · Quick Assist social engineering and Black Basta

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Validate the support request, not just the remote-support binary. Microsoft observed unsolicited support contact leading to remote control and, in some intrusions, Black Basta ransomware. [S01](#s01)

**Priority.** An unapproved session followed by a second remote-management agent or unexplained network access warrants immediate endpoint isolation review.


> [!IMPORTANT]
> An authentic support application can participate in unauthorized remote control. Reconcile the person, ticket, time and endpoint.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| Mid-April 2024 | Microsoft began observing the Quick Assist activity. [S01](#s01) |
| 15 May 2024 | Microsoft published its investigation. [S01](#s01) |
| Late May–June 2024 | The updated report describes Teams messages and calls as additional contact channels. [S01](#s01) |

**Attribution.** Microsoft identified Storm-1811 as a financially motivated actor. Black Basta is a ransomware operation with affiliates; family identification alone cannot attribute an intrusion to this cluster. [S01](#s01) [S02](#s02)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["Mid-April 2024 · Remote support abuse"]
    node_2["15 May 2024 · Disclosure"]
    node_3["Late May–June 2024 · Contact channel expanded"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

The employee authorized a remote support session after a deceptive contact. The session connected an external helper to the desktop. Additional tools could outlive the original session, while reachable shares and reusable identities governed broader impact. [S01](#s01)

| Component or authority | Trust decision and evidence |
|---|---|
| Windows support client | Inventory approved remote support software and support operator identities. |
| Teams, voice and email | Preserve unsolicited contacts, call metadata, message IDs and mail-volume evidence. |
| Endpoint and shared storage | Document secondary agents, privileges and accessible critical shares. |

```mermaid
flowchart TD
    node_1["Unsolicited support contact"]
    node_2["Employee approval"]
    node_3["Controlled Windows desktop"]
    node_4["Secondary support agent"]
    node_5["Accessible data and shares"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** No Quick Assist CVE or affected version threshold is identified in this campaign. Scope where interactive remote assistance is available, what approval took place, and which privileges the user had. [S01](#s01)

**Exposure decision.** Review support-eligible workstations with priority for administrators, call-centre staff and users reporting unsolicited calls after a mailbox flood.

```mermaid
flowchart TD
    node_1["Windows support client"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Unapproved support session"]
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
| Social contact → remote control | Observed | Require user confirmation and endpoint corroboration. [S01](#s01) |
| Remote session → additional tooling | Observed in some cases | Compare with authorized ScreenConnect or other RMM deployment. [S01](#s01) |
| Ransomware → shared storage | Possible locally | Require verified encryption or service impact on each system. |

**Indicators of compromise.** Microsoft lists `upd7a[.]com` and SHA-256 `71d50b74f81d27feefbc2bc0f631b0ed7fcdf88b1abbd6d104e66638993786f8`. Preserve observation time and context. The support client itself is legitimate. [S01](#s01)

**Indicators of attack.** Mail flood or unsolicited call, followed by first-time Quick Assist and an unapproved remote client. Verify chronological order and the support ticket.

**Credential dependency.** Identify credentials typed or accessed during the session, cached administrator access, and identities used by secondary agents. Scope accounts actually available to the controlled desktop.

```mermaid
flowchart TD
    node_1["Unapproved support session"]
    node_2["Secondary support agent"]
    node_3["Accessible data and shares"]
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

- [ ] Terminate the unauthorized session, isolate the workstation where warranted, and obtain Teams/call metadata through approved channels.
- [ ] Preserve process trees, executable hashes and installed service inventory; find secondary agents and revoke their access.
- [ ] Review interactive and remote logons. Rotate exposed credentials from a trusted workstation.
- [ ] Check shares and backup integrity. Recover affected files from validated copies and test normal business workflows.

> [!CAUTION]
> Ending Quick Assist leaves any independent support agent or stolen session to be contained separately.

```mermaid
flowchart TD
    node_1["Stop remote access and isolate"]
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
| Who asked for access? | Call, Teams and help-desk records | A personal phone call may have no enterprise record. |
| Which programs ran? | Defender process, file and network events | A legitimate signature cannot establish operator intent. |
| Did encryption occur? | File-server and backup evidence | A burst of file changes alone can be normal sync. |

> [!WARNING]
> A client launch shows neither the remote helper identity nor successful remote control. Verify those with support records and the user.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** Compare workstation coverage with the approved Quick Assist and RMM population and support-ticket system. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory Quick Assist software records

Find candidate installations using normalized software metadata.

**Platform and sources** · Microsoft Defender XDR · `DeviceTvmSoftwareInventory` [S03](#s03)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceTvmSoftwareInventory
| where SoftwareName contains "quick" and SoftwareName contains "assist"
| project DeviceId, DeviceName, OSPlatform, SoftwareVendor, SoftwareName, SoftwareVersion
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Matches vendor or product metadata visible to Defender Vulnerability Management. |
| Triage and pivots | Check normalized names against a known installation, then verify the actual installed package and provenance. |
| False positives and baseline | Include every match. Legitimate product installations are expected. |
| Limitations | Inventory may miss portable tools, embedded libraries or devices outside TVM. |
| ATT&CK | Coverage measurement; no technique inferred. |


<a name="sec-09"></a>

## 9. Detection Engineering

Correlate support client launch, an unticketed session and unapproved follow-on tooling. Keep approved sessions searchable as a baseline.

### H02 · Identify Quick Assist execution

Locate support sessions for ticket reconciliation.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName =~ "QuickAssist.exe"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns process starts for the named Windows client. |
| Triage and pivots | Correlate the timestamp with a real support ticket and caller verification. |
| False positives and baseline | One unexpected start after user contact is reviewable. Legitimate help-desk activity is common. |
| Limitations | A launch is not evidence that a helper connected. |
| ATT&CK | T1219 · Remote Access Tools |

### H03 · Search for the published artifact digest

Locate retained file evidence for one source-verified campaign artifact.

**Platform and sources** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(30d) and SHA256 =~ "71d50b74f81d27feefbc2bc0f631b0ed7fcdf88b1abbd6d104e66638993786f8"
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

### H04 · Find first-seen destinations for remote support clients

Identify new per-device destinations associated with remote support clients.

**Platform and sources** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let events = DeviceNetworkEvents
| where Timestamp >= ago(30d)
| where InitiatingProcessFileName contains "screenconnect" or InitiatingProcessFileName =~ "QuickAssist.exe"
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
| Triage and pivots | Identify authorized RMM tenant or relay and compare with support records. |
| False positives and baseline | Start with one new destination; legitimate cloud relays rotate. |
| Limitations | Relay IPs often represent shared infrastructure. |
| ATT&CK | T1219 · Remote Access Tools |

### H05 · Find secondary remote-control tooling

Find an additional support agent on the user’s workstation.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName contains "screenconnect" or ProcessVersionInfoProductName contains "NetSupport"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId, ProcessCommandLine, ProcessIntegrityLevel, AccountSid
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Tests a filename and vendor product metadata for secondary tooling. |
| Triage and pivots | Validate installer origin, first installation, service configuration and support tenant. |
| False positives and baseline | Review each unexpected agent; approved managed service providers use these products. |
| Limitations | Renamed clients or missing product metadata can evade the filter. |
| ATT&CK | T1219 · Remote Access Tools |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Ask the user which prompts appeared and which accounts were available. Check remote and cloud authentication for those identities only.

### H06 · Identify new remote logon sources

Look for another account connecting after the support call.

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

Determine whether a potentially exposed support or employee identity accessed new cloud resources.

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
| Triage and pivots | Compare sign-in time with the call and support ticket. |
| False positives and baseline | Review each unexpected success after the earliest exposure; compare 30 days of user devices, networks and scheduled work. |
| Limitations | Interactive sign-in data omits many app-only and previously issued token accesses. A local account may have no cloud identity. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Check shared storage and other endpoints reachable through the user or support agent; assess ransomware impact with storage owners.

### H08 · Scope remote share activity

Determine which remote clients touched files on the scoped host during the remote-support incident.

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

Check for control-plane changes by a verified cloud identity linked to the remote-support incident.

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
| where DeviceId == device and (FileName =~ "QuickAssist.exe")
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns matching post-control processes on the investigated endpoint. An unset cutoff intentionally returns no rows. |
| Triage and pivots | Confirm recurrence against a new authorized ticket or reopen the case. |
| False positives and baseline | Review one recurrence, starting with 72 hours. Document approved validation activity and extend for sensor latency or offline assets. |
| Limitations | A separate RMM service can persist without Quick Assist relaunch. |
| ATT&CK | T1219 · Remote Access Tools |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Command and Control | T1219 · Remote Access Tools [S10](#s10) | Identify Quick Assist execution, Find first-seen destinations for remote support clients, Find secondary remote-control tooling, Check for recurrence after recovery |
| Command and Control | T1105 · Ingress Tool Transfer [S11](#s11) | Search for the published artifact digest |
| Lateral Movement | T1021 · Remote Services [S12](#s12) | Identify new remote logon sources |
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
    node_1["Unapproved support session"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Stop remote access and isolate"]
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
> Use unapproved support session as the first evidence pivot. Preserve immutable IDs, original UTC records and source time zones before widening scope.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Close all unauthorized remote-control channels and validate removal of secondary agents.
- [ ] Reconcile support personnel, credentials used and neighboring endpoints.
- [ ] Validate file and backup integrity plus tested restoration where affected.
- [ ] Monitor for new remote agents, malicious artifacts and repeat support contact.

**Outstanding intelligence and telemetry.** Helper identity, precise user actions, contents viewed and encryption scope require local support, endpoint and storage records.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [Microsoft Threat Intelligence · Quick Assist campaign and June update](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/)

<a name="s02"></a>

**S02** · [Joint advisory AA24-131A · Black Basta affiliate activity](https://www.cisa.gov/sites/default/files/2024-11/aa24-131a-joint-csa-stopransomware-black-basta_3.pdf#page=3)

<a name="s03"></a>

**S03** · [Microsoft Learn · DeviceTvmSoftwareInventory](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwareinventory-table)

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

**S10** · [MITRE ATT&CK · Remote Access Tools](https://attack.mitre.org/techniques/T1219/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · SMB/Windows Admin Shares](https://attack.mitre.org/techniques/T1021/002/)
