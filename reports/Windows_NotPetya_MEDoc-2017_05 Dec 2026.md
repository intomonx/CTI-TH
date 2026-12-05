# NotPetya · Destructive outbreak and enterprise recovery

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision.** Scope the original software distribution separately from subsequent lateral movement. Organizations without the initiating software could still receive the malware through network trust. Plan for destructive recovery. [S01](#s01) [S02](#s02)

**Priority population.** Financial application systems, Windows administrative hosts, trusted network links, identity infrastructure and recovery services.

> [!IMPORTANT]
> A fully patched destination can still be reachable through valid administrative credentials. Evaluate identity and network containment alongside patching. [S01](#s01) [S02](#s02)

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or period | Evidence and significance |
|---|---|
| 27 June 2017 | The outbreak disrupted organizations across countries. Investigators connected initial delivery to the M.E.Doc update system and observed rapid lateral movement. [S01](#s01) [S02](#s02) |
| 28 June 2017 | Carbon Black published artifact and behavioral analysis. [S04](#s04) |
| 15 February 2018 | The UK government publicly attributed the attack to Russia. [S03](#s03) |

**Attribution and confidence.** The UK government attributed the operation to the Russian government and assessed the Russian military was almost certainly responsible. Treat that as a government assessment of the 2017 operation. [S03](#s03)

*Observed* denotes sourced investigation findings. *Hypothesis* marks a relationship the SOC must test locally. *Unknown* identifies a question the available records cannot resolve.

```mermaid
flowchart TD
    node_1["27 June 2017 · Outbreak and spread"]
    node_2["28 June 2017 · Sample identification"]
    node_3["15 February 2018 · Government attribution"]
    node_1 --> node_2
    node_2 --> node_3
```

*Figure 1. Chronology of the reported activity and response.*

<a name="sec-03"></a>

## 3. Technical Architecture

The affected software-update path provided a foothold. Network propagation could continue through stolen credentials, administrative remote services or vulnerable SMB implementations. Those paths can persist beyond the initial software’s deployment boundary. [S01](#s01) [S02](#s02)

| System or trust boundary | Evidence to collect |
|---|---|
| M.E.Doc and software distribution systems | Preserve historical update and process records plus deployment recipients. |
| Windows and AD management | Track administrative sessions, shared credentials, peer connections and privilege. |
| Service recovery systems | Identify independent backups, trusted DNS/identity, boot media and application dependencies. |

```mermaid
flowchart TD
    node_1["Compromised update channel"]
    node_2["Initially affected Windows device"]
    node_3["Network and identity trust"]
    node_4["Reachable Windows peers"]
    node_5["Business-critical services"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries in the incident model.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Products, versions and prerequisites.** This is a June 2017 Windows campaign. Record M.E.Doc distribution provenance, Windows servicing and SMB exposure by site. Distinguish M.E.Doc recipients from Windows peers reachable by administrators; no single CVE range captures both. [S01](#s01) [S02](#s02)

**Local assessment.** Identify corporate and partner trust links, domain administration paths, shared support accounts and recovery services reachable from affected sites. Build a time-ordered peer list.

```mermaid
flowchart TD
    node_1["M.E.Doc and software distribution systems"]
    node_2["Is the prerequisite established?"]
    node_3["Document exclusion and interval"]
    node_4["Collect evidence of use"]
    node_5["Verified destructive sample or peer"]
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
| Update → initially affected host | Observed | Use archived deployment and timing data. [S02](#s02) |
| Host → Windows peers | Observed | Match source and target records; membership in one domain establishes only reachability. [S01](#s01) [S02](#s02) |
| Destruction → organization-wide outage | Case-dependent | Validate each service, identity dependency and surviving recovery copy. |

**IOCs.** Carbon Black published sample SHA-256 `027cc450ef5f8c5f653329641ec1fed91f694e0d229928963b30f6b0d7d3a745`. `perfc.dat` is a historical contextual filename; match bytes, path and lineage before escalating a name-only hit. [S04](#s04)

**IOAs.** Destructive sample execution, rapid new SMB relationships or remote administration, followed by boot failures or lost services across multiple systems.

**Credential dependencies.** Prioritize credentials present on initial hosts, domain admin sessions, reused local admins and backup operators. Establish emergency administration from a trusted recovery domain.

```mermaid
flowchart TD
    node_1["Verified destructive sample or peer"]
    node_2["Reachable Windows peers"]
    node_3["Business-critical services"]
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

- [ ] Segment confirmed affected sites and protect unaffected recovery infrastructure. Preserve volatile and external network evidence where feasible.
- [ ] Determine propagation direction from surviving peer, authentication and switch records. Remove access paths available to compromised credentials.
- [ ] Validate offline backup integrity and rebuild trusted identity, DNS and management services before dependent applications.
- [ ] Restore sites in phases with service-owner tests, clean administrator credentials and independent monitoring.

> [!CAUTION]
> A ransom screen is no assurance of recoverability. Validate independent restores before treating any system or service as recovered.

```mermaid
flowchart TD
    node_1["Segment affected systems and sites"]
    node_2["Preserve original evidence"]
    node_3["Reconstitute trusted administration"]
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
| Who received the original update? | Deployment and process logs | Recipients can differ from the later affected population. |
| How did it cross sites? | Firewall, DC authentication, endpoint and peer audit | Destroyed or offline endpoints may never export their final events. |
| What can be recovered? | Immutable backup inventory and live restore test | Last successful backup does not establish a readable restorable system. |

> [!WARNING]
> Wide telemetry loss can look like successful containment. Compare last-seen times with independent network and business availability evidence.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Use software inventory for the initial population and network/identity records to enumerate secondary peers.


> [!NOTE]
> Run Defender XDR queries in Advanced Hunting and Sentinel queries in the relevant Log Analytics workspace. Replace case identifiers with verified values. Set both KQL and the portal time range to the incident interval when searching retained history. A rolling window investigates present exposure or recurrence.

### H01 · Find candidate M.E.Doc installations

Identify the population for the NotPetya incident and assign a verification owner to each candidate.

**Platform and required data** · Microsoft Defender XDR · `DeviceTvmSoftwareInventory` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceTvmSoftwareInventory
| where SoftwareName contains "medoc" or SoftwareName contains "m.e.doc"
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

Prioritize exact sample hits and unusual cross-site peer bursts. Investigate impact outside EDR.

### H02 · Find process evidence of the historical payload

Locate execution evidence for the NotPetya incident and retain immutable process identifiers.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where FileName =~ "rundll32.exe" and ProcessCommandLine contains "perfc.dat"
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Returns process starts matching the specified name, parent or behavior. Corroborate hits with the original file and process lineage. |
| Investigation and triage | Preserve the referenced file, compare its hash, and reconstruct parent process and remote session. |
| False positives and baseline | Review each unexplained hit; lab analysis can produce the same command line. |
| Detection limits | Renamed files and missing process history reduce recall. |
| ATT&CK | T1485 · Data Destruction |

### H03 · Find documented file artifacts

Test the artifact evidence associated with the NotPetya incident.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "027cc450ef5f8c5f653329641ec1fed91f694e0d229928963b30f6b0d7d3a745" or FileName =~ "perfc.dat"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, ActionType, InitiatingProcessFileName, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | The exact digest identifies the documented sample; the filename branch needs verification. |
| Investigation and triage | Compare original bytes or raw event with the cited source. Establish whether the file was delivered, opened, blocked or executed. |
| False positives and baseline | One verified digest warrants review. Security scans, caches and quarantined files can generate events. |
| Detection limits | Filename-only hits are weak. Missing hashes, renamed samples or retention gaps can obscure results. |
| ATT&CK | T1485 · Data Destruction |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Baseline by management server, backup interval and normal inter-site traffic. Compare equivalent periods and exclude onboarding gaps before treating a new observation as rare.

### H04 · Find first-seen peers for SMB peer traffic

Prioritize unfamiliar endpoints reached by SMB peer traffic in this environment.

**Platform and required data** · Microsoft Defender XDR · `DeviceNetworkEvents` [S08](#s08)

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
| Investigation and triage | Check whether the destination successfully authenticated and whether file or service state changed. |
| False positives and baseline | New domains and network migrations can add legitimate peers. |
| Detection limits | An attempted connection does not prove exploitation or successful propagation. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H05 · Trace remote administration on an implicated peer

Identify remote administrative child processes around the destructive activity.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where InitiatingProcessFileName in~ ("psexesvc.exe","wmiprvse.exe")
| project Timestamp, DeviceId, FileName, FolderPath, AccountName, ProcessCommandLine, InitiatingProcessFileName, ProcessIntegrityLevel, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Matches the case device and the specified administrative or follow-on activity within the review interval. |
| Investigation and triage | Resolve initiating account and source from destination logs; verify management change ticket. |
| False positives and baseline | Compare with established enterprise management jobs. An unexpected admin source raises priority. |
| Detection limits | Either tool may be legitimate, and the parent name can change. |
| ATT&CK | T1021 · Remote Services |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Track new privileged logons by source and time. Patch state cannot rule out valid-account propagation.

### H06 · Trace exposed identities into cloud applications

Inspect cloud sign-ins only for people whose active session, credentials or privileged access could have been exposed during the NotPetya incident.

**Platform and required data** · Microsoft Sentinel · `SigninLogs` [S09](#s09)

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

**Platform and required data** · Microsoft Defender XDR · `DeviceLogonEvents` [S10](#s10)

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

Verify data availability, integrity and recovery. Record confidentiality impact separately and only with independent evidence.

### H08 · Scope remote share activity on the case asset

Check whether verified access during the NotPetya incident extended to shared files or neighboring systems.

**Platform and required data** · Microsoft Defender XDR · `DeviceFileEvents` [S07](#s07)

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

### H09 · Find managed Windows hosts that stopped reporting

Estimate a recovery investigation population where endpoint telemetry ceased near a known disruption.

**Platform and required data** · Microsoft Defender XDR · `DeviceInfo` [S11](#s11)

<details>
<summary>Show hunting query</summary>

```kusto
let outage = datetime(null);
DeviceInfo | where isnotnull(outage) and Timestamp between ((outage-7d) .. (outage+1d))
| where OSPlatform startswith "Windows"
| summarize LastSeen=max(Timestamp) by DeviceId, DeviceName, MachineGroup
| where LastSeen between ((outage-6h) .. (outage+1h))
| order by LastSeen asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | Finds devices whose last report in the bounded interval falls near the outage. |
| Investigation and triage | Verify with power, network, service desk and site inventory. Check whether each returned after the one-day analysis window. |
| False positives and baseline | Start with six hours before and one hour after; compare reporting cadence with unaffected peer hosts. |
| Detection limits | Offline laptops, powered-down systems and sensor loss can match. This does not establish destruction or disclosure. |
| ATT&CK | Inventory or control verification; no adversary behavior inferred. |

### H10 · Test for recurrence after containment

Monitor for recurrence of the initial execution lead after the recorded control.

**Platform and required data** · Microsoft Defender XDR · `DeviceProcessEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
let cutoff = datetime(null); // Replace null with the actual UTC containment time.
DeviceProcessEvents | where DeviceId == device and isnotnull(cutoff)
| where Timestamp between (cutoff .. (cutoff+72h))
| where FileName =~ "rundll32.exe" and ProcessCommandLine contains "perfc.dat"
| project Timestamp, DeviceName, DeviceId, AccountName, FileName, FolderPath, SHA1, SHA256, ProcessCommandLine, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Analyst decision | Guidance |
|---|---|
| Detection logic | The null control time deliberately yields no matches until configured. Returns the same execution predicate within 72 hours after the actual control. |
| Investigation and triage | Compare the new event with the preserved original, clean build and approved recovery ticket. Escalate unexplained reuse. |
| False positives and baseline | Investigate one unexplained match. Confirm legitimate test or restoration activity. Extend monitoring through the next normal deployment or maintenance cycle. |
| Detection limits | Independent persistence, stolen sessions and telemetry interruption can outlast the original process. |
| ATT&CK | T1485 · Data Destruction |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Hunt or investigation purpose |
|---|---|---|
| Impact | T1485 · Data Destruction [S12](#s12) | Find process evidence of the historical payload, Find documented file artifacts, Test for recurrence after containment |
| Lateral Movement | T1021 · Remote Services [S13](#s13) | Trace remote administration on an implicated peer, Find new remote users and source addresses |
| Initial Access / Persistence | T1078.004 · Cloud Accounts [S14](#s14) | Trace exposed identities into cloud applications |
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
    node_1["Verified destructive sample or peer"]
    node_2["Corroborated activity?"]
    node_3["Resolve coverage or monitor"]
    node_4["Segment affected systems and sites"]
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
> Preserve the original timestamp, immutable asset ID and evidence record behind verified destructive sample or peer. Record any clock or ingestion delay before correlating sources.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Reconcile the initial software population with all affected peers and partner networks.
- [ ] Verify rotated privileged identities, segmented restoration and clean boot across representative systems.
- [ ] Complete a tested service transaction and file restore, validate independent monitoring and record unresolved asset status.

**Open questions.** Destroyed logs may prevent exact determination of the first host or propagation path. Affected count and data loss require validated site and backup records.

**Validation record.** Source links, ATT&CK technique pages and documented table columns were checked. All six flowcharts passed the Mermaid flowchart parser and identifier checks. Internal anchors, collapsible sections and fences were checked. KQL received static review only. Live tenant execution, threshold calibration and visual verification in GitHub’s light and dark themes remain outstanding.

### References

<a name="s01"></a>

**S01** · [CERT-EU · Petya-like malware campaign](https://cert.europa.eu/publications/security-advisories/2017-014/)

<a name="s02"></a>

**S02** · [Mandiant · destructive variant and propagation observations](https://cloud.google.com/blog/topics/threat-intelligence/petya-ransomware-spreading-via-eternalblue-exploit)

<a name="s03"></a>

**S03** · [UK Foreign Office · government attribution](https://www.gov.uk/government/news/foreign-office-minister-condemns-russia-for-notpetya-attacks)

<a name="s04"></a>

**S04** · [Carbon Black · original NotPetya sample analysis](https://blogs.vmware.com/security/2017/06/carbon-black-threat-research-technical-analysis-petya-notpetya-ransomware.html)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceTvmSoftwareInventory](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicetvmsoftwareinventory-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s07"></a>

**S07** · [Microsoft Learn · DeviceFileEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table)

<a name="s08"></a>

**S08** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s09"></a>

**S09** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s10"></a>

**S10** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s11"></a>

**S11** · [Microsoft Learn · DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Data Destruction](https://attack.mitre.org/techniques/T1485/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · SMB/Windows Admin Shares](https://attack.mitre.org/techniques/T1021/002/)
