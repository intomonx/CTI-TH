# Storm-0501 · Hybrid identity compromise and cloud extortion

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Treat a compromised hybrid identity as a potential bridge into subscription administration, storage and recovery infrastructure. Microsoft documented both endpoint ransomware and later cloud-native data theft and destruction. [S01](#s01) [S02](#s02)

**Priority.** Escalate an unexpected federation change, storage key retrieval or recovery-resource deletion when a privileged hybrid identity is under investigation.


> [!IMPORTANT]
> Keep the 2024 and 2025 observations separate. A cloud extortion case can cause material loss without a ransomware executable appearing on a workstation.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| September 2024 | Microsoft described compromised hybrid identities, federation persistence and Embargo in some intrusions. [S01](#s01) |
| August 2025 | Microsoft reported storage exposure changes, key access, cloud data transfer and damage to recovery assets. [S02](#s02) |

**Attribution.** Microsoft tracks financially motivated Storm-0501. Embargo affiliate activity and cloud-native extortion describe behaviors in reported cases, not a universal sequence. [S01](#s01) [S02](#s02)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["September 2024 · Hybrid campaign disclosed"]
    node_2["August 2025 · Cloud impact analysis"]
    node_1 --> node_2
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

On-premises identity infrastructure, Entra administrative roles, Azure resource RBAC and storage data-plane authorization are separate layers. A resource key can remain usable independently of a particular administrator session. Recovery resources can have a different owner or subscription. [S01](#s01) [S02](#s02)

| Component or authority | Trust decision and evidence |
|---|---|
| Entra Connect and identity administrators | Inventory sync host, administrative workstations and cloud roles. |
| Federated domains and subscriptions | Compare issuer configuration and privileged assignments with baseline. |
| Storage and backup resources | Record network exposure, access modes, immutable copies and retention. |

```mermaid
flowchart TD
    node_1["On-premises identity compromise"]
    node_2["Hybrid identity boundary"]
    node_3["Privileged cloud access"]
    node_4["Storage data plane"]
    node_5["Backup and recovery assets"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** This is a hybrid identity and privilege-abuse campaign without one affected version range. Include sync infrastructure, cloud management and storage data services according to actual configuration. [S01](#s01) [S02](#s02)

**Exposure decision.** Trace whether an implicated identity can change federation, acquire subscription rights, access storage keys or delete backups. Test recovery permissions separately from production access.

```mermaid
flowchart TD
    node_1["Entra Connect and identity administrators"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Unexpected privileged cloud change"]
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
| On-premises identity → Entra | Observed | Identify exact user or sync identity and sign-in. [S01](#s01) |
| Cloud role → storage access | Observed | Management changes and subsequent reads need separate evidence. [S02](#s02) |
| Cloud control → impaired recovery | Observed | Determine whether copies survived in independent trust domains. [S02](#s02) |

**Indicators of compromise.** Microsoft lists Embargo SHA-256 `efb2f6452d7b0a63f6f2f4d8db49433259249df598391dd79f64df1ee3880a8d` in the 2024 investigation. It is a historical endpoint pivot. The 2025 cloud cases require operation and identity evidence. [S01](#s01) [S02](#s02)

**Indicators of attack.** Unapproved federation change, storage account modification or key listing, then unusual successful reads or deletion of recovery assets. Record which steps are observed.

**Credential dependency.** Scope sync identities, cloud admin sessions, workload grants, storage keys and derived access. Map each credential to dependent applications and its safe rotation order.

```mermaid
flowchart TD
    node_1["Unexpected privileged cloud change"]
    node_2["Storage data plane"]
    node_3["Backup and recovery assets"]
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

- [ ] Contain affected endpoints and establish a clean emergency administrative path. Export federation, RBAC and subscription state.
- [ ] Review and remove unauthorized identity trust and grants. Revoke sessions and remediate compromised synchronization infrastructure with identity engineering.
- [ ] Restrict exposed storage, replace affected shared keys in a coordinated sequence, and validate dependent services and delegated access.
- [ ] Preserve surviving backups outside the suspected trust domain. Perform a restore drill before declaring recovery.

> [!CAUTION]
> Rotating a storage key can break dependent applications; coordinate alternating keys, SAS implications and verified replacement before considering the resource recovered.

```mermaid
flowchart TD
    node_1["Secure independent administration"]
    node_2["Rotate storage and identity access"]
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
| Who controlled federation? | Directory audit, domain configuration and admin sign-ins | A successful login alone does not describe federation changes. |
| What changed in Azure? | Subscription Activity Log and resource configuration history | Key-list events do not identify each downstream data read. |
| What data or backups were lost? | Blob data-plane logs, backup inventory and restore tests | Control-plane status cannot reconstruct object contents. |

> [!WARNING]
> Storage shared-key reads may lack a user object ID. Use account, timestamp, source network and workload evidence; leave attribution unresolved if links are weak.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** List sync servers, privileged identities, subscriptions, all storage accounts and backup vault owners. Reconcile against exported sources and any independent recovery subscription. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory Windows server hosts

Identify monitored assets eligible for the case-specific exposure review.

**Platform and sources** · Microsoft Defender XDR · `DeviceInfo` [S04](#s04)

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

Alert on unexpected cloud administrative changes and check subsequent blob operations. Correlate by explicit resource and time before attributing both to one actor.

### H02 · Find the historical Embargo executable

Check the endpoint branch of the 2024 investigation.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "efb2f6452d7b0a63f6f2f4d8db49433259249df598391dd79f64df1ee3880a8d"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Exact execution hash identifies a documented ransomware sample. |
| Triage and pivots | Preserve impacted disk, process and backup state. |
| False positives and baseline | Escalate one verified match outside research/test systems. |
| Limitations | Cloud-only extortion need not produce a process event. |
| ATT&CK | T1486 · Data Encrypted for Impact |

### H03 · Inspect federation and domain changes

Find directory-audit records concerning domain or federation settings.

**Platform and sources** · Microsoft Sentinel · `AuditLogs` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
AuditLogs | where TimeGenerated >= ago(7d)
| where ActivityDisplayName contains "domain" or ActivityDisplayName contains "federat"
| project TimeGenerated, ActivityDisplayName, Result, InitiatedBy, TargetResources, CorrelationId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Uses broad display-name predicates to preserve relevant operations across management paths. |
| Triage and pivots | Compare previous and new issuer or trust state, target domain and approver with a trusted baseline. |
| False positives and baseline | Review one unapproved successful change. Tenant onboarding and domain verification are frequent benign explanations. |
| Limitations | Text alone does not prove a new trust was effective. Corroborate current configuration and sign-ins. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare against the same identity, asset class or approved client. Retain the previous baseline when provisioning or source coverage changes.

### H04 · Find first-seen destinations for cloud transfer clients

Identify new per-device destinations associated with cloud transfer clients.

**Platform and sources** · Microsoft Defender XDR · `DeviceNetworkEvents` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let events = DeviceNetworkEvents
| where Timestamp >= ago(30d)
| where InitiatingProcessFileName in~ ("azcopy.exe", "rclone.exe")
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
| Triage and pivots | Check job owner, destination and approved migration window. |
| False positives and baseline | Review new destinations after a privileged sign-in; backup jobs are common. |
| Limitations | Client traffic can originate off-premises, outside EDR. |
| ATT&CK | Coverage measurement; no technique inferred. |

### H05 · Find transfer utilities on a case host

Assess staging or transfer tooling available to the operator.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where FileName in~ ("azcopy.exe", "rclone.exe")
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId, ProcessCommandLine, ProcessIntegrityLevel, AccountSid
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Identifies process creation for common transfer clients. |
| Triage and pivots | Verify job logs and direction with resource owners; redact any credentials in command lines. |
| False positives and baseline | Review one unapproved job. Synchronization and migrations are common. |
| Limitations | Process start does not establish transfer completion. |
| ATT&CK | T1530 · Data from Cloud Storage |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Validate privileged users and service identities separately. A user session revoke does not rotate a storage account key.

### H06 · Identify new remote logon sources

Trace new remote logons on the on-premises sync or administration host.

**Platform and sources** · Microsoft Defender XDR · `DeviceLogonEvents` [S08](#s08)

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

Identify sign-ins made by the compromised hybrid administrator.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S09](#s09)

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
| Triage and pivots | Review federation, device, application and subsequent resource operations. |
| False positives and baseline | Review each unexpected success after the earliest exposure; compare 30 days of user devices, networks and scheduled work. |
| Limitations | Interactive sign-in data omits many app-only and previously issued token accesses. A local account may have no cloud identity. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Quantify storage reads, impacts to recovery copies and business availability. API response bytes provide a volume estimate, not definitive proof of external receipt.

### H08 · Find storage configuration changes and key access

Locate management-plane activity preceding unauthorized blob reads.

**Platform and sources** · Microsoft Sentinel · `AzureActivity` [S10](#s10)

<details>
<summary>Show hunting query</summary>

```kusto
AzureActivity | where TimeGenerated >= ago(7d)
| where OperationNameValue in~ ("Microsoft.Storage/storageAccounts/write", "Microsoft.Storage/storageAccounts/listkeys/action")
| project TimeGenerated, Caller, CallerIpAddress, SubscriptionId, ResourceId, OperationNameValue, ActivityStatusValue, CorrelationId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Separates account writes and key-list operations with their lifecycle status. |
| Triage and pivots | Inspect final status and configuration differences; identify key users and storage logs. |
| False positives and baseline | Review any new caller/source on a protected account. IaC and backups can legitimately perform these actions. |
| Limitations | Write events do not automatically establish public exposure or prove that keys were used. |
| ATT&CK | T1530 · Data from Cloud Storage |

### H09 · Estimate successful blob read volume

Assess data-plane reads for a storage account under investigation.

**Platform and sources** · Microsoft Sentinel · `StorageBlobLogs` [S11](#s11)

<details>
<summary>Show hunting query</summary>

```kusto
let account = "replacewithaccountname";
StorageBlobLogs | where TimeGenerated >= ago(7d) and AccountName =~ account
| where OperationName =~ "GetBlob" and toint(StatusCode) between (200 .. 299)
| summarize Reads=count(), ResponseBytes=sum(ResponseBodySize), Objects=dcount(ObjectKey) by bin(TimeGenerated, 1h), AuthenticationType, CallerIpAddress, RequesterObjectId
| order by ResponseBytes desc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Counts successful requests including partial responses; aggregates bytes and approximate object count. |
| Triage and pivots | Check auth type, source network, workload and normal backup or export jobs. Identify sensitivity and verify external destination where possible. |
| False positives and baseline | Review every suspect source after key access; compare hourly volume with the same account over preceding weeks. |
| Limitations | Requires blob diagnostics enabled at event time. Retries, range reads and shared-key identity gaps limit conclusions. |
| ATT&CK | T1530 · Data from Cloud Storage |

### H10 · Monitor recovery assets after containment

Identify additional snapshot deletions after incident controls took effect.

**Platform and sources** · Microsoft Sentinel · `AzureActivity` [S10](#s10)

<details>
<summary>Show hunting query</summary>

```kusto
let cutoff = datetime(null);
let sub = "REPLACE_WITH_SUBSCRIPTION_ID";
AzureActivity | where isnotnull(cutoff) and TimeGenerated between (cutoff .. (cutoff+72h))
| where SubscriptionId =~ sub and OperationNameValue =~ "Microsoft.Compute/snapshots/delete"
| project TimeGenerated, Caller, ResourceId, ActivityStatusValue, CorrelationId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Selects snapshot deletion records for a protected subscription after a supplied UTC checkpoint. |
| Triage and pivots | Inspect final status, request approval and surviving copies. Compare with scheduled retention cleanup. |
| False positives and baseline | Review one unexpected successful deletion; extend past 72 hours through the next retention cycle. |
| Limitations | Other backup types and data-plane deletions require separate native audit and restore tests. |
| ATT&CK | T1490 · Inhibit System Recovery |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Impact | T1486 · Data Encrypted for Impact [S12](#s12) | Find the historical Embargo executable |
| Initial Access / Persistence / Privilege Escalation | T1078.004 · Cloud Accounts [S13](#s13) | Inspect federation and domain changes, Trace the exposed identity into Entra |
| Collection | T1530 · Data from Cloud Storage [S14](#s14) | Find transfer utilities on a case host, Find storage configuration changes and key access, Estimate successful blob read volume |
| Lateral Movement | T1021 · Remote Services [S15](#s15) | Identify new remote logon sources |
| Impact | T1490 · Inhibit System Recovery [S16](#s16) | Monitor recovery assets after containment |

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
    node_1["Unexpected privileged cloud change"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Secure independent administration"]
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
> Use unexpected privileged cloud change as the first evidence pivot. Preserve immutable IDs, original UTC records and source time zones before widening scope.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Return federation, privileged assignments and sync infrastructure to verified state.
- [ ] Rotate affected keys and validate application dependencies and network policy.
- [ ] Bound read and deletion scope per storage account and inventory retained evidence.
- [ ] Restore sample data from an independent surviving copy and monitor recovery resources.

**Outstanding intelligence and telemetry.** Some cloud cases lack endpoint malware. Historical blob payload contents, shared-key operator identity and completeness of deleted recovery copies require separate investigation.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [Microsoft · 2024 hybrid ransomware investigation](https://www.microsoft.com/en-us/security/blog/2024/09/26/storm-0501-ransomware-attacks-expanding-to-hybrid-cloud-environments/)

<a name="s02"></a>

**S02** · [Microsoft · 2025 cloud-based extortion activity](https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/)

<a name="s03"></a>

**S03** · [Microsoft · Entra directory audit activities](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-audit-activities)

<a name="s04"></a>

**S04** · [Microsoft Learn · DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

<a name="s05"></a>

**S05** · [Microsoft Learn · DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

<a name="s06"></a>

**S06** · [Microsoft Learn · AuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/auditlogs)

<a name="s07"></a>

**S07** · [Microsoft Learn · DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

<a name="s08"></a>

**S08** · [Microsoft Learn · DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

<a name="s09"></a>

**S09** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s10"></a>

**S10** · [Microsoft Learn · AzureActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)

<a name="s11"></a>

**S11** · [Microsoft Learn · StorageBlobLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/storagebloblogs)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Data Encrypted for Impact](https://attack.mitre.org/techniques/T1486/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Data from Cloud Storage](https://attack.mitre.org/techniques/T1530/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s16"></a>

**S16** · [MITRE ATT&CK · Inhibit System Recovery](https://attack.mitre.org/techniques/T1490/)
