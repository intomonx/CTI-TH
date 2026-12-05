# GOOTLOADER · Search-delivered scripts and scheduled persistence

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Reconstruct the route from a search result to script execution, then identify any installed second stage. A browser visit or downloaded archive alone establishes only exposure. [S01](#s01) [S02](#s02)

**Priority population.** Windows users downloading agreement templates and other documents from search results, particularly on devices with script execution enabled.

> [!IMPORTANT]
> Recover download provenance, task definition and child-process evidence before deleting the original archive.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| January 2021 onward | Mandiant reported responding to infections from this period. [S01](#s01) |
| 2021 | Sophos described manipulated search results and compromised websites serving lures. [S02](#s02) |
| November 2022 | Mandiant observed a variant adding a second script and a scheduled task. Its retrospective was published in January 2023. [S01](#s01) |

**Attribution and confidence.** Mandiant associated the documented loader and infrastructure with UNC2565. Any secondary payload or later intrusion requires its own attribution assessment. [S01](#s01)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["January 2021 onward · Response observations"]
    node_2["2021 · Delivery research"]
    node_3["November 2022 · New persistence pattern"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

Search-result manipulation brought users to compromised sites offering an archive resembling the desired document. Execution crossed from the browser download into Windows Script Host. In a documented variant a user-context scheduled task could survive logoff. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| Browser and download cache | Collect landing URL, downloaded object, archive members and origin metadata. |
| Windows Script Host | Preserve process, script file and task history. |
| User profile and registry | Review persisted components, owner and later logon activity. |

```mermaid
flowchart TD
    node_1["Search result"]
    node_2["Compromised web page"]
    node_3["User executes script"]
    node_4["Task or user profile"]
    node_5["Secondary payload"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** No single vulnerable browser or Windows build defines exposure. Scope script-host availability, file associations, user interaction and endpoint control coverage. [S01](#s01)

**Local assessment.** Trace the actual source URL, archive, extracted script, user and session. Check browser history in addition to Mark-of-the-Web or file-origin metadata.

```mermaid
flowchart TD
    node_1["Browser and download cache"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["Downloaded script executed"]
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
| Search lure → archive | Observed | Use browser history and file evidence. [S02](#s02) |
| User script → scheduled task | Observed in variant | Verify task action, principal and registration time. [S01](#s01) |
| Second stage → organizational data | Conditional | A loader finding does not identify the follow-on payload or its operator. |

**IOCs.** Mandiant’s GOOTLOADER.POWERSHELL detection research identifies sample MD5 `2567a2bca964504709820de7052d3486`. Treat this legacy digest as a search pivot and compute a stronger digest on recovered bytes. [S01](#s01)

**IOAs.** Script-host execution of a user-profile script followed by task activity and unusual egress. Legitimate scripts in the same paths can resemble individual steps.

**Credential dependencies.** Identify the account that launched the script and the task principal. Test suspected privilege changes through endpoint and identity records rather than inferring elevation from persistence.

```mermaid
flowchart TD
    node_1["Downloaded script executed"]
    node_2["Task or user profile"]
    node_3["Secondary payload"]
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

- [ ] Preserve browser and archive evidence, scheduled task XML and raw process/network events.
- [ ] Isolate confirmed execution hosts, disable the verified unauthorized task and scope the recovered payload.
- [ ] Review other devices retrieving the exact URL or digest, including secondary scripts with different names.
- [ ] Reset verified exposed credentials and confirm trusted logon after cleanup.

> [!CAUTION]
> A compromised website can contain legitimate pages. Retain the exact incident URL and time for scoping.

```mermaid
flowchart TD
    node_1["Isolate confirmed execution host"]
    node_2["Preserve original evidence"]
    node_3["Disable task and protect exposed sessions"]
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
| Where did it originate? | Browser history, proxy and file origin | Archive extraction can lose source metadata. |
| What persisted? | Task Scheduler history and task principal/action | Task registration may occur without schtasks.exe. |
| What followed? | Script lineage, network, registry and EDR | Behavior varies between loader generations. |

> [!WARNING]
> Registry or memory-resident secondary stages can leave little conventional file evidence.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Start with Windows endpoints used by departments represented in the lure, then widen by exact URL, archive digest and secondary script.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Inventory eligible Windows endpoints

Identify the population for the GOOTLOADER case and assign a verification owner to each candidate.

**Platform and required data** · Microsoft Defender XDR · `DeviceInfo` [S03](#s03)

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

Escalate a temporally linked script launch, unauthorized task and novel network peer.

### H02 · Find user-profile JavaScript execution

Locate execution evidence for the GOOTLOADER case and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName in~ ("wscript.exe","cscript.exe") and ProcessCommandLine contains ".js" and (ProcessCommandLine contains "Downloads" or ProcessCommandLine contains "AppData")
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Resolve actual script path and source archive, then check task history. |
| False positives and baseline | Start with one unapproved script from Downloads. User automation can legitimately live under AppData. |
| Detection limits | Renamed scripts, alternative interpreters and missing command lines are omitted. |
| ATT&CK | T1059.007 · JavaScript |

### H03 · Find documented file artifacts

Test the artifact evidence associated with the GOOTLOADER case.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(7d)
| where MD5 =~ "2567a2bca964504709820de7052d3486"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, ActionType, InitiatingProcessFileName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Exact MD5 matches a historical documented sample; verify with independent file evidence. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | One verified digest warrants review. Security scans, caches and quarantined files can generate events. |
| Detection limits | Filename-only hits are weak. Missing hashes, renamed samples or retention gaps can obscure results. |
| ATT&CK | T1105 · Ingress Tool Transfer |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by business unit, browser, script publisher and device role. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for script hosts

Prioritize unfamiliar endpoints reached by script hosts in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let e = DeviceNetworkEvents
| where Timestamp >= ago(30d) and (InitiatingProcessFileName in~ ("wscript.exe","cscript.exe","powershell.exe")) and isnotempty(RemoteIP)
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
| Investigation and triage | Identify the initiating script, DNS and time relative to the task registration. |
| False positives and baseline | Management scripts often reach external services; prefer unfamiliar peers after a proven lure. |
| Detection limits | A destination can be shared or already known. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Review scheduled-task administration

Find task administration referencing a script in the suspected case.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName =~ "schtasks.exe" and (ProcessCommandLine contains ".js" or ProcessCommandLine contains "wscript")
| project Timestamp, DeviceId, FileName, FolderPath, AccountName, ProcessCommandLine, InitiatingProcessFileName, ProcessIntegrityLevel, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Inspect native task definition and history for creation, action and principal. |
| False positives and baseline | A single unapproved task merits review. Authorized logon scripts are common. |
| Detection limits | API-based task creation is invisible to this command-line filter. |
| ATT&CK | T1053.005 · Scheduled Task |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Trace only actual users or tokens available after script execution.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during the GOOTLOADER case.

**Platform and required data** · Microsoft Sentinel · `SigninLogs` [S07](#s07)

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

**Platform and required data** · Microsoft Defender XDR · `DeviceLogonEvents` [S08](#s08)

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

Correlate task and browser timestamps with resource-side audit before classifying information as disclosed.

### H08 · Scope the original lure across the fleet

Identify other devices that received a file from the exact captured download URL.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let source = "REPLACE_WITH_VERIFIED_DOWNLOAD_URL";
DeviceFileEvents | where Timestamp >= ago(30d) and FileOriginUrl == source
| summarize First=min(Timestamp), Last=max(Timestamp), Names=make_set(FileName, 8), Digests=make_set(SHA1, 8) by DeviceId, DeviceName
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Selects an exact URL and groups candidate downloads by device. |
| Investigation and triage | Inspect affected users and correlate follow-on script execution independently. |
| False positives and baseline | Start with one exact match. Threat-intelligence validation or security research can download the same file. |
| Detection limits | URL parameters and compromised sites can change. Missing origin metadata bypasses this hunt. |
| ATT&CK | T1189 · Drive-by Compromise |

### H09 · Check downstream access in connected cloud services

Determine which cloud resources an independently identified case user accessed during the GOOTLOADER case.

**Platform and required data** · Microsoft Defender XDR · `CloudAppEvents` [S09](#s09)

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

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let cutoff = datetime(null); // Replace null with the actual UTC containment time.
DeviceProcessEvents | where DeviceId == device and isnotnull(cutoff)
| where Timestamp between (cutoff .. (cutoff+72h))
| where FileName in~ ("wscript.exe","cscript.exe") and ProcessCommandLine contains ".js" and (ProcessCommandLine contains "Downloads" or ProcessCommandLine contains "AppData")
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | The null control time deliberately yields no matches until configured. Returns the same execution predicate within 72 hours after the actual control. |
| Investigation and triage | Compare the new event with the preserved original, clean build and approved recovery ticket. Escalate unexplained reuse. |
| False positives and baseline | Investigate one unexplained match. Confirm legitimate test or restoration activity. Extend monitoring through the next normal deployment or maintenance cycle. |
| Detection limits | Independent persistence, stolen sessions and telemetry interruption can outlast the original process. |
| ATT&CK | T1059.007 · JavaScript |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Hunt or investigation purpose |
|---|---|---|
| Execution | T1059.007 · JavaScript [S10](#s10) | Find user-profile JavaScript execution, Test for recurrence after containment |
| Command and Control | T1105 · Ingress Tool Transfer [S11](#s11) | Find documented file artifacts |
| Execution / Persistence | T1053.005 · Scheduled Task [S12](#s12) | Review scheduled-task administration |
| Initial Access / Persistence | T1078.004 · Cloud Accounts [S13](#s13) | Trace exposed identities into cloud applications, Check downstream access in connected cloud services |
| Lateral Movement | T1021 · Remote Services [S14](#s14) | Find new remote users and source addresses |
| Initial Access | T1189 · Drive-by Compromise [S15](#s15) | Scope the original lure across the fleet |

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
    node_1["Downloaded script executed"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Isolate confirmed execution host"]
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
> Preserve the original timestamp, immutable asset ID and evidence record behind downloaded script executed. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Remove verified tasks and secondary stages and review other devices sharing the artifact.
- [ ] Validate clean logon and execution controls and preserve source URL context.
- [ ] Record which secondary payloads and resource access were or were not evidenced.

**Open questions.** The visited search page, downstream payload and data impact cannot be derived solely from a loader-family alert.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [Mandiant · GOOTLOADER variants and incident response](https://cloud.google.com/blog/topics/threat-intelligence/tracking-evolution-gootloader-operations)

<a name="s02"></a>

**S02** · [Sophos · search-result lures and payload delivery](https://www.sophos.com/en-us/blog/gootloader-expands-its-payload-delivery-options)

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

**S08** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s09"></a>

**S09** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s10"></a>

**S10** · [MITRE ATT&CK · JavaScript](https://attack.mitre.org/techniques/T1059/007/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Scheduled Task](https://attack.mitre.org/techniques/T1053/005/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · Drive-by Compromise](https://attack.mitre.org/techniques/T1189/)
