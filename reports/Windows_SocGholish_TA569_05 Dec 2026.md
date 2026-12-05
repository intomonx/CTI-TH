# SocGholish · Fake browser updates from compromised websites

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Determine whether the organization is an affected website publisher, an exposed visitor, or both. Each has different evidence and recovery responsibilities. [S01](#s01) [S02](#s02) [S03](#s03)

**Priority population.** Users who downloaded a purported browser update and website owners whose scripts or third-party content delivered it.

> [!IMPORTANT]
> Browsers normally update through an approved channel. Preserve the actual referring page and downloaded script to distinguish a fake prompt from routine updater traffic.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| 2018 | Proofpoint reported that the malware had been observed as early as 2018. [S01](#s01) |
| November 2022 | Proofpoint described the website injection and fake-update delivery chain. [S01](#s01) |
| 2025 observations | Red Canary reported both direct JavaScript delivery and ZIP-wrapped scripts. [S02](#s02) |

**Attribution and confidence.** Proofpoint attributes the reported SocGholish activity to TA569. An injected site can itself be a victim, and a local fake-update lure can belong to a different malware family. [S01](#s01)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["2018 · Early tracking"]
    node_2["November 2022 · Campaign analysis"]
    node_3["2025 observations · Delivery variation"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

A compromised site or shared script provider delivered content into a trusted browsing session. The fake prompt crossed from a browser display to a downloaded file and user-context execution. Publisher access and visitor access occupy different trust domains. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| Web property or upstream script | Preserve deployed content, build history, CDN and author accounts. |
| Browser and user downloads | Recover exact referring URL, origin, digest and account. |
| Endpoint user context | Review scripts, child processes and the privileges actually available. |

```mermaid
flowchart TD
    node_1["Compromised web content"]
    node_2["Visitor browser"]
    node_3["User executes fake update"]
    node_4["Endpoint session"]
    node_5["Downstream payload"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** No browser version range or unique CVE defines this campaign. Windows script execution, download paths and publisher integrity determine the relevant scope. [S01](#s01) [S02](#s02)

**Local assessment.** For a publisher, enumerate pages and partners that loaded the altered component during its exposure. For visitors, separate page views, downloads, script starts and secondary activity.

```mermaid
flowchart TD
    node_1["Web property or upstream script"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["Fake-update script provenance"]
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
| Web content → fake update | Observed | Inspect affected content at the incident timestamp. [S01](#s01) |
| Downloaded script → initial access | Observed | Correlate browser and script-host evidence. [S02](#s02) |
| Publisher account → visitor data | Conditional | Reachable pages and visitor counts do not establish infection. |

**IOCs.** Preserve the exact compromised page, referring script URL, downloaded filename and digest from the case. Red Canary reports variable packaging; an “update” filename is a behavioral lead, not an actor-exclusive IOC. [S02](#s02)

**IOAs.** Browser-origin script with update-themed naming, local interpreter execution and unexpected outbound activity. Publisher-side IOAs include an unapproved script change or unexpected CMS administrator.

**Credential dependencies.** Separate website author, deployment/CDN accounts and visitor sessions. A publisher compromise alone does not imply theft of visitor credentials.

```mermaid
flowchart TD
    node_1["Fake-update script provenance"]
    node_2["Endpoint session"]
    node_3["Downstream payload"]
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

- [ ] Preserve web content and deployment history before removing an injected component; for a third-party property preserve URL and evidence for its owner.
- [ ] Quarantine the confirmed file and isolate endpoints with script execution. Scope other recipients of the same object or referrer.
- [ ] For an owned site, restore trusted content and revoke compromised CMS, deployment and CDN credentials. Invalidate affected cache entries.
- [ ] Validate the clean page and legitimate browser updates, then review downstream execution and accounts.

> [!CAUTION]
> Do not equate every visit to an affected site with compromise. Delivery can vary by visitor and time.

```mermaid
flowchart TD
    node_1["Contain site or affected visitor"]
    node_2["Preserve original evidence"]
    node_3["Restore publisher and identity trust"]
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
| When was the page altered? | CMS/deployment history, CDN and integrity records | Cached copies can persist after an origin rollback. |
| What did the visitor receive? | Browser history, proxy, download metadata | Ordinary site access can look identical in DNS. |
| What ran? | Process and network telemetry | Direct and archive-based delivery leave different artifacts. |

> [!WARNING]
> A point-in-time clean website or a missed archive hunt cannot clear earlier visitors.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Identify managed Windows endpoints and owned web properties; build separate denominators for visitors and publishers.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Inventory Windows browsing endpoints

Identify the population for a SocGholish fake-update incident and assign a verification owner to each candidate.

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

Escalate a verified script execution tied to an unauthorized download and captured origin.

### H02 · Find update-themed JavaScript starts

Locate execution evidence for a SocGholish fake-update incident and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName in~ ("wscript.exe","cscript.exe") and ProcessCommandLine contains ".js" and ProcessCommandLine contains "update"
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Recover script and origin, including any enclosing ZIP; verify the corporate browser update mechanism. |
| False positives and baseline | Investigate one unexpected user-origin script; approved software update automation can match. |
| Detection limits | Renamed files and other interpreters evade this filter. |
| ATT&CK | T1059.007 · JavaScript |

### H03 · Inspect update-themed browser downloads

Test the artifact evidence associated with a SocGholish fake-update incident.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(7d)
| where (FileName endswith ".js" or FileName endswith ".zip") and FileName contains "update" and isnotempty(FileOriginUrl)
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, FileOriginUrl, FileOriginReferrerUrl, SHA1, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Finds downloaded objects with usable origin metadata for provenance review. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | Benign updater scripts and vendor archives also match. Prioritize unexpected origins and executable content. |
| Detection limits | Nonmatching names and missing browser metadata are omitted. |
| ATT&CK | T1189 · Drive-by Compromise |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by browser, approved update provider and publishing workflow. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for Windows script hosts

Prioritize unfamiliar endpoints reached by Windows script hosts in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let e = DeviceNetworkEvents
| where Timestamp >= ago(30d) and (InitiatingProcessFileName in~ ("wscript.exe","cscript.exe")) and isnotempty(RemoteIP)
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
| Investigation and triage | Confirm whether initiating script came from the implicated browser session. |
| False positives and baseline | Compare normal enterprise scripts and proxy endpoints. |
| Detection limits | A second stage may be hosted by a different process. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Inspect script-host children

Identify secondary work launched after the fake update.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where InitiatingProcessFileName in~ ("wscript.exe","cscript.exe")
| project Timestamp, DeviceId, FileName, FolderPath, AccountName, ProcessCommandLine, InitiatingProcessFileName, ProcessIntegrityLevel, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Compare child hash, user and purpose with the recovered script. |
| False positives and baseline | Logon scripts are common. Escalate unauthorized processes and unusual destinations. |
| Detection limits | In-process execution and missing script content limit attribution. |
| ATT&CK | T1105 · Ingress Tool Transfer |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Review cloud identities only where execution or site administration plausibly exposed the user.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during a SocGholish fake-update incident.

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

Track secondary payloads and review the affected publication distribution separately.

### H08 · Identify other downloads via the same referrer

Scope additional managed endpoints using the exact verified referring URL.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let referrer = "REPLACE_WITH_CAPTURED_REFERRER_URL";
DeviceFileEvents | where Timestamp >= ago(30d) and FileOriginReferrerUrl == referrer
| project Timestamp, DeviceId, DeviceName, FileName, FileOriginUrl, SHA1, ActionType, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Links asset-level downloads to the same captured referrer. |
| Investigation and triage | Group confirmed malicious digests separately from other site content; check for subsequent execution. |
| False positives and baseline | Review every candidate in the exposure window; legitimate files may have the same referrer. |
| Detection limits | Redirects, browser privacy settings and changed query strings cause misses. |
| ATT&CK | T1189 · Drive-by Compromise |

### H09 · Check downstream access in connected cloud services

Determine which cloud resources an independently identified case user accessed during a SocGholish fake-update incident.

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
| where FileName in~ ("wscript.exe","cscript.exe") and ProcessCommandLine contains ".js" and ProcessCommandLine contains "update"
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
| Execution | T1059.007 · JavaScript [S11](#s11) | Find update-themed JavaScript starts, Test for recurrence after containment |
| Initial Access | T1189 · Drive-by Compromise [S12](#s12) | Inspect update-themed browser downloads, Identify other downloads via the same referrer |
| Command and Control | T1105 · Ingress Tool Transfer [S13](#s13) | Inspect script-host children |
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
    node_1["Fake-update script provenance"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Contain site or affected visitor"]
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
> Preserve the original timestamp, immutable asset ID and evidence record behind fake-update script provenance. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Remove verified injection and clear affected caches or document third-party handoff.
- [ ] Reconcile exposed visitors, known executions and any downstream malware.
- [ ] Validate publishing identities and monitor for reappearance of the original unauthorized content.

**Open questions.** Per-visitor content delivery, unmanaged browsing and missing historical CDN data can prevent a definitive infection count.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [Proofpoint · SocGholish delivery and TA569 attribution](https://www.proofpoint.com/us/blog/threat-insight/part-1-socgholish-very-real-threat-very-fake-update)

<a name="s02"></a>

**S02** · [Red Canary · observed delivery changes and detection research](https://redcanary.com/threat-detection-report/threats/socgholish/)

<a name="s03"></a>

**S03** · [CERT-In Cyber Swachhta Kendra · victim and publisher guidance](https://www.csk.gov.in/alerts/SocGholish-dropper.html)

<a name="s04"></a>

**S04** · [Microsoft Learn · DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · DeviceFileEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table)

<a name="s07"></a>

**S07** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s08"></a>

**S08** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s09"></a>

**S09** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s10"></a>

**S10** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · JavaScript](https://attack.mitre.org/techniques/T1059/007/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Drive-by Compromise](https://attack.mitre.org/techniques/T1189/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)
