# Bad Rabbit · Fake Flash installer and network encryption incident

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Contain the initial host and determine whether credential reuse and SMB access exposed other systems to encryption. Availability impact requires verification on each affected service. [S01](#s01) [S02](#s02)

**Priority population.** Windows hosts reached by the malicious installer, neighboring shares and infrastructure with shared privileged credentials.

> [!IMPORTANT]
> A file associated with an encryption product can have legitimate uses. Correlate with verified malicious installer or DLL evidence and observed unauthorized changes.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| 24 October 2017 | Responders documented the outbreak and incidents involving media and transportation organizations. [S02](#s02) [S03](#s03) |
| 25 October 2017 | CERT-In published its alert and indicators. [S01](#s01) |
| 27 October 2017 | HCCIC issued a situational report summarizing disruption and affected organizations. [S03](#s03) |

**Attribution and confidence.** The contemporary HCCIC report described unknown actors. Technical similarities to other destructive malware are insufficient for local operator attribution. [S01](#s01) [S03](#s03)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["24 October 2017 · Outbreak"]
    node_2["25 October 2017 · Defensive guidance"]
    node_3["27 October 2017 · Impact reporting"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

Visitors received a fake Flash update from compromised sites. Execution on Windows could lead to credential exposure, lateral SMB activity and encryption. The original installer, peer-to-peer spread and disk state are separate forensic boundaries. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| Windows execution host | Preserve original installer, file events, task metadata and logon history. |
| SMB peers and shares | Collect destination-side authentication and file service audit. |
| Recovery infrastructure | Verify backup independence and test representative restores. |

```mermaid
flowchart TD
    node_1["Compromised website"]
    node_2["Fake update approval"]
    node_3["Windows host"]
    node_4["SMB-reachable peers"]
    node_5["Encrypted local data"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** There is no single vulnerable Flash release defining this incident. The lure impersonated an update. Determine Windows patch posture, SMB reachability, administrator reuse and actual execution history. [S01](#s01) [S02](#s02)

**Local assessment.** Record first known affected device, next-hop credentials and each destination outcome. Identify backups reachable with the same identity.

```mermaid
flowchart TD
    node_1["Windows execution host"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["Verified Bad Rabbit artifact"]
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
| Website → installer | Observed | Inspect archived web and endpoint records. [S01](#s01) |
| Windows host → neighboring machines | Observed | Identify actual source account and target. [S02](#s02) |
| Encryption → service outage | Observed in reported incidents | Test business transactions and ensure data recovery. [S03](#s03) |

**IOCs.** CERT-In lists fake installer SHA-256 `630325cac09ac3fab908f903e3b00d0dadd5fdaa0875ed8496fcbb97a558d0da` and malicious DLL SHA-256 `579FD8A0385482FB4C789561A30B09F25671E86422F40EF5CCA2036B28F99648`. Its historic download host was `1dnscontrol[.]com`. [S01](#s01)

**IOAs.** An unusual Flash-named installer followed by verified DLL creation, task changes and a burst of access to new SMB peers. Individual Windows and disk-encryption components can be legitimate.

**Credential dependencies.** Assess privileged accounts logged on to infected hosts, local administrator password reuse and service identities accessing shares. Rotate from a clean administrative workstation.

```mermaid
flowchart TD
    node_1["Verified Bad Rabbit artifact"]
    node_2["SMB-reachable peers"]
    node_3["Encrypted local data"]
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

- [ ] Isolate confirmed execution hosts and restrict unnecessary cross-segment SMB while preserving critical recovery access.
- [ ] Preserve malicious samples, task definitions and destination-side logon evidence. Investigate all hosts seen as remote peers.
- [ ] Validate surviving offline backups independently, rebuild compromised endpoints, and rotate exposed credentials in service dependency order.
- [ ] Test restored applications and ensure previously infected devices cannot reintroduce the payload.

> [!CAUTION]
> Keep the recovery environment isolated from still-compromised administration. Validate backups before reconnecting restored systems.

```mermaid
flowchart TD
    node_1["Isolate affected network segment"]
    node_2["Preserve original evidence"]
    node_3["Restore trusted identity and backup access"]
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
| Where did the user obtain the file? | Browser/proxy, file digest and execution record | A visit to a legitimate compromised site does not prove download. |
| Which peers were contacted? | SMB telemetry and destination authentication | Connection attempts are not confirmed lateral compromise. |
| Which data was damaged? | File-server audit, storage snapshots and restore verification | Low-level disk encryption can be missing from file-event counts. |

> [!WARNING]
> A host that stopped reporting may have lost power, network, bootability or sensor health. Verify service and disk state independently.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Reconcile impacted network segments, backup servers and unmonitored legacy hosts.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Inventory Windows endpoints and recovery scope

Identify the population for the Bad Rabbit outbreak and assign a verification owner to each candidate.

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

Use exact artifact evidence to prioritize containment and verified peer relationships to expand scope.

### H02 · Identify execution of the historical installer

Locate execution evidence for the Bad Rabbit outbreak and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "630325cac09ac3fab908f903e3b00d0dadd5fdaa0875ed8496fcbb97a558d0da" or FileName =~ "install_flash_player.exe"
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Verify the full digest, parent, user and download source. |
| False positives and baseline | Escalate one exact match; archived legitimate Flash installers can share the filename. |
| Detection limits | The name branch is low specificity and later spread may bypass the installer. |
| ATT&CK | T1204.002 · Malicious File |

### H03 · Find documented file artifacts

Test the artifact evidence associated with the Bad Rabbit outbreak.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "579FD8A0385482FB4C789561A30B09F25671E86422F40EF5CCA2036B28F99648" or FileName =~ "infpub.dat"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, ActionType, InitiatingProcessFileName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Tests the historical DLL and a name-only alternative for retained events. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | One verified digest warrants review. Security scans, caches and quarantined files can generate events. |
| Detection limits | Filename-only hits are weak. Missing hashes, renamed samples or retention gaps can obscure results. |
| ATT&CK | T1486 · Data Encrypted for Impact |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by host role, allowed SMB peers and backup traffic. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for SMB connections

Prioritize unfamiliar endpoints reached by SMB connections in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let e = DeviceNetworkEvents
| where Timestamp >= ago(30d) and (RemotePort == 445) and isnotempty(RemoteIP)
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
| Investigation and triage | Check source, direction, connection outcome and authentication on unfamiliar peers. |
| False positives and baseline | Peer novelty near a verified infection merits urgent review. File migrations and backups also create many new peers. |
| Detection limits | SMB is widespread. Traffic on port 445 does not establish propagation. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Review named scheduled-task references

Identify task administration referencing the advisory’s reported task names.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName =~ "schtasks.exe" and ProcessCommandLine has_any ("rhaegal","drogon","viserion_")
| project Timestamp, DeviceId, FileName, FolderPath, AccountName, ProcessCommandLine, InitiatingProcessFileName, ProcessIntegrityLevel, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Recover the task XML, principal and action, then compare with the known compromised interval. |
| False positives and baseline | One unexpected matching task is reviewable; investigation tools can query the same names. |
| Detection limits | Other task-registration paths and renamed tasks can be missed. |
| ATT&CK | T1053.005 · Scheduled Task |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Investigate hybrid/cloud access only where the on-host credentials could actually reach the cloud.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during the Bad Rabbit outbreak.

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

Distinguish affected data, encrypted-but-recoverable data and missing copies. No external disclosure follows automatically from encryption.

### H08 · Scope remote share activity on the case asset

Check whether verified access during the Bad Rabbit outbreak extended to shared files or neighboring systems.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceFileEvents
| where Timestamp >= ago(7d) and DeviceId == device and isnotempty(ShareName)
| project Timestamp, ActionType, DeviceName, FolderPath, FileName, ShareName, RequestSourceIP, RequestAccountDomain, RequestAccountName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns file events that contain share context on the investigated device. |
| Investigation and triage | Use source IP and account to identify the peer. Compare operation and object with server-side audit and approved automation. |
| False positives and baseline | Review one unexplained write or rename in the case interval. Backups and deployments can touch many shares. |
| Detection limits | Some reads never generate endpoint file events. The result cannot establish external transfer. |
| ATT&CK | T1021.002 · SMB/Windows Admin Shares |

### H09 · Measure local file-change bursts

Estimate when ordinary file operations changed on a confirmed case system.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceFileEvents | where Timestamp >= ago(7d) and DeviceId == device
| where ActionType in ("FileModified","FileRenamed")
| summarize Events=count(), Paths=dcount(FolderPath), Names=dcount(FileName) by bin(Timestamp, 10m), InitiatingProcessFileName
| order by Events desc
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Counts recorded modifications and renames in ten-minute intervals. |
| Investigation and triage | Correlate with backup agents, storage audit and actual recoverability. Preserve high-activity intervals for review. |
| False positives and baseline | Compare with prior maintenance and backup windows; start with the host’s busiest unexplained intervals. |
| Detection limits | Disk-level encryption can produce little visible file activity, and event counts are not damaged-file totals. |
| ATT&CK | T1486 · Data Encrypted for Impact |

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
| where SHA256 =~ "630325cac09ac3fab908f903e3b00d0dadd5fdaa0875ed8496fcbb97a558d0da" or FileName =~ "install_flash_player.exe"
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
| Execution | T1204.002 · Malicious File [S10](#s10) | Identify execution of the historical installer, Test for recurrence after containment |
| Impact | T1486 · Data Encrypted for Impact [S11](#s11) | Find documented file artifacts, Measure local file-change bursts |
| Execution / Persistence | T1053.005 · Scheduled Task [S12](#s12) | Review named scheduled-task references |
| Initial Access / Persistence | T1078.004 · Cloud Accounts [S13](#s13) | Trace exposed identities into cloud applications |
| Lateral Movement | T1021 · Remote Services [S14](#s14) | Find new remote users and source addresses |
| Lateral Movement | T1021.002 · SMB/Windows Admin Shares [S15](#s15) | Scope remote share activity on the case asset |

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
    node_1["Verified Bad Rabbit artifact"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Isolate affected network segment"]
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
> Preserve the original timestamp, immutable asset ID and evidence record behind verified bad rabbit artifact. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Identify infection sources, lateral peers and administrative dependencies.
- [ ] Validate clean boot, restore representative files and prove service availability.
- [ ] Rotate confirmed exposed identities, remove unauthorized tasks and reopen on artifact recurrence.

**Open questions.** Historical infection routes, surviving key material, exact data loss and operator identity cannot be determined from a filename or ransom note.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [CERT-In Cyber Swachhta Kendra · Bad Rabbit, artifacts and tasks](https://www.csk.gov.in/alerts/BadRabbitRansomware.html)

<a name="s02"></a>

**S02** · [BI.ZONE · October outbreak investigation](https://bi.zone/eng/news/bad-rabbit-ransomware/)

<a name="s03"></a>

**S03** · [HCCIC · 27 October situational report](https://content.govdelivery.com/attachments/USDHSCIKR/2017/10/27/file_attachments/903664/HCCIC_BadRabbit_102717.pdf#page=1)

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

**S10** · [MITRE ATT&CK · Malicious File](https://attack.mitre.org/techniques/T1204/002/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Data Encrypted for Impact](https://attack.mitre.org/techniques/T1486/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Scheduled Task](https://attack.mitre.org/techniques/T1053/005/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · SMB/Windows Admin Shares](https://attack.mitre.org/techniques/T1021/002/)
