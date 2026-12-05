# Diamond Sleet · CyberLink Promeo installer compromise

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Find the compromised installer by content and trace where it ran. Microsoft observed a modified, signed CyberLink installer on legitimate update infrastructure and on more than 100 devices. [S01](#s01)

**Priority.** Elevate a confirmed execution above an installer held only in quarantine or a deployment cache.


> [!IMPORTANT]
> A valid vendor signature on this historical sample did not guarantee package integrity. Keep source URL, file digest and execution evidence together.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| 20 October 2023 | Earliest associated suspicious activity identified in the Microsoft investigation. [S01](#s01) |
| 22 November 2023 | Microsoft disclosed the incident and published indicators and defensive guidance. [S01](#s01) |

**Attribution.** Microsoft attributed the supply-chain activity to North Korea-based Diamond Sleet. Malpedia catalogs the loader separately as LambLoad. [S01](#s01) [S02](#s02)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["20 October 2023 · First observation"]
    node_2["22 November 2023 · Public investigation"]
    node_1 --> node_2
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

A trusted update distribution point delivered an altered downloader. Its signing certificate and vendor hosting made common reputation checks insufficient. The first-stage file and the optional second-stage network activity require different evidence. [S01](#s01)

| Component or authority | Trust decision and evidence |
|---|---|
| Promeo installer caches | Hash original bytes and retain distribution metadata. |
| Windows endpoints | Search file creation, signer, process and egress history. |
| Enterprise packaging systems | Identify rewrapped copies and clients receiving a shared image. |

```mermaid
flowchart TD
    node_1["Vendor distribution"]
    node_2["Enterprise package cache"]
    node_3["Windows execution boundary"]
    node_4["Second-stage egress"]
    node_5["User-accessible resources"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** The investigation identifies a specific modified Promeo downloader by hash and path. A broad vulnerable-version range for all CyberLink products is unsupported. [S01](#s01)

**Exposure decision.** Inventory Promeo, installer copies and golden images. Distinguish receipt, execution and subsequent download per host.

```mermaid
flowchart TD
    node_1["Promeo installer caches"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Verified downloader digest"]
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
| Vendor infrastructure → installer | Observed | Verify content; the vendor domain hosts legitimate files too. [S01](#s01) |
| Downloader → second stage | Observed capability | Recover process-linked network and file evidence. [S01](#s01) |
| Endpoint → privileged resources | Conditional | Microsoft had not identified hands-on-keyboard follow-on in its initial report. [S01](#s01) |

**Indicators of compromise.** Microsoft identifies SHA-256 `166d1a6ddcde4e859a89c2c825cd3c8c953a86bfa92b343de7e5bfbfb5afb8be` as the primary downloader sample. `CyberLink_Promeo_Downloader.exe` and publisher name are contextual pivots, not unique identifiers. [S01](#s01)

**Indicators of attack.** A known-bad digest launched from a software cache, followed by unusual egress or unrecognized child activity. A normal-looking file name has low specificity.

**Credential dependency.** Determine the executing user or deployment account, token scope and credentials available to that process. Treat downstream credential access as a hypothesis pending evidence.

```mermaid
flowchart TD
    node_1["Verified downloader digest"]
    node_2["Second-stage egress"]
    node_3["User-accessible resources"]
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

- [ ] Quarantine the verified package and suspend its internal distribution. Preserve exact bytes and deployment logs.
- [ ] Identify every destination from cache and image histories. Isolate confirmed execution cases and preserve volatile evidence.
- [ ] Replace affected packages with independently verified clean media; review publisher trust and endpoint protection updates.
- [ ] Assess exposed sessions and privileged deployment credentials; rotate where access is supported by evidence.

> [!CAUTION]
> Blocking an entire publisher or download domain can disable unrelated software and still miss cached copies.

```mermaid
flowchart TD
    node_1["Withdraw compromised package"]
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
| Was the file present? | Endpoint file hashes plus software distribution logs | Repackaging changes the outer digest. |
| Did it run? | Process hash, path, timestamp and account | File presence or an AV alert can reflect scanning only. |
| What followed? | Process-linked network and child activity | In-process behavior need not create children. |

> [!WARNING]
> A current clean package cannot establish what an endpoint received in 2023. Use retained deployment records and historical samples.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** Include offline systems, installer repositories, VDI templates and devices with expired telemetry. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory CyberLink software records

Find candidate installations using normalized software metadata.

**Platform and sources** · Microsoft Defender XDR · `DeviceTvmSoftwareInventory` [S03](#s03)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceTvmSoftwareInventory
| where SoftwareVendor contains "cyberlink" or SoftwareName contains "promeo"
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

Alert on the exact historical artifact, then scope the process instance. Reconcile any differently signed or similarly named copy against a trusted build.

### H02 · Find execution of the modified downloader

Separate known-bad execution from name-only candidates.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceProcessEvents
| where Timestamp >= ago(7d)
| where SHA256 =~ "166d1a6ddcde4e859a89c2c825cd3c8c953a86bfa92b343de7e5bfbfb5afb8be" or FileName =~ "CyberLink_Promeo_Downloader.exe"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | The hash branch is specific; name-only rows need file verification. |
| Triage and pivots | Preserve bytes and identify who deployed the executable. |
| False positives and baseline | One hash match merits escalation. Genuine installers can have the same name. |
| Limitations | SHA-256 can be absent and names change. |
| ATT&CK | T1195.002 · Compromise Software Supply Chain |

### H03 · Search for the published artifact digest

Locate retained file evidence for one source-verified campaign artifact.

**Platform and sources** · Microsoft Defender XDR · `DeviceFileEvents` [S05](#s05)

<details>
<summary>Show hunting query</summary>

```kusto
DeviceFileEvents
| where Timestamp >= ago(30d) and SHA256 =~ "166d1a6ddcde4e859a89c2c825cd3c8c953a86bfa92b343de7e5bfbfb5afb8be"
| project Timestamp, DeviceId, DeviceName, ActionType, FileName, FolderPath, SHA256, InitiatingProcessFileName, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Compares the complete SHA-256 digest with file event metadata. |
| Triage and pivots | Preserve the artifact and event ID. Check execution and downstream activity on each matching device. |
| False positives and baseline | One exact match merits review. Security scanners, quarantine and forensic collections can create benign sightings. |
| Limitations | Hash population and retention vary. A match proves observed file content, not execution; variants can differ. |
| ATT&CK | T1195.002 · Compromise Software Supply Chain |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare against the same identity, asset class or approved client. Retain the previous baseline when provisioning or source coverage changes.

### H04 · Find first-seen destinations for Promeo downloader

Identify new per-device destinations associated with Promeo downloader.

**Platform and sources** · Microsoft Defender XDR · `DeviceNetworkEvents` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let events = DeviceNetworkEvents
| where Timestamp >= ago(30d)
| where InitiatingProcessSHA256 =~ "166d1a6ddcde4e859a89c2c825cd3c8c953a86bfa92b343de7e5bfbfb5afb8be" or InitiatingProcessFileName =~ "CyberLink_Promeo_Downloader.exe"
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
| Triage and pivots | Resolve whether the connecting instance used the malicious digest. |
| False positives and baseline | Compare clean downloader CDN traffic over 29 days. |
| Limitations | Shared infrastructure and missing process hashes reduce specificity. |
| ATT&CK | T1105 · Ingress Tool Transfer |

### H05 · Inspect downloader child processes

Identify direct children of the suspect downloader.

**Platform and sources** · Microsoft Defender XDR · `DeviceProcessEvents` [S04](#s04)

<details>
<summary>Show hunting query</summary>

```kusto
let device = "REPLACE_WITH_DEFENDER_DEVICE_ID";
DeviceProcessEvents
| where Timestamp >= ago(7d) and DeviceId == device
| where InitiatingProcessSHA256 =~ "166d1a6ddcde4e859a89c2c825cd3c8c953a86bfa92b343de7e5bfbfb5afb8be" or InitiatingProcessFileName =~ "CyberLink_Promeo_Downloader.exe"
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId, ProcessCommandLine, ProcessIntegrityLevel, AccountSid
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns activity with a matching immediate parent. |
| Triage and pivots | Compare parent digest and child origin against a known-clean installation. |
| False positives and baseline | Review every child of the bad hash. Normal setup launches helpers. |
| Limitations | In-process loading produces no child record. |
| ATT&CK | T1204.002 · Malicious File |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Separate user execution from software deployment service accounts; identify tokens available to the actual process.

### H06 · Identify new remote logon sources

Find remote activity involving the confirmed execution host.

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

Check cloud sign-ins for the installer execution account.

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
| Triage and pivots | Compare identity privileges and access with approved deployment duties. |
| False positives and baseline | Review each unexpected success after the earliest exposure; compare 30 days of user devices, networks and scheduled work. |
| Limitations | Interactive sign-in data omits many app-only and previously issued token accesses. A local account may have no cloud identity. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Examine file-server and signer evidence as extensions of confirmed local execution. Network access alone does not prove exfiltration.

### H08 · Scope remote share activity

Determine which remote clients touched files on the scoped host during the Promeo installer.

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

### H09 · Verify signer and trust for a recovered file

Determine whether a collected the Promeo installer file was observed with a signature and who signed it.

**Platform and sources** · Microsoft Defender XDR · `DeviceFileCertificateInfo` [S09](#s09)

<details>
<summary>Show hunting query</summary>

```kusto
let sha1 = "REPLACE_WITH_CASE_FILE_SHA1";
DeviceFileCertificateInfo | where Timestamp >= ago(30d) and SHA1 =~ sha1
| project Timestamp, DeviceName, SHA1, IsSigned, IsTrusted, Signer, Issuer, CertificateSerialNumber, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns observed signing metadata for the exact artifact. |
| Triage and pivots | Compare the original file and signing chain with a trusted vendor copy. Resolve the timestamp and any revocation evidence. |
| False positives and baseline | Review a single matched digest. A legitimate publisher can sign compromised or dual-use content. |
| Limitations | Absence of certificate telemetry does not establish an unsigned file. Historical trust can change. |
| ATT&CK | Coverage measurement; no technique inferred. |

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
| where DeviceId == device and (SHA256 =~ "166d1a6ddcde4e859a89c2c825cd3c8c953a86bfa92b343de7e5bfbfb5afb8be" or FileName =~ "CyberLink_Promeo_Downloader.exe")
| project Timestamp, DeviceId, DeviceName, FileName, FolderPath, SHA1, SHA256, AccountName, InitiatingProcessFileName, ProcessUniqueId, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns matching post-control processes on the investigated endpoint. An unset cutoff intentionally returns no rows. |
| Triage and pivots | Differentiate replacement installer by hash and source. |
| False positives and baseline | Review one recurrence, starting with 72 hours. Document approved validation activity and extend for sensor latency or offline assets. |
| Limitations | A later-stage component can run independently of the downloader. |
| ATT&CK | T1195.002 · Compromise Software Supply Chain |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Initial Access | T1195.002 · Compromise Software Supply Chain [S10](#s10) | Find execution of the modified downloader, Search for the published artifact digest, Check for recurrence after recovery |
| Command and Control | T1105 · Ingress Tool Transfer [S11](#s11) | Find first-seen destinations for Promeo downloader |
| Execution | T1204.002 · Malicious File [S12](#s12) | Inspect downloader child processes |
| Lateral Movement | T1021 · Remote Services [S13](#s13) | Identify new remote logon sources |
| Initial Access / Persistence / Privilege Escalation | T1078.004 · Cloud Accounts [S14](#s14) | Trace the exposed identity into Entra |
| Lateral Movement | T1021.002 · SMB/Windows Admin Shares [S15](#s15) | Scope remote share activity |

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
    node_1["Verified downloader digest"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Withdraw compromised package"]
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
> Use verified downloader digest as the first evidence pivot. Preserve immutable IDs, original UTC records and source time zones before widening scope.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Remove malicious copies from caches, images and confirmed endpoints.
- [ ] Account for all deployments and label missing historical evidence.
- [ ] Validate clean replacement, signer, digest and endpoint health.
- [ ] Review suspicious egress and downstream identities; reopen on any redeployment.

**Outstanding intelligence and telemetry.** Customer-specific second-stage outcomes, historical cache coverage and the full downstream data footprint remain open without local records.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [Microsoft · CyberLink installer investigation](https://www.microsoft.com/en-us/security/blog/2023/11/22/diamond-sleet-supply-chain-compromise-distributes-a-modified-cyberlink-installer/)

<a name="s02"></a>

**S02** · [Fraunhofer FKIE Malpedia · LambLoad malware family](https://malpedia.caad.fkie.fraunhofer.de/details/win.lambload)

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

**S09** · [Microsoft Learn · DeviceFileCertificateInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefilecertificateinfo-table)

<a name="s10"></a>

**S10** · [MITRE ATT&CK · Compromise Software Supply Chain](https://attack.mitre.org/techniques/T1195/002/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Malicious File](https://attack.mitre.org/techniques/T1204/002/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Remote Services](https://attack.mitre.org/techniques/T1021/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · SMB/Windows Admin Shares](https://attack.mitre.org/techniques/T1021/002/)
