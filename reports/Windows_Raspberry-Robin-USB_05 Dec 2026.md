# Raspberry Robin · Removable-media infections and follow-on access

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Identify the removable device and every workstation it touched. Microsoft documented cases where an initial Raspberry Robin infection led to additional malware; only downstream evidence establishes that transition. [S01](#s01) [S02](#s02)

**Priority population.** Windows workstations accepting removable media, shared kiosks and accounts used on confirmed hosts.

> [!IMPORTANT]
> Maintain separate host, media and secondary-payload inventories. A cleaned workstation can be exposed again by the original drive.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| September 2021 | Red Canary first tracked this cluster. [S01](#s01) |
| May 2022 | Red Canary published its initial findings. [S01](#s01) |
| October 2022 | Microsoft detailed relationships with additional malware and downstream activity. [S02](#s02) |

**Attribution and confidence.** Raspberry Robin names a worm and activity cluster. Multiple operators and downstream malware were observed; ransomware-brand attribution needs separate evidence. [S01](#s01) [S02](#s02)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["September 2021 · Early observation"]
    node_2["May 2022 · Public reporting"]
    node_3["October 2022 · Follow-on investigation"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

An infected removable drive presented a shortcut to the user. Endpoint activity and a network-connected Windows Installer process provided additional pivots. Some infrastructure involved compromised third-party devices. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| Removable storage | Record device identifier, physical owner and custody; preserve media with forensic controls. |
| Windows endpoint | Collect process lineage, shortcut metadata, device events and account. |
| DNS and egress | Preserve hostname and originating process at contact time. |

```mermaid
flowchart TD
    node_1["Removable drive"]
    node_2["User opens shortcut"]
    node_3["Windows execution context"]
    node_4["External infrastructure"]
    node_5["Secondary payloads"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** No single Windows patch or QNAP product release defines an infected endpoint. Relevant conditions include removable-media access, user interaction and observed executable/network activity. [S01](#s01)

**Local assessment.** Reconcile physical media custody and mount history with shortcut, process and DNS evidence. Sequence events within the same workstation and user session.

```mermaid
flowchart TD
    node_1["Removable storage"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["USB mount near suspicious installer"]
    node_1 --> node_2
    node_2 -->|No| node_3
    node_2 -->|Yes or unknown| node_4
    node_4 --> node_5
```

*Figure 3. Determine which assets require incident investigation.*

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

| Path | Intelligence status | What bounds local impact |
|---|---|---|
| Media → Windows execution | Observed | Confirm mount, shortcut and process sequence. [S01](#s01) |
| Installer → external infrastructure | Observed | Check process-bound network records. [S01](#s01) |
| Infection → additional malware | Observed in a subset | Identify the actual second payload before assigning impact. [S02](#s02) |

**IOCs.** Microsoft lists `aviadronazhed[.]com` as an IcedID C2 in a dated follow-on example. It is a downstream indicator, not a universal Raspberry Robin marker. [S02](#s02)

**IOAs.** Recent mount, suspicious shortcut execution, interpreter-launched installer and unexpected egress. A drive letter or a signed Windows installer by itself has low specificity.

**Credential dependencies.** Identify users logged on during execution and review admin sessions only where exposure is plausible. Scope any secondary credential-access detections separately.

```mermaid
flowchart TD
    node_1["USB mount near suspicious installer"]
    node_2["External infrastructure"]
    node_3["Secondary payloads"]
    node_4["Verify actor and resource outcome"]
    node_5["Identify affected owners"]
    node_1 --> node_2
    node_1 --> node_3
    node_2 --> node_4
    node_3 --> node_4
    node_4 --> node_5
```

*Figure 4. Scope downstream access and record disclosure evidence.*

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] Secure suspected removable media and preserve its metadata without mounting it on production machines.
- [ ] Isolate confirmed infections, collect installation and egress evidence, and enumerate every device that used the same media.
- [ ] Remove verified persistence and secondary malware or rebuild from trusted images. Review exposed identities.
- [ ] Validate device-control enforcement and monitor the full physical media recirculation cycle.

> [!CAUTION]
> Do not test a suspect device in another ordinary workstation. Use approved forensic handling.

```mermaid
flowchart TD
    node_1["Contain endpoint and media"]
    node_2["Preserve original evidence"]
    node_3["Recover exposed endpoint accounts"]
    node_4["Validate replacement and old access"]
    node_5["Restore approved service"]
    node_1 --> node_2
    node_1 --> node_3
    node_2 --> node_4
    node_3 --> node_4
    node_4 --> node_5
```

*Figure 5. Containment, credential recovery and service validation.*

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

| Question | Best available record | Interpretation limit |
|---|---|---|
| Which media moved? | USB mount records, asset/custody logs | Serials can be missing or duplicated. |
| Did a user run a shortcut? | Process tree, shell artifacts and file metadata | Mount time alone does not imply execution. |
| Was a second payload delivered? | File/network events and EDR detections | Some infrastructure is shared or compromised. |

> [!WARNING]
> Inventory built only from managed USB events will omit unmanaged endpoints and offline devices.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Add shared stations and contractor devices through site asset owners.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Inventory Windows sensor coverage

Identify the population for a Raspberry Robin infection and assign a verification owner to each candidate.

**Platform and required data** · Microsoft Defender XDR · `DeviceInfo` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceInfo | where Timestamp >= ago(30d)
| summarize arg_max(Timestamp, *) by DeviceId
| where OSPlatform startswith "Windows"
| project Timestamp, DeviceId, DeviceName, OSPlatform, MachineGroup, OnboardingStatus, SensorHealthState
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Selects the latest asset observation before evaluating platform scope. |
| Investigation and triage | Reconcile returned IDs with CMDB, native product inventory and the incident owner. Establish whether the asset was in scope at the earliest confirmed activity. |
| False positives and baseline | Include every eligible host and reconcile stale records. This is a population estimate. |
| Detection limits | Platform alone does not establish a vulnerable configuration or campaign contact. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |


<a name="sec-09"></a>

## 9. Detection Engineering

Correlate by immutable device ID and short time window, then confirm actual file origin.

### H02 · Find interpreter-launched installer processes

Locate execution evidence for a Raspberry Robin infection and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName =~ "msiexec.exe" and InitiatingProcessFileName in~ ("cmd.exe","wscript.exe","cscript.exe")
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Check media mount, process path, user and prior software deployment. |
| False positives and baseline | A single observation after an unapproved mount is reviewable; software packaging creates similar trees. |
| Detection limits | The same tree can arise without removable media. |
| ATT&CK | T1218.007 · Msiexec |

### H03 · Build the USB mount timeline

Test the artifact evidence associated with a Raspberry Robin infection.

**Platform and required data** · Microsoft Defender XDR · `DeviceEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceEvents
| where Timestamp >= ago(7d)
| where ActionType == "UsbDriveMounted"
| project Timestamp, DeviceId, DeviceName, ActionType, AdditionalFields, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns observed media mounts for correlation with incident time. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | All mounts are candidates; normal permitted removable storage is common. |
| Detection limits | Action and additional field availability depend on sensor and platform. |
| ATT&CK | T1091 · Replication Through Removable Media |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by USB policy group, user role and authorized software distribution. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for Windows Installer

Prioritize unfamiliar endpoints reached by Windows Installer in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let e = DeviceNetworkEvents
| where Timestamp >= ago(30d) and (InitiatingProcessFileName =~ "msiexec.exe") and isnotempty(RemoteIP)
| project Timestamp, DeviceName, DeviceId, RemoteIP, RemoteUrl, RemotePort, ActionType, InitiatingProcessFileName;
let old = e | where Timestamp < ago(1d) | distinct DeviceId, RemoteIP;
e | where Timestamp >= ago(1d)
| join kind=leftanti old on DeviceId, RemoteIP
| summarize First=min(Timestamp), Last=max(Timestamp), Actions=make_set(ActionType, 8), Hosts=make_set(RemoteUrl, 10), Ports=make_set(RemotePort, 8) by DeviceId, DeviceName, RemoteIP, InitiatingProcessFileName
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Compares the last day with a disjoint 29-day history for the selected process class. Review the action to distinguish successful connections from attempts. |
| Investigation and triage | Compare hostname and process ancestry with managed software distribution. |
| False positives and baseline | New deployment CDNs are common; prioritize unapproved peers after an unusual mount. |
| Detection limits | DNS and network traffic may be attributed to a different process. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Inspect selected DLL launchers on the affected host

Investigate secondary activity around the suspicious install.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName in~ ("rundll32.exe","regsvr32.exe")
| project Timestamp, DeviceId, FileName, FolderPath, AccountName, ProcessCommandLine, InitiatingProcessFileName, ProcessIntegrityLevel, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Verify module hash/path and parent against a trusted installation. |
| False positives and baseline | Both files are routine Windows components. Require an unusual module or corroborated sequence. |
| Detection limits | Names alone cannot establish this worm or a follow-on infection. |
| ATT&CK | T1105 · Ingress Tool Transfer |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Distinguish logged-on users from confirmed compromised identities.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during a Raspberry Robin infection.

**Platform and required data** · Microsoft Sentinel · `SigninLogs` [S08](#s08)

<details>
<summary>Show hunting query</summary>

```kusto
let who = "REPLACE_WITH_ENTRA_USER_OBJECT_ID";
SigninLogs | where TimeGenerated >= ago(7d) and UserId =~ who
| project TimeGenerated, UserPrincipalName, AppDisplayName, ResourceDisplayName, IPAddress, ResultType, AuthenticationRequirement, SessionId, CorrelationId
| order by TimeGenerated asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Retains failed and successful interactive sign-ins for a user independently connected to the incident. |
| Investigation and triage | Compare the sign-in time with the verified local exposure interval and the user’s known devices. |
| False positives and baseline | Review each unexplained success around exposure. Compare 30 days of known egress, applications and devices; ordinary travel can look anomalous. |
| Detection limits | An interactive sign-in cannot prove credential theft. Service account, non-interactive and existing-session activity need different records. |
| ATT&CK | T1078.004 · Cloud Accounts |

### H07 · Find new remote users and source addresses

Test for follow-on remote access on the implicated host.

**Platform and required data** · Microsoft Defender XDR · `DeviceLogonEvents` [S09](#s09)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let e = DeviceLogonEvents | where Timestamp >= ago(30d) and DeviceId == device and isnotempty(RemoteIP) and isnotempty(AccountName)
| project Timestamp, DeviceId, AccountDomain, AccountName, RemoteIP, ActionType, LogonType, IsLocalAdmin, ReportId;
e | where Timestamp >= ago(1d)
| join kind=leftanti (e | where Timestamp < ago(1d) | distinct AccountDomain, AccountName, RemoteIP) on AccountDomain, AccountName, RemoteIP
| order by Timestamp asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Surfaces first-observed user/source combinations for the case device. Both attempts and successes may appear. |
| Investigation and triage | Resolve the source host in VPN or network records. Compare account role, local-admin status, time and outcome with the approved support record. |
| False positives and baseline | One unfamiliar successful administrator session warrants review. Baseline over 29 days. New support hosts and address churn are frequent. |
| Detection limits | A reused credential on a familiar network can evade novelty. Platform and authentication-source coverage vary. |
| ATT&CK | T1021 · Remote Services |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Track files, peer hosts and downstream malware independently; cross-check secondary access in IdP/workload data.

### H08 · Correlate mounts with installer starts

Find installer starts soon after a USB mount without presuming causation.

**Platform and required data** · Microsoft Defender XDR · `DeviceEvents` [S06](#s06), `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let mounts = DeviceEvents | where Timestamp >= ago(7d) and ActionType == "UsbDriveMounted"
| project DeviceId, MountAt=Timestamp, AdditionalFields;
DeviceProcessEvents | where Timestamp >= ago(7d) and FileName =~ "msiexec.exe"
| project DeviceId, DeviceName, StartAt=Timestamp, InitiatingProcessFileName, AccountName, ReportId
| join kind=inner mounts on DeviceId
| where StartAt between (MountAt .. (MountAt+15m))
| project DeviceName, DeviceId, MountAt, StartAt, AccountName, InitiatingProcessFileName, AdditionalFields, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Time-ordered join produces one candidate per mount/start pair. |
| Investigation and triage | Recover shortcut target and installation origin; check whether install was already scheduled. |
| False positives and baseline | Pilot 15 minutes and compare normal install rate on USB-enabled workstations. Duplicate mounts can multiply rows. |
| Detection limits | An installation delayed beyond the window or on an unmonitored host is missed. |
| ATT&CK | T1091 · Replication Through Removable Media |

### H09 · Check downstream access in connected cloud services

Determine which cloud resources an independently identified case user accessed during a Raspberry Robin infection.

**Platform and required data** · Microsoft Defender XDR · `CloudAppEvents` [S10](#s10)

<details>
<summary>Show hunting query</summary>

```kusto
let who = "REPLACE_WITH_VERIFIED_ACCOUNT_OBJECT_ID";
CloudAppEvents | where Timestamp >= ago(7d) and AccountObjectId =~ who
| project Timestamp, Application, ActionType, ObjectName, ObjectId, IPAddress, IsAdminOperation, ReportId
| order by Timestamp asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Retrieves connected workload activity for one case identity, including operations the source classifies as administrative. |
| Investigation and triage | Resolve changed/read objects in the native workload. Verify actor, authorization, operation result and data classification. Give the data owner a bounded list of objects and times for review. |
| False positives and baseline | Prioritize any unusual sensitive object or privilege change. Compare normal duties over 30 days; routine sync and administration are expected. |
| Detection limits | Depends on Defender for Cloud Apps and populated object IDs. A recorded action is insufficient to establish exfiltrated content. |
| ATT&CK | T1078.004 · Cloud Accounts |

### H10 · Test for recurrence after containment

Monitor for recurrence of the initial execution lead after the recorded control.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let cutoff = datetime(null); // Replace null with the actual UTC containment time.
DeviceProcessEvents | where DeviceId == device and isnotnull(cutoff)
| where Timestamp between (cutoff .. (cutoff+72h))
| where FileName =~ "msiexec.exe" and InitiatingProcessFileName in~ ("cmd.exe","wscript.exe","cscript.exe")
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | The null control time deliberately yields no matches until configured. Returns the same execution predicate within 72 hours after the actual control. |
| Investigation and triage | Compare the new event with the preserved original, clean build and approved recovery ticket. Escalate unexplained reuse. |
| False positives and baseline | Investigate one unexplained match. Confirm legitimate test or restoration activity. Extend monitoring through the next normal deployment or maintenance cycle. |
| Detection limits | Independent persistence, stolen sessions and telemetry interruption can outlast the original process. |
| ATT&CK | T1218.007 · Msiexec |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Hunt or investigation purpose |
|---|---|---|
| Defense Evasion | T1218.007 · Msiexec [S11](#s11) | Find interpreter-launched installer processes, Test for recurrence after containment |
| Initial Access / Lateral Movement | T1091 · Replication Through Removable Media [S12](#s12) | Build the USB mount timeline, Correlate mounts with installer starts |
| Command and Control | T1105 · Ingress Tool Transfer [S13](#s13) | Inspect selected DLL launchers on the affected host |
| Initial Access / Persistence | T1078.004 · Cloud Accounts [S14](#s14) | Trace exposed identities into cloud applications, Check downstream access in connected cloud services |
| Lateral Movement | T1021 · Remote Services [S15](#s15) | Find new remote users and source addresses |

Mappings express the hypothesis under investigation. Record local observations and supporting identifiers before assigning a technique to an incident.

<a name="sec-14"></a>

## 14. SOC Investigation and Response

| Disposition | Required action |
|---|---|
| Exposure identified | Record the affected asset, build or prerequisite and assign an owner to verify its historical exposure. |
| Suspicious activity | Preserve the original evidence and verify the user, service or deployment action through an independent source. |
| Confirmed compromise | Contain the confirmed path, investigate each downstream identity or resource, and assign an owner for recovery. |

```mermaid
flowchart TD
    node_1["USB mount near suspicious installer"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Contain endpoint and media"]
    node_5["Verify downstream impact"]
    node_6["Reopen on unexplained recurrence"]
    node_1 --> node_2
    node_2 -->|Insufficient| node_3
    node_2 -->|Yes| node_4
    node_4 --> node_5
    node_5 -->|New evidence| node_6
```

*Figure 6. Escalation and reopening decisions.*

> [!TIP]
> Preserve the original timestamp, immutable asset ID and evidence record behind usb mount near suspicious installer. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Account for suspect media and all identified recipient hosts.
- [ ] Verify endpoint recovery and removal of any independently observed follow-on payload.
- [ ] Reconcile account exposure and test removable-media controls.

**Open questions.** The user who introduced media, unmanaged movements and downstream operator identity may remain unknown.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [Red Canary · Raspberry Robin cluster and detection research](https://redcanary.com/threat-detection-report/threats/raspberry-robin/)

<a name="s02"></a>

**S02** · [Microsoft Threat Intelligence · pre-ransomware ecosystem and dated IOCs](https://www.microsoft.com/en-us/security/blog/2022/10/27/raspberry-robin-worm-part-of-larger-ecosystem-facilitating-pre-ransomware-activity/)

<a name="s03"></a>

**S03** · [Microsoft Learn · documented USB mount action](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-changes)

<a name="s04"></a>

**S04** · [Microsoft Learn · DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · DeviceEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceevents-table)

<a name="s07"></a>

**S07** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s08"></a>

**S08** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s09"></a>

**S09** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s10"></a>

**S10** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Msiexec](https://attack.mitre.org/techniques/T1218/007/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Replication Through Removable Media](https://attack.mitre.org/techniques/T1091/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)
