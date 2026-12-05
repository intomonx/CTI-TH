# SUNBURST · SolarWinds Orion build compromise

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Determine which Orion build ran and what its management identity could reach. CISA distinguished backdoored, tampered and unaffected files within neighboring release lines. [S01](#s01)

**Priority population.** Orion application servers, pollers, stored monitoring credentials and systems administered through those identities.

> [!IMPORTANT]
> A downstream follow-on intrusion requires evidence beyond the presence of an affected update. Preserve DNS history and authentication records from outside the Orion server.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| March–June 2020 | SolarWinds identified the relevant update distribution period. [S02](#s02) |
| December 2020 | CISA published its investigation and build matrix. [S01](#s01) |
| 15 April 2021 | US authorities announced formal attribution. [S03](#s03) |

**Attribution and confidence.** The US government attributed the campaign to Russia’s Foreign Intelligence Service. That attribution applies to the investigated campaign; historic Orion deployment alone does not identify an intruder. [S03](#s03)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["March–June 2020 · Updates distributed"]
    node_2["December 2020 · Incident response"]
    node_3["15 April 2021 · Government attribution"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

A compromised build process placed malicious code in the compiled Orion component. Customers received it through trusted updates. Monitoring servers are valuable forensic pivots because their service identities and network paths often span administrative zones. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| Orion servers and pollers | Record node role, file version, original module digest and service accounts. |
| DNS and egress boundary | Preserve resolver and proxy records with original time and source host. |
| Monitored systems | Identify privilege, jump paths and actual logon evidence for each credential. |

```mermaid
flowchart TD
    node_1["Supplier build system"]
    node_2["Trusted software update"]
    node_3["Orion service context"]
    node_4["Monitored infrastructure"]
    node_5["Privileged identity systems"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** CISA marks 2019.4 HF5, 2020.2 RC1/RC2, and the listed 2020.2/2020.2 HF1 component as backdoored. It marks the 2019.4 base as tampered without the backdoor. Use exact component hash and file version from Table 1. [S01](#s01)

**Local assessment.** Reconstruct what ran at incident time from backups, software deployment logs and historic EDR. A current upgrade can erase version visibility.

```mermaid
flowchart TD
    node_1["Orion servers and pollers"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["Backdoored Orion module"]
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
| Build compromise → customer server | Observed | Compare precise component with CISA Table 1. [S01](#s01) |
| Server → callback | Observed in campaign | Link historical DNS and process records. [S01](#s01) |
| Management account → other zones | Conditional | Confirm destination logon and subsequent operation. |

**IOCs.** 2019.4 HF5 component SHA-256 `32519b85c0b422e4656de6e6c41878e95fd95026267daab4215ee59c107d6c77`; historical callback domain `avsvmcloud[.]com`. Other affected builds have different hashes. [S01](#s01)

**IOAs.** A backdoored module load, correlated callback and an unusual subsequent privileged session. DNS-only hits may reflect research or sinkhole traffic.

**Credential dependencies.** Inventory monitoring accounts, polling secrets and any cloud or directory administration performed on the server. Rotate in dependency order.

```mermaid
flowchart TD
    node_1["Backdoored Orion module"]
    node_2["Monitored infrastructure"]
    node_3["Privileged identity systems"]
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

- [ ] Preserve Orion server state, deployment history, DNS evidence and known-good management access.
- [ ] Isolate implicated servers and independently investigate management credentials and trusted peers.
- [ ] Restore from a validated clean build; coordinate service-account replacement with monitoring owners.
- [ ] Verify healthy polling and review connected identity infrastructure for continuing access.

> [!CAUTION]
> Removing Orion can interrupt monitoring of other systems. Establish independent telemetry during containment.

```mermaid
flowchart TD
    node_1["Isolate affected Orion service"]
    node_2["Preserve original evidence"]
    node_3["Replace exposed polling credentials"]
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
| Which component ran? | Historic file/module records and backups | Current version omits the exposure interval. |
| Was a callback observed? | DNS, endpoint egress and proxy | Resolver forwarding can hide the original host. |
| Were managed systems accessed? | Target-side logons, changes and audit | Normal polling creates frequent background traffic. |

> [!WARNING]
> A monitoring outage can remove a major source of incident evidence. Record which sensors remain independent.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Enumerate all Orion roles and dormant VM images.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Inventory Orion products

Identify the population for the Orion build compromise and assign a verification owner to each candidate.

**Platform and required data** · Microsoft Defender XDR · `DeviceTvmSoftwareInventory` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceTvmSoftwareInventory
| where SoftwareVendor contains "solarwinds" and SoftwareName contains "orion"
| project DeviceId, DeviceName, OSPlatform, SoftwareVendor, SoftwareName, SoftwareVersion
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns observed installed software matching the scoped predicate. |
| Investigation and triage | Reconcile returned IDs with CMDB, native product inventory and the incident owner. Establish whether the asset was in scope at the earliest confirmed activity. |
| False positives and baseline | Review one matching installation; verify revisions in the vendor inventory. Genuine current installations may match broad names. |
| Detection limits | Silent packages, unmonitored assets and previous installations may be absent. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |


<a name="sec-09"></a>

## 9. Detection Engineering

Prioritize component hash and dated egress over process name.

### H02 · Identify Orion business-layer processes

Locate execution evidence for the Orion build compromise and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName startswith "SolarWinds.BusinessLayerHost"
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Compare file version, exact installation path and load records. |
| False positives and baseline | Expected on legitimate Orion servers. Review unknown hosts and affected releases. |
| Detection limits | The host process can be legitimate with a compromised module. |
| ATT&CK | T1195.002 · Compromise Software Supply Chain |

### H03 · Locate a backdoored Orion module load

Test the artifact evidence associated with the Orion build compromise.

**Platform and required data** · Microsoft Defender XDR · `DeviceImageLoadEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceImageLoadEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "32519b85c0b422e4656de6e6c41878e95fd95026267daab4215ee59c107d6c77"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA256, InitiatingProcessFileName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Detects a CISA-listed backdoored module at load time. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | Review one exact match, accounting for quarantined research environments. |
| Detection limits | This hunt covers one affected build only. |
| ATT&CK | T1195.002 · Compromise Software Supply Chain |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by poller function, network zone and service identity. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for Orion services

Prioritize unfamiliar endpoints reached by Orion services in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let e = DeviceNetworkEvents
| where Timestamp >= ago(30d) and (InitiatingProcessFileName startswith "SolarWinds.BusinessLayerHost") and isnotempty(RemoteIP)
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
| Investigation and triage | Resolve destination against approved monitoring endpoints, DNS and proxy records. |
| False positives and baseline | Newly onboarded managed hosts generate expected peers. |
| Detection limits | DNS-only callbacks may be absent. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Review descendants of Orion services

Identify administrative or unexpected processes launched in the management context.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where InitiatingProcessFileName startswith "SolarWinds.BusinessLayerHost"
| project Timestamp, DeviceId, FileName, FolderPath, AccountName, ProcessCommandLine, InitiatingProcessFileName, ProcessIntegrityLevel, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Validate command, maintenance request and account privileges. |
| False positives and baseline | Scheduled scripts can be legitimate; inspect unusual peer, time and owner. |
| Detection limits | Indirect or in-process activity is missed. |
| ATT&CK | T1078 · Valid Accounts |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Separate configured polling privilege from observed activity.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during the Orion build compromise.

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

Review target-side access for each exposed monitoring account.

### H08 · Find historical callback-domain observations

Recover host-level evidence of communication with the published domain.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceNetworkEvents
| where Timestamp >= ago(30d)
| where RemoteUrl =~ "avsvmcloud.com" or RemoteUrl endswith ".avsvmcloud.com"
| project Timestamp, DeviceId, DeviceName, RemoteUrl, RemoteIP, ActionType, InitiatingProcessFileName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Uses an exact DNS label boundary and includes the bare domain. |
| Investigation and triage | Use the 2020 archive for historical scoping; compare DNS, process and sinkhole dates. |
| False positives and baseline | Review one relevant event. Threat research, scans and sinkhole activity can be benign. |
| Detection limits | RemoteUrl may contain full URLs or be empty. Domain contact alone does not prove second-stage access. |
| ATT&CK | T1071.001 · Web Protocols |

### H09 · Check downstream access in connected cloud services

Determine which cloud resources an independently identified case user accessed during the Orion build compromise.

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
| where FileName startswith "SolarWinds.BusinessLayerHost"
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | The null control time deliberately yields no matches until configured. Returns the same execution predicate within 72 hours after the actual control. |
| Investigation and triage | Compare the new event with the preserved original, clean build and approved recovery ticket. Escalate unexplained reuse. |
| False positives and baseline | Investigate one unexplained match. Confirm legitimate test or restoration activity. Extend monitoring through the next normal deployment or maintenance cycle. |
| Detection limits | Independent persistence, stolen sessions and telemetry interruption can outlast the original process. |
| ATT&CK | T1195.002 · Compromise Software Supply Chain |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Hunt or investigation purpose |
|---|---|---|
| Initial Access | T1195.002 · Compromise Software Supply Chain [S11](#s11) | Identify Orion business-layer processes, Locate a backdoored Orion module load, Test for recurrence after containment |
| Initial Access / Persistence | T1078 · Valid Accounts [S12](#s12) | Review descendants of Orion services |
| Initial Access / Persistence | T1078.004 · Cloud Accounts [S13](#s13) | Trace exposed identities into cloud applications, Check downstream access in connected cloud services |
| Lateral Movement | T1021 · Remote Services [S14](#s14) | Find new remote users and source addresses |
| Command and Control | T1071.001 · Web Protocols [S15](#s15) | Find historical callback-domain observations |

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
    node_1["Backdoored Orion module"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Isolate affected Orion service"]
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
> Preserve the original timestamp, immutable asset ID and evidence record behind backdoored orion module. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Account for installed and archived builds, mapped to CISA Table 1.
- [ ] Recover trusted monitoring, revoke old credentials and test normal polling.
- [ ] Reconcile anomalous target logons and document historical gaps.

**Open questions.** Public disclosure cannot establish whether a specific customer experienced follow-on access or credential theft.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [CISA AA20-352A · build and artifact matrix](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/2b1b32d)

<a name="s02"></a>

**S02** · [SolarWinds · build system investigation](https://www.solarwinds.com/sa-overview/securityadvisory/faq)

<a name="s03"></a>

**S03** · [CISA · joint SVR attribution advisory](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/2cd16f7)

<a name="s04"></a>

**S04** · [Microsoft Learn · DeviceTvmSoftwareInventory](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwareinventory-table)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · DeviceImageLoadEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceimageloadevents-table)

<a name="s07"></a>

**S07** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s08"></a>

**S08** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s09"></a>

**S09** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s10"></a>

**S10** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Compromise Software Supply Chain](https://attack.mitre.org/techniques/T1195/002/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Valid Accounts](https://attack.mitre.org/techniques/T1078/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · Web Protocols](https://attack.mitre.org/techniques/T1071/001/)
