# BazaCall · Callback phishing and BazaLoader delivery

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Link a reported call to a specific message, download and endpoint action. The lure could omit both attachments and links, leaving telephone and browser evidence central to the investigation. [S01](#s01) [S02](#s02)

**Priority population.** Users receiving unsolicited subscription notices and devices on which callers directed them to open files.

> [!IMPORTANT]
> Interview the user through a trusted channel. Preserve the message body and callback details even when email security marked it clean.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| Early February 2021 | Unit 42 traced public reporting of subscription-themed calls to this period. [S02](#s02) |
| 14 April 2021 | Unit 42 documented forensic artifacts from a specific Windows infection. [S02](#s02) |
| 29 July 2021 | Microsoft published observations of hands-on activity, data theft and ransomware in some cases. [S01](#s01) |

**Attribution and confidence.** BazaCall describes a delivery method. BazaLoader and downstream operators are separate entities; a subscription lure cannot identify a specific ransomware affiliate. [S01](#s01) [S02](#s02)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["Early February 2021 · Early reporting"]
    node_2["14 April 2021 · Sample evidence"]
    node_3["29 July 2021 · Follow-on findings"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

A message prompted a voice call outside mail-gateway visibility. A download obtained during that interaction crossed into the endpoint execution context. Later interactive access could involve additional identities and resources. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| Email and recipient population | Preserve raw message, delivery outcome, phone number and network message ID. |
| Phone/browser boundary | Correlate call time and browser history with user account and workstation. |
| Windows and resource access | Capture Office process children, new files, startup entries and cloud/file activity. |

```mermaid
flowchart TD
    node_1["Subscription-themed message"]
    node_2["Voice interaction"]
    node_3["Downloaded workbook"]
    node_4["User workstation"]
    node_5["Reachable business data"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** The documented chain involved Windows and desktop Excel. A campaign CVE or universal fixed Office build is unsupported. Check actual macro policy, file origin and user actions. [S01](#s01)

**Local assessment.** Classify each recipient as delivered, called, downloaded, executed or confirmed downstream compromise. Record unknown stages explicitly.

```mermaid
flowchart TD
    node_1["Email and recipient population"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["Verified callback and workbook"]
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
| Mail → call → download | Observed | Keep delivery and user intent distinct. [S01](#s01) [S02](#s02) |
| Workbook → loader | Observed in samples | Verify actual execution and original hash. [S02](#s02) |
| Operator access → exfiltration or ransomware | Observed in some cases | Establish each downstream action independently. [S01](#s01) |

**IOCs.** Unit 42’s 14 April workbook SHA-256 was `db53f42e13d2685bd34dbc5c79fad637c9344e72e210ca05504420874e98c2a6`. It identifies one downloaded workbook, not every email in the campaign. [S02](#s02)

**IOAs.** Unrecognized subscription notice, user-confirmed call, workbook download and unusual Office child or startup write. Do not require embedded links to match the lure.

**Credential dependencies.** Record credentials disclosed during the call and sessions available on the affected host. Treat later directory and cloud actions as separate evidence.

```mermaid
flowchart TD
    node_1["Verified callback and workbook"]
    node_2["User workstation"]
    node_3["Reachable business data"]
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

- [ ] Preserve original messages and call records, then obtain browser and download evidence with user consent and access controls.
- [ ] Scope recipients of the verified lure and isolate endpoints with confirmed script or loader execution.
- [ ] Remove unauthorized persistence, investigate payload and operator activity, and rotate exposed identities.
- [ ] Validate email controls and endpoint recovery, including normal Office behavior and trusted sign-in.

> [!CAUTION]
> Avoid calling a suspected campaign number to verify it. Use known business contact channels and preserved evidence.

```mermaid
flowchart TD
    node_1["Contain confirmed execution hosts"]
    node_2["Preserve original evidence"]
    node_3["Revoke exposed sessions"]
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
| Who received the message? | Mail delivery metadata and original body | Subject-only searches miss varied lures. |
| Who followed the caller? | User testimony, call detail and browser history | A personal mobile device may leave no corporate record. |
| What left the host? | File, workload and proxy audit | File access or connection alone cannot prove export. |

> [!WARNING]
> A clean URL-click history is expected in some cases because the first handoff occurred by telephone.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Inventory mail recipients separately from endpoints with actual downloads.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Inventory managed Windows coverage

Identify the population for the BazaCall investigation and assign a verification owner to each candidate.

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

Require corroboration beyond an Office process or a subscription-themed subject.

### H02 · Find suspicious Office child processes

Locate execution evidence for the BazaCall investigation and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where InitiatingProcessFileName =~ "excel.exe" and FileName in~ ("rundll32.exe","cmd.exe","powershell.exe","certutil.exe")
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Collect original workbook and correlate with a user-confirmed call. |
| False positives and baseline | Review one unexplained child; approved finance automation can start shells. |
| Detection limits | Indirect launch and different payloads may escape the filter. |
| ATT&CK | T1204.002 · Malicious File |

### H03 · Find documented file artifacts

Test the artifact evidence associated with the BazaCall investigation.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "db53f42e13d2685bd34dbc5c79fad637c9344e72e210ca05504420874e98c2a6"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, ActionType, InitiatingProcessFileName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Looks for the documented workbook in file telemetry. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | One verified digest warrants review. Security scans, caches and quarantined files can generate events. |
| Detection limits | Filename-only hits are weak. Missing hashes, renamed samples or retention gaps can obscure results. |
| ATT&CK | T1204.002 · Malicious File |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by recipient group, legitimate billing correspondents and Office automation. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for DLL launchers

Prioritize unfamiliar endpoints reached by DLL launchers in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let e = DeviceNetworkEvents
| where Timestamp >= ago(30d) and (InitiatingProcessFileName =~ "rundll32.exe") and isnotempty(RemoteIP)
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
| Investigation and triage | Inspect module and ancestry around Excel execution and source web history. |
| False positives and baseline | Compare support tools and common Windows configuration utilities. |
| Detection limits | Injection can attribute traffic to an otherwise normal process. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Inspect startup shortcut writes

Scope user-logon persistence on the case host.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceFileEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName endswith ".lnk" and FolderPath contains "Startup"
| project Timestamp, DeviceId, ActionType, FolderPath, FileName, InitiatingProcessFileName, SHA1, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Retrieve shortcut target and verify writer; review target at next logon. |
| False positives and baseline | Review each new unapproved target; application installers add benign shortcuts. |
| Detection limits | Other persistence methods and unobserved writes are omitted. |
| ATT&CK | T1547.001 · Registry Run Keys / Startup Folder |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Verify any user-reported disclosure and check subsequent credential use.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during the BazaCall investigation.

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

Focus the data investigation on the actual compromised identity and operator interval.

### H08 · Find recipients of a verified callback lure

Scope the exact observed subject and sender from an original message.

**Platform and required data** · Microsoft Defender XDR · `EmailEvents` [S09](#s09)

<details>
<summary>Show hunting query</summary>

```kusto
let sender = "replace@example.invalid";
let subject = "REPLACE_WITH_EXACT_SUBJECT";
EmailEvents | where Timestamp >= ago(14d) and SenderFromAddress =~ sender and Subject == subject
| project Timestamp, NetworkMessageId, RecipientEmailAddress, DeliveryAction, DeliveryLocation, UrlCount, AttachmentCount
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Mail delivery records enumerate recipients of that version of the lure. |
| Investigation and triage | Compare original bodies and phone numbers, then interview only those who received a matching message. |
| False positives and baseline | One matching delivered message warrants scoping; invoices or notices from a spoofed legitimate sender can resemble the lure. |
| Detection limits | Exact matching misses subject variations, impersonated senders and external forwarding. |
| ATT&CK | T1204.002 · Malicious File |

### H09 · Check downstream access in connected cloud services

Determine which cloud resources an independently identified case user accessed during the BazaCall investigation.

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

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let cutoff = datetime(null); // Replace null with the actual UTC containment time.
DeviceProcessEvents | where DeviceId == device and isnotnull(cutoff)
| where Timestamp between (cutoff .. (cutoff+72h))
| where InitiatingProcessFileName =~ "excel.exe" and FileName in~ ("rundll32.exe","cmd.exe","powershell.exe","certutil.exe")
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | The null control time deliberately yields no matches until configured. Returns the same execution predicate within 72 hours after the actual control. |
| Investigation and triage | Compare the new event with the preserved original, clean build and approved recovery ticket. Escalate unexplained reuse. |
| False positives and baseline | Investigate one unexplained match. Confirm legitimate test or restoration activity. Extend monitoring through the next normal deployment or maintenance cycle. |
| Detection limits | Independent persistence, stolen sessions and telemetry interruption can outlast the original process. |
| ATT&CK | T1204.002 · Malicious File |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Hunt or investigation purpose |
|---|---|---|
| Execution | T1204.002 · Malicious File [S11](#s11) | Find suspicious Office child processes, Find documented file artifacts, Find recipients of a verified callback lure, Test for recurrence after containment |
| Persistence / Privilege Escalation | T1547.001 · Registry Run Keys / Startup Folder [S12](#s12) | Inspect startup shortcut writes |
| Initial Access / Persistence | T1078.004 · Cloud Accounts [S13](#s13) | Trace exposed identities into cloud applications, Check downstream access in connected cloud services |
| Lateral Movement | T1021 · Remote Services [S14](#s14) | Find new remote users and source addresses |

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
    node_1["Verified callback and workbook"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Contain confirmed execution hosts"]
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
> Preserve the original timestamp, immutable asset ID and evidence record behind verified callback and workbook. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Reconcile each confirmed lure recipient and identify any unobserved call stage.
- [ ] Remove loader and persistence and establish whether subsequent operators accessed data.
- [ ] Confirm credential remediation and review for unexplained post-recovery activity.

**Open questions.** Call content, off-device actions and data transfer can be unknown without testimony, retained messages and independent resource audit.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [Microsoft · call-center tracing and downstream incident response](https://www.microsoft.com/en-us/security/blog/2021/07/29/bazacall-phony-call-centers-lead-to-exfiltration-and-ransomware/)

<a name="s02"></a>

**S02** · [Unit 42 · dated campaign samples and host forensics](https://unit42.paloaltonetworks.com/bazarloader-malware/)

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

**S09** · [Microsoft Learn · EmailEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailevents-table)

<a name="s10"></a>

**S10** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Malicious File](https://attack.mitre.org/techniques/T1204/002/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Registry Run Keys / Startup Folder](https://attack.mitre.org/techniques/T1547/001/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)
