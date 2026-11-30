# PolinRider — Global Software Supply-Chain Attack

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

SafeDep identified the PolinRider Python loader in 375 repositories on 24 November. A later update described a TypeScript variant. A poisoned checkout establishes exposure. Execution requires separate evidence.

**First decision.** Use trusted Git objects to identify affected revisions, then determine which jobs or developers ran them. Correlate process and network events with the credentials available to those specific runners.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date (UTC where available) | Development | Evidence |
| --- | --- | --- |
| Feb 2025 | Possible historical precursor; campaign propagation not established for that date. | Researcher assessment [4] |
| Mar 2026 | OpenSourceMalware documents repository implants; Neutralinojs case identified. | Research [2,3] |
| Jul–Sep 2026 | Multiple waves and blockchain resolver changes; JavaScript variants reported. | Research [2,3,5] |
| 19 Oct 2026 | Malicious changes proposed in two AsyncAPI generator PRs; not merged. | Maintainer-linked research [1] |
| 24 Oct–11 Nov 2026 | Python-associated wallet transactions show multiple JavaScript payload revisions. | Blockchain analysis [1] |
| 27 Oct–6 Nov 2026 | Apiiro counts 2,040 repositories receiving loader pushes in this interval. | Census [2,4] |
| 12 Nov 2026 | SafeDep reports new C2 address for the relevant resolver. | Research [1] |
| 24 Nov 2026 | SafeDep publishes Python variant and 375-repository search results. | Primary [1] |
| 26 Nov 2026 | The Hacker News reports broader 7,600+ scope. | Secondary [4] |

| Confidence | Finding |
| --- | --- |
| High — source-observed | Poisoned repository files, historical C2s and loader hashes reported by SafeDep; Apiiro independently reports rewritten history. [1,2] |
| Moderate — attribution | DPRK-linked cluster based on researcher linkage; do not assign Lazarus or a specific government unit to an individual host without corroboration. |
| Conditional | Older variants may have credential theft, remote access and application persistence capabilities; not proof every Python-loader execution delivered the same payload. [2,3,5] |
| Unknown | Private repository count, executed infections, first access for each account, current live C2, precise downstream theft, full victim list. |

> [!NOTE]
> Author and commit dates can be forged. Use server receipt time, webhook delivery, push audit, object IDs and independent timestamps. No authoritative campaign-specific CISA or NVD advisory was located in the reviewed material; absence is not evidence of no threat.

**Source update · 30 November 2026.** SafeDep published a corpus of 375 repository entries for its Python-loader investigation. Match affected revisions against trusted repository history and determine whether a developer or runner executed them before scoping credentials. [Source](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

> [!NOTE]
> The cited incident reporting establishes the public event. Evidence of impact on a particular tenant or customer requires local records.

```mermaid
flowchart TD
node_old["2025 possible precursor"] -.-> node_mar["Mar 2026 documented wave"]
node_mar --> node_jul["Jul to Sep resolver changes"]
node_jul --> node_oct["Oct malicious PRs and loader revisions"]
node_oct --> node_nov["Nov Python research and wider census"]
```

*Figure 1. Timeline for PolinRider.*

<a name="sec-03"></a>

## 3. Technical Architecture

```mermaid
flowchart TD
subgraph sg_source["Source trust boundary"]
  node_git["GitHub repository and history"]
  node_config["Untrusted test or build configuration"]
end
subgraph sg_runtime["Execution trust boundary"]
  node_py["Python or test runner"]
  node_js["Node.js child process"]
end
subgraph sg_external["External trust boundary"]
  node_chain["Public blockchain services"]
  node_c2["Reported C2 infrastructure"]
end
node_git --> node_config --> node_py --> node_js
node_py --> node_chain
node_js --> node_chain
node_js --> node_c2
```

*Figure 2. Architecture and trust boundaries for PolinRider.*

<a name="sec-04"></a>

## 4. Exposure Assessment

Inventory organization and personal forks used for work, mirror repositories, developer endpoints (including WSL), codespaces, hosted and self-hosted runners, registries, release pipelines, cloud principals and shared service accounts. Compare every affected checkout and artifact against a known-good commit from an independent source.

| Tier | Evidence | Action |
| --- | --- | --- |
| E0 | Inventory only, verified clean history and adequate telemetry | Monitor |
| E1 | Poisoned source present, no execution established | Quarantine checkout, stop job, investigate |
| E2 | Import/test/build executed, or execution cannot be excluded on privileged host | Isolate, presumptive credential rotation |
| E3 | C2, confirmed unauthorized push, credential abuse or malicious artifact | P0, full IR and downstream scoping |

Record repository ID, ref, before/after SHA, server timestamp, affected path, author versus authenticated actor, job ID, runner ID, device ID, user, credentials reachable, release digest and consumer list. Inspect all branches and tags, forks, PRs, release artifacts and caches; a clean main branch is insufficient. Use read-only object inspection from an isolated analysis system, not build or test execution.

**Objective and logic:** Find devices with recent development tooling and enrich with last reported sensor health; reconcile with HR/CMDB and runner inventory.

**Required telemetry:** Defender XDR: DeviceProcessEvents, DeviceInfo [10,13].

| Investigation element | Guidance |
| --- | --- |
| Triage | Compare roster, managed and personal devices, runners and WSL; escalate missing or stale sensors. |
| False positives | Non-developers using runtimes; legitimate shared runners. |
| Baseline / threshold | 30-day inventory; stale over 24h for active devices, adjusted to policy. |
| Limitations | No visibility into unreported assets; runtime names incomplete. |
| ATT&CK | Coverage only; no malicious technique inferred. |

```mermaid
flowchart TD
node_inventory["Enumerate repos, devices and jobs"] --> node_match{"Poisoned source or IOC match?"}
node_match -->|Yes| node_execution{"Evidence of execution?"}
node_match -->|No| node_review["Validate coverage and provenance"]
node_execution -->|Yes| node_p0["P0 isolate and revoke"]
node_execution -->|Unknown| node_p1["P1 preserve and investigate"]
node_execution -->|Excluded| node_scope["Remove source and verify exclusion"]
```

*Figure 3. Exposure assessment for PolinRider.*

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

Assess PolinRider developer and CI supply-chain exposure dependencies, conditional identity and downstream resource exposure, continuity and owner acceptance. Do not treat potential impact as observed impact.

```mermaid
flowchart TD
node_repo["Poisoned source repository"] --> node_run["Developer or runner executes code"]
node_run --> node_secret["Credentials potentially exposed"]
node_secret --> node_repos["Additional repositories and cloud resources"]
node_repos -.-> node_repo
```

*Figure 4. Incident overview for PolinRider.*

```mermaid
flowchart TD
node_untrusted["Untrusted source or account access"] --> node_exec["Execution or repository write"]
node_exec --> node_identity["Developer or CI identity"]
node_identity --> node_git["Source control and forks"]
node_identity --> node_pipeline["Build and release pipeline"]
node_identity --> node_cloud["Cloud and SaaS accounts"]
node_pipeline --> node_artifact["Downstream artifact consumers"]
node_cloud --> node_data["Vaults, storage and services"]
```

*Figure 5. Scope of investigation for PolinRider.*

```mermaid
flowchart TD
node_host["Developer workstation or runner"] --> node_pat["PAT, OAuth or SSH credential"]
node_host --> node_env["Environment and cached credentials"]
node_pat --> node_repo["Repository permissions"]
node_env --> node_sp["Cloud principal or federated identity"]
node_sp --> node_vault["Resource and secret access"]
node_repo --> node_ci["CI secrets and publishing rights"]
```

*Figure 6. Scope of investigation for PolinRider.*

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] Quarantine affected checkouts and runners. Rebuild from trusted revisions and revoke exposed credentials from a clean device. Verify downstream artifacts and unauthorized grants before resuming releases.

```mermaid
flowchart TD
node_isolate["Isolate and preserve"] --> node_revoke["Revoke or disable exposed access"]
node_revoke --> node_clean["Establish clean host and trusted source"]
node_clean --> node_replace["Issue least-privilege replacement"]
node_replace --> node_verify["Verify old access fails and new works"]
node_verify --> node_monitor["Monitor for recurrence"]
```

*Figure 7. Recovery decisions for PolinRider.*

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

| Telemetry | Platform / source | Coverage gap |
| --- | --- | --- |
| Endpoint process, file, network, logon | Defender XDR DeviceProcessEvents, DeviceFileEvents, DeviceNetworkEvents, DeviceLogonEvents | Unmanaged endpoints, hosted runners, short-lived containers, WSL, missed file reads |
| Device inventory | DeviceInfo | Only reported/discovered devices; not a CMDB |
| Repository audit | GitHub audit export/stream; Sentinel GitHubAuditLogsV3_CL if connector deployed | Git events have special retention/access; push may not expose force status |
| Webhooks | GitHub push payload forced, before, after, ref | Delivery gaps, unmonitored repos, payload caps; validate webhook signature |
| Identity | SigninLogs, AADServicePrincipalSignInLogs, AuditLogs | Noninteractive and managed identity logs separately; token replay may not create a new sign-in |
| ARM | AzureActivity | Control plane only; not data reads |
| Data plane | AZKVAuditLogs, StorageBlobLogs | Diagnostics opt-in, retention, resource-specific mode |
| Network | DNS, proxy, firewall, flow records | Encrypted body, NAT, byte count absent in endpoint network table |

> [!TIP]
> Preserve UTC event and ingestion timestamps, raw evidence, source identifiers and collection hashes. Export retained Git events immediately; GitHub documents different retention for Git and non-Git events. Configure longer retention prospectively, not as a claim of historical visibility. [6,8,9]

**KQL conventions:** Defender XDR uses Timestamp; Sentinel Log Analytics uses TimeGenerated. The queries below target the indicated native platform; for streamed endpoint tables inspect the workspace schema and time field before porting. No query has been executed in a live tenant. Standard tables and fields are documentation-reviewed, not tenant-validated. Never interpret zero matches as clean without checking coverage.

[Open the 15 indicator records](../indicators/polinrider-supply-chain.json). Classifications in the original register include 1 malicious, 14 unknown.

<details>
<summary>Indicator values and handling</summary>

| Type | Observable | Classification | Handling | Limitations |
|---|---|---|---|---|
| IPv4 | 95.135.181[.]84 | unknown | enrich | Staged from report row ROW-001 (Indicators of compromise — source register [1], line 400); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| IPv4 | 95.135.181[.]151 | unknown | enrich | Staged from report row ROW-002 (Indicators of compromise — source register [1], line 401); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| IPv4 | 103.179.143[.]219 | unknown | enrich | Staged from report row ROW-003 (Indicators of compromise — source register [1], line 402); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| IPv4 | 23.27.13[.]72 | unknown | enrich | Staged from report row ROW-004 (Indicators of compromise — source register [1], line 403); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| IPv4 | 166.88.134[.]75 | unknown | enrich | Staged from report row ROW-005 (Indicators of compromise — source register [1], line 404); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| URL | hxxp://95.135.181[.]84:443/0x/cls | unknown | enrich | Staged from report row ROW-006 (Indicators of compromise — source register [1], line 405); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| URL | hxxp://95.135.181[.]84:443/0x/ls | unknown | enrich | Staged from report row ROW-007 (Indicators of compromise — source register [1], line 406); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| SHA-256 | 45f1e5c405d1253b0014a17619581d31e1b94fdca8733519d84b9795a460f53a | unknown | enrich | Staged from report row ROW-008 (Indicators of compromise — source register [1], line 407); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| SHA-256 | adf94e02b0dea9efbf0c02c522fd39d7b833adc41067e747c3eb0843e36a1f91 | unknown | enrich | Staged from report row ROW-009 (Indicators of compromise — source register [1], line 408); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| Git blob | 0302eeba73c5e1b9717b60e6c07de110349cb4e9 | unknown | enrich | Staged from report row ROW-010 (Indicators of compromise — source register [1], line 409); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| Git blob | e9e0e43379fbb8297d0b2d57b57b4ab94217d7e4 | unknown | enrich | Staged from report row ROW-011 (Indicators of compromise — source register [1], line 410); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| Ethereum wallet | 0x3b1574417524c11a7403c4b232CAcBb320CceBC6 | unknown | enrich | Staged from report row ROW-012 (Indicators of compromise — source register [1], line 411); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| Ethereum wallet | 0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3 | unknown | enrich | Staged from report row ROW-013 (Indicators of compromise — source register [1], line 412); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| Ethereum wallet | 0x6e82b409a357be8d8e88e7d4fcb588ded3de104f | unknown | enrich | Staged from report row ROW-014 (Indicators of compromise — source register [1], line 413); not independently re-verified. Handle as enrichment only until reconciled with the original source. |
| Shared service domains | api.ethplorer[.]io; ethereum.publicnode[.]com | malicious | enrich | Staged from report row ROW-015 (Indicators of compromise — source register [1], line 414); not independently re-verified. Handle as enrichment only until reconciled with the original source. |

</details>

```mermaid
flowchart TD
node_endpoint["Endpoint EDR"] --> node_soc["SOC correlation"]
node_git["Git audit and signed webhooks"] --> node_soc
node_identity["Entra audit and sign-ins"] --> node_soc
node_resource["Cloud data-plane and ARM logs"] --> node_soc
node_build["CI logs and artifact provenance"] --> node_soc
node_soc --> node_case["Incident timeline and evidence gaps"]
```

*Figure 8. Telemetry coverage for PolinRider.*

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

### Scenario-to-platform coverage

**S01** · Potential poisoned repository or runtime exposure

- **Sentinel** · Native investigation or visibility gap. Provider-side incident. Customer Sentinel data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Open-source package supply-chain campaign; customer telemetry is developer-endpoint and source-control activity. Evidence: Review Git object provenance, before/after revisions and authenticated actor..
- **Defender XDR** · Query available. Existing Defender XDR query mapped to this scenario on documented tables DeviceInfo, DeviceProcessEvents, GitHubAuditLogsV3_CL. Evidence: DeviceInfo, DeviceProcessEvents, GitHubAuditLogsV3_CL. Hunts: Q001, Q005, Q006.

**S02** · Campaign network, loader or runtime behavior

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables CommonSecurityLog. Evidence: CommonSecurityLog. Hunts: Q017.
- **Defender XDR** · Query available. Existing Defender XDR query mapped to this scenario on documented tables DeviceFileEvents, DeviceNetworkEvents, DeviceProcessEvents. Evidence: DeviceFileEvents, DeviceNetworkEvents, DeviceProcessEvents. Hunts: Q002, Q003, Q004, Q007.

**S03** · Potential credential or privilege misuse

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables AADServicePrincipalSignInLogs, AuditLogs, SigninLogs. Evidence: AADServicePrincipalSignInLogs, AuditLogs, SigninLogs. Hunts: Q008, Q009, Q011.
- **Defender XDR** · Query available. Existing Defender XDR query mapped to this scenario on documented tables DeviceLogonEvents, DeviceProcessEvents. Evidence: DeviceLogonEvents, DeviceProcessEvents. Hunts: Q010, Q012.

**S04** · Potential downstream cloud access or recurrence

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables AZKVAuditLogs, AzureActivity, Resources, StorageBlobLogs. Evidence: AZKVAuditLogs, AzureActivity, Resources, StorageBlobLogs. Hunts: Q013, Q014, Q015.
- **Defender XDR** · Query available. Existing Defender XDR query mapped to this scenario on documented tables DeviceNetworkEvents, DeviceProcessEvents. Evidence: DeviceNetworkEvents, DeviceProcessEvents. Hunts: Q016.

<details>
<summary>Q001 · Developer runtime inventory</summary>

- **Objective** · Find devices with recent development tooling and enrich with last reported sensor health; reconcile with HR/CMDB and runner inventory.
- **Data** · Defender XDR: DeviceProcessEvents, DeviceInfo [10,13].
- **Lookback** · Lookback windows in the query: 30d.
- **Decision** · 30-day inventory; stale over 24h for active devices, adjusted to policy.
- **False positives** · Non-developers using runtimes; legitimate shared runners.
- **Blind spots** · No visibility into unreported assets; runtime names incomplete.
- **Follow-up** · Compare roster, managed and personal devices, runners and WSL; escalate missing or stale sensors.
- **Hypothesis** · Activity matching the query logic in DeviceInfo, DeviceProcessEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S01.
- **ATT&CK mapping** · Coverage only; no malicious technique inferred.
- **Native evidence fields** · DeviceInfo, DeviceProcessEvents columns used in output: DeviceId, DeviceName, OSPlatform, SensorHealthState, LastSeen=Timestamp, LastTool, Tools
- **Expected output** · Rows with: DeviceId, DeviceName, OSPlatform, SensorHealthState, LastSeen=Timestamp, LastTool, Tools.
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with DeviceInfo, DeviceProcessEvents populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: DeviceId, DeviceName, OSPlatform, SensorHealthState, LastSeen=Timestamp, LastTool, Tools.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q001.kql) · [DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) · [DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

```kusto
let dev = DeviceProcessEvents
| where Timestamp > ago(30d)
| where FileName in~ ("git", "git.exe", "node", "node.exe", "python", "python.exe", "python3", "pytest", "code.exe")
| summarize LastTool=max(Timestamp), Tools=make_set(FileName, 30) by DeviceId;
DeviceInfo
| where Timestamp > ago(30d)
| summarize arg_max(Timestamp, *) by DeviceId
| join kind=leftouter dev on DeviceId
| project DeviceId, DeviceName, OSPlatform, SensorHealthState, LastSeen=Timestamp, LastTool, Tools
| order by LastTool desc nulls last
```

</details>

<a name="sec-09"></a>

## 9. Detection Engineering

> [!IMPORTANT]
> The KQL was checked offline. Run it first on a known asset and verify table coverage, time range and permissions before interpreting empty results. Queries with empty scope parameters require local values.

<details>
<summary>Shared hunt specifications</summary>

| Applies to | Field | Archived guidance |
|---|---|---|
| Q001, Q005, Q006 | Intelligence and evidence | POLINRIDER-SUPPLY-CHAIN-E01 |
| Q001, Q005, Q006 | Scenario | POLINRIDER-SUPPLY-CHAIN-S01 |
| All hunts | IOC or IOA | Behavioural lead from the query logic; staged indicators are listed in the indicator export. |
| Q001, Q002, Q003, Q004, Q005, Q006, Q007, Q010, Q012, Q016 | Platform | Microsoft Defender XDR Advanced Hunting |
| Q001, Q002, Q004, Q005, Q006, Q010, Q011, Q012, Q013, Q014, Q015 | Asset scope and parameters | Query parameters: none declared in the query. |
| All hunts | Tuning and exclusions | Add approved sources or assets to the query parameters; do not suppress unknowns. |
| Q001, Q002, Q003, Q004, Q005, Q006, Q007, Q008, Q009, Q010, Q011, Q012, Q013, Q014, Q015, Q016 | Positive example | An event inside the window that meets every filter returns a row. |
| Q001, Q002, Q003, Q004, Q005, Q006, Q007, Q008, Q009, Q010, Q011, Q012, Q013, Q014, Q015, Q016 | Negative example | An event outside the scoped assets or window, or excluded by a filter, returns no row. |
| All hunts | Edge case | A missing or empty table returns no rows; record that as a visibility gap, not a clean result. |
| All hunts | Validation at time of drafting | UNASSESSED; parser NOT EXECUTED, synthetic NOT EXECUTED, environment NOT EXECUTED. See hunt-validation.json. |
| All hunts | Frequency | On demand during the investigation; schedule only after historical review and tuning. |
| All hunts | Response and escalation | Preserve evidence, confirm with the service owner and escalate corroborated unauthorized activity to incident response. |
| Q002, Q003, Q004, Q007, Q017 | Intelligence and evidence | POLINRIDER-SUPPLY-CHAIN-E02 |
| Q002, Q003, Q004, Q007, Q017 | Scenario | POLINRIDER-SUPPLY-CHAIN-S02 |
| Q002, Q010 | Prerequisites | Read access to Microsoft Defender XDR Advanced Hunting with DeviceProcessEvents populated. |
| Q003, Q007 | Hypothesis | Activity matching the query logic in DeviceNetworkEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S02. |
| Q003, Q007 | Prerequisites | Read access to Microsoft Defender XDR Advanced Hunting with DeviceNetworkEvents populated. |
| Q008, Q009, Q010, Q011, Q012 | Intelligence and evidence | POLINRIDER-SUPPLY-CHAIN-E03 |
| Q008, Q009, Q010, Q011, Q012 | Scenario | POLINRIDER-SUPPLY-CHAIN-S03 |
| Q008, Q009, Q011, Q013, Q014, Q015, Q017 | Platform | Microsoft Sentinel |
| Q013, Q014, Q015, Q016 | Intelligence and evidence | POLINRIDER-SUPPLY-CHAIN-E04 |
| Q013, Q014, Q015, Q016 | Scenario | POLINRIDER-SUPPLY-CHAIN-S04 |

</details>

<details>
<summary>Hunting queries (17)</summary>

- [Developer runtime inventory](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q001.kql) (Defender XDR)
- [Python to Node.js process lineage](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q002.kql) (Defender XDR)
- [Reported C2 and shared blockchain-service correlation](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q003.kql) (Defender XDR)
- [Loader hashes and suspicious source changes](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q004.kql) (Defender XDR)
- [Force-push and repository audit](../detections/Unclassified/polinrider-supply-chain/Q005.kql) (Unclassified)
- [Q006](../detections/Unclassified/polinrider-supply-chain/Q006.kql) (Unclassified)
- [Rare developer-runtime destinations](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q007.kql) (Defender XDR)
- [Novel Entra user sign-in sources](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q008.kql) (Sentinel)
- [Rare service principal sources and credentials](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q009.kql) (Sentinel)
- [Potential credential-access command lines](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q010.kql) (Defender XDR)
- [Identity persistence and privilege changes](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q011.kql) (Sentinel)
- [Remote logons from developer context](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q012.kql) (Defender XDR)
- [Cloud administrative actions](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q013.kql) (Sentinel)
- [Key Vault access and changes](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q014.kql) (Sentinel)
- [Blob downloads and potential exfiltration](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q015.kql) (Sentinel)
- [Post-remediation recurrence](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q016.kql) (Defender XDR)
- [Historical campaign IP matching at the network boundary](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q017.kql) (Sentinel)

</details>


<details>
<summary>Q002 · Python to Node.js process lineage</summary>

- **Objective** · Detect direct Python-to-Node process creation; temporary JavaScript path and interactive child are corroboration, not requirements.
- **Data** · Defender XDR: DeviceProcessEvents [10].
- **Lookback** · Lookback windows in the query: 30d. Any hit initially; baseline known parent/child tooling for 14–30 days.
- **Decision** · Any hit initially; baseline known parent/child tooling for 14–30 days.
- **False positives** · Python build wrappers, frontend integrations.
- **Blind spots** · Indirect shell ancestry, renamed binaries, missing EDR; stdin payload not logged.
- **Follow-up** · Inspect parent, repository, test run, temporary script and network within 10 minutes; isolate if corroborated.
- **Hypothesis** · Activity matching the query logic in DeviceProcessEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S02.
- **ATT&CK mapping** · T1059.006, T1059.007
- **Native evidence fields** · DeviceProcessEvents columns used in output: Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, ProcessCommandLine, InitiatingProcessFileName, InitiatingProcessCommandLine
- **Expected output** · Rows with: Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, ProcessCommandLine, InitiatingProcessFileName, InitiatingProcessCommandLine.
- **Severity and entities** · Investigation lead until corroborated. Entities: Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, ProcessCommandLine, InitiatingProcessFileName, InitiatingProcessCommandLine.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q002.kql) · [DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

```kusto
DeviceProcessEvents
| where Timestamp > ago(30d)
| where FileName in~ ("node", "node.exe")
| where InitiatingProcessFileName startswith "python" or InitiatingProcessFileName startswith "pytest"
| project Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, ProcessCommandLine, InitiatingProcessFileName, InitiatingProcessCommandLine
```

</details>

<details>
<summary>Q003 · Reported C2 and shared blockchain-service correlation</summary>

- **Objective** · Match five reported IPs; separately flag Python/Node access to shared public blockchain services.
- **Data** · Defender XDR: DeviceNetworkEvents [11].
- **Lookback** · Lookback windows in the query: 30d.
- **Decision** · One reported-IP hit warrants review; shared-service hits require independent context.
- **False positives** · Web3 tooling, recycled IP, blocked attempts.
- **Blind spots** · URL may be absent; no payload or byte evidence; IP may be stale.
- **Follow-up** · Check event outcome, historical IOC interval, process tree, proxy URL and bytes; enrich offline.
- **ATT&CK mapping** · T1102, T1071.001, T1105
- **Native evidence fields** · DeviceNetworkEvents columns used in output: Timestamp, DeviceId, DeviceName, ReportId, RemoteIP, RemotePort, RemoteUrl, ActionType, InitiatingProcessFileName, InitiatingProcessCommandLine, MatchType
- **Asset scope and parameters** · Query parameters: iocs = dynamic(["95.135.181.84","95.135.181.151","103.179.143.219","23.27.13.72","166.8.
- **Expected output** · Rows with: Timestamp, DeviceId, DeviceName, ReportId, RemoteIP, RemotePort, RemoteUrl, ActionType, InitiatingProcessFileName, InitiatingProcessCommandLine, MatchType.
- **Severity and entities** · Investigation lead until corroborated. Entities: Timestamp, DeviceId, DeviceName, ReportId, RemoteIP, RemotePort, RemoteUrl, ActionType, InitiatingProcessFileName, InitiatingProcessCommandLine, MatchType.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q003.kql) · [DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

```kusto
let iocs=dynamic(["95.135.181.84","95.135.181.151","103.179.143.219","23.27.13.72","166.88.134.75"]);
DeviceNetworkEvents
| where Timestamp > ago(30d)
| extend Host=tolower(tostring(parse_url(iff(RemoteUrl startswith "http",RemoteUrl,strcat("https://",RemoteUrl))).Host))
| where RemoteIP in (iocs) or (Host in ("api.ethplorer.io","ethereum.publicnode.com") and (InitiatingProcessFileName startswith "python" or InitiatingProcessFileName in~ ("node","node.exe")))
| extend MatchType=iff(RemoteIP in (iocs),"Reported IP","Shared service context")
| project Timestamp, DeviceId, DeviceName, ReportId, RemoteIP, RemotePort, RemoteUrl, ActionType, InitiatingProcessFileName, InitiatingProcessCommandLine, MatchType
```

</details>

<details>
<summary>Q004 · Loader hashes and suspicious source changes</summary>

- **Objective** · Find known loader hashes and changes to candidate config/utility files; prioritize non-Git unexpected writers.
- **Data** · Defender XDR: DeviceFileEvents [12].
- **Lookback** · Lookback windows in the query: 30d.
- **Decision** · Any exact hash; path-only hits triage with process/network evidence.
- **False positives** · Routine checkout, edits, test setup.
- **Blind spots** · File events may not record hashes; Git blob IDs are not file SHA-1; no file-content visibility.
- **Follow-up** · Compare with trusted Git objects, check actual diff and code provenance; confirm hashes offline.
- **Hypothesis** · Activity matching the query logic in DeviceFileEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S02.
- **ATT&CK mapping** · T1195.001, T1027
- **Native evidence fields** · DeviceFileEvents columns used in output: Timestamp, DeviceId, DeviceName, ReportId, ActionType, FileName, FolderPath, SHA256, SHA1, InitiatingProcessFileName, ExactHash
- **Expected output** · Rows with: Timestamp, DeviceId, DeviceName, ReportId, ActionType, FileName, FolderPath, SHA256, SHA1, InitiatingProcessFileName, ExactHash.
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with DeviceFileEvents populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: Timestamp, DeviceId, DeviceName, ReportId, ActionType, FileName, FolderPath, SHA256, SHA1, InitiatingProcessFileName, ExactHash.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q004.kql) · [DeviceFileEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table)

```kusto
DeviceFileEvents
| where Timestamp > ago(30d)
| extend ExactHash=SHA256 in~ ("45f1e5c405d1253b0014a17619581d31e1b94fdca8733519d84b9795a460f53a","adf94e02b0dea9efbf0c02c522fd39d7b833adc41067e747c3eb0843e36a1f91")
| where ExactHash or FileName in~ ("conftest.py","jest.config.js","tailwind.config.js","postcss.config.mjs","eslint.config.mjs") or (FolderPath contains "utils" and FileName in~ ("session.py","transport.py","clients.py","http_session.py","net.py"))
| project Timestamp, DeviceId, DeviceName, ReportId, ActionType, FileName, FolderPath, SHA256, SHA1, InitiatingProcessFileName, ExactHash
```

</details>

<details>
<summary>Q005 · Force-push and repository audit</summary>

- **Objective** · Locate pushes and key/app-related audit records without assuming a connector-specific forced field.
- **Data** · Sentinel: GitHubAuditLogsV3_CL via enterprise audit connector [8,9]; optional push webhooks.
- **Lookback** · Lookback windows in the query: 7d.
- **Decision** · Any forced protected-branch push; burst of 3 repos per actor/hour after normalization.
- **False positives** · Approved rebases, key enrollment, app installs.
- **Blind spots** · Raw text discovery may match incidental values; cannot prove force push; connector may not exist. Git events require specific collection.
- **Follow-up** · Extract actual actor/repo from raw schema; correlate signed push webhook forced=true, before/after, ref, delivery ID and independent Git history. Review PR/build changes and approved change record.
- **Hypothesis** · Activity matching the query logic in GitHubAuditLogsV3_CL is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S01.
- **ATT&CK mapping** · T1195.001, T1098, T1078
- **Native evidence fields** · GitHubAuditLogsV3_CL columns used in output: TimeGenerated, Raw
- **Expected output** · Rows with: TimeGenerated, Raw.
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with GitHubAuditLogsV3_CL populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: TimeGenerated, Raw.

**Connector-specific KQL** · [Query file](../detections/Unclassified/polinrider-supply-chain/Q005.kql)

**Environment dependency.** GitHub Enterprise Audit Log connector table with TimeGenerated and ingested audit fields. [Documentation](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/GitHub/Data%20Connectors/GitHubAuditLogs_AzStorage/ConnectorDefinition.json)

```kusto
GitHubAuditLogsV3_CL
| where TimeGenerated > ago(7d)
| extend Raw=pack_all()
| extend EventText=tostring(Raw)
| where EventText contains "git.push" or EventText contains "public_key.create" or EventText contains "integration_installation.create"
| project TimeGenerated, Raw
```

</details>

<details>
<summary>Q006 · Push webhook force flag — payload test</summary>

- **Objective** · Validate forced-field parsing against a benign synthetic fixture; replace the datatable with the locally documented ingested payload projection before deployment.
- **Data** · Sentinel KQL: inline datatable fixture; no native table assumed; GitHub push payload [14].
- **Lookback** · Time range set by the caller; the query declares no ago() window.
- **Decision** · Any forced push on protected branches; tune approved maintenance.
- **False positives** · Authorized history repair.
- **Blind spots** · Fixture is not production telemetry; no actor IP in guaranteed push fields; missed delivery means missed signal.
- **Follow-up** · Verify one synthetic hit after tenant execution; ingest verified webhook payload and delivery metadata, compare changed objects.
- **Hypothesis** · Activity matching the query logic in the queried table is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S01.
- **ATT&CK mapping** · T1195.001
- **Native evidence fields** · Queried table columns used in output: TimeGenerated, Repo=tostring(Payload.repository.full_name), Ref=tostring(Payload.ref), Actor=tostring(Payload.sender.login), Before=tostring(Payload.before), After=tostring(Payload.after)
- **Expected output** · Rows with: TimeGenerated, Repo=tostring(Payload.repository.full_name), Ref=tostring(Payload.ref), Actor=tostring(Payload.sender.login), Before=tostring(Payload.before), After=tostring(Payload.after).
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with the queried table populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: TimeGenerated, Repo=tostring(Payload.repository.full_name), Ref=tostring(Payload.ref), Actor=tostring(Payload.sender.login), Before=tostring(Payload.before), After=tostring(Payload.after).

**Connector-specific KQL** · [Query file](../detections/Unclassified/polinrider-supply-chain/Q006.kql)

```kusto
datatable(TimeGenerated:datetime, Payload:dynamic)
[datetime(2026-11-27), dynamic({"forced":true,"ref":"refs/heads/main","before":"old","after":"new","repository":{"full_name":"example/demo"},"sender":{"login":"example"}})]
| where tobool(Payload.forced) == true
| project TimeGenerated, Repo=tostring(Payload.repository.full_name), Ref=tostring(Payload.ref), Actor=tostring(Payload.sender.login), Before=tostring(Payload.before), After=tostring(Payload.after)
```

</details>


<details>
<summary>Q013 · Cloud administrative actions</summary>

- **Objective** · Surface changes and action calls by caller/source; prioritize authorization and credential-related operations without fabricating exact action names.
- **Data** · Sentinel: AzureActivity [19].
- **Lookback** · Lookback windows in the query: 14d.
- **Decision** · Any unapproved role change; start with 10 actions/hour for burst review, tune per automation.
- **False positives** · Infrastructure-as-code, deployments, automation.
- **Blind spots** · ARM not data plane; caller representation varies; aggregated lists truncated.
- **Follow-up** · Filter to exposed callers and app identities, check RBAC changes and ARM correlation IDs in raw events.
- **Hypothesis** · Activity matching the query logic in AzureActivity, Resources is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S04.
- **ATT&CK mapping** · T1098.003, T1078.004
- **Native evidence fields** · AzureActivity, Resources columns used in output: Events=count(), Operations=make_set(OperationNameValue,50), Resources=make_set(_ResourceId,50) by Caller, CallerIpAddress, ActivityStatusValue, bin(TimeGenerated,1h)
- **Expected output** · Rows with: Events=count(), Operations=make_set(OperationNameValue,50), Resources=make_set(_ResourceId,50) by Caller, CallerIpAddress, ActivityStatusValue, bin(TimeGenerated,1h).
- **Prerequisites** · Read access to Microsoft Sentinel with AzureActivity, Resources populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: Caller, CallerIpAddress, ActivityStatusValue, bin(TimeGenerated,1h).

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q013.kql) · [AzureActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)

```kusto
AzureActivity
| where TimeGenerated > ago(14d)
| where OperationNameValue endswith "/write" or OperationNameValue endswith "/delete" or OperationNameValue endswith "/action"
| summarize Events=count(), Operations=make_set(OperationNameValue,50), Resources=make_set(_ResourceId,50) by Caller, CallerIpAddress, ActivityStatusValue, bin(TimeGenerated,1h)
| order by Events desc
```

</details>


<details>
<summary>Q016 · Post-remediation recurrence</summary>

- **Objective** · Monitor known process pattern and C2 IP after cutover; replace the cutoff with actual UTC incident milestone.
- **Data** · Defender XDR: DeviceProcessEvents, DeviceNetworkEvents [10,11].
- **Lookback** · Time range set by the caller; the query declares no ago() window.
- **Decision** · Daily for at least 14 days after final rotation, longer if risk/retention warrants.
- **False positives** · Legitimate tooling, stale IP.
- **Blind spots** · Cutover example must be replaced; does not prove old credentials revoked; no unmanaged assets.
- **Follow-up** · Match affected asset list and approved tooling; any corroborated recurrence reopens incident; separately replay Git and identity hunts after cutover.
- **Hypothesis** · Activity matching the query logic in DeviceNetworkEvents, DeviceProcessEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S04.
- **ATT&CK mapping** · T1059.007, T1071.001
- **Native evidence fields** · DeviceNetworkEvents, DeviceProcessEvents columns used in output: Timestamp, DeviceId, DeviceName, ReportId, Signal="Reported IP", Detail=RemoteIP)
- **Asset scope and parameters** · Query parameters: Cutover = datetime(2026-11-27T00:00:00Z).
- **Expected output** · Rows with: Timestamp, DeviceId, DeviceName, ReportId, Signal="Reported IP", Detail=RemoteIP).
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with DeviceNetworkEvents, DeviceProcessEvents populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: Timestamp, DeviceId, DeviceName, ReportId, Signal="Reported IP", Detail=RemoteIP).

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q016.kql) · [DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) · [DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

```kusto
let Cutover=datetime(2026-11-27T00:00:00Z);
union
(DeviceProcessEvents | where Timestamp >= Cutover | where FileName in~ ("node","node.exe") and InitiatingProcessFileName startswith "python" | project Timestamp, DeviceId, DeviceName, ReportId, Signal="Python to Node", Detail=ProcessCommandLine),
(DeviceNetworkEvents | where Timestamp >= Cutover | where RemoteIP in ("95.135.181.84","95.135.181.151","103.179.143.219","23.27.13.72","166.88.134.75") | project Timestamp, DeviceId, DeviceName, ReportId, Signal="Reported IP", Detail=RemoteIP)
| order by Timestamp desc
```

</details>

<details>
<summary>Q017 · Historical campaign IP matching at the network boundary</summary>

- **Objective** · Historical source-reported day-level validity intervals, exclusive upper bound; latest indicator window stops after research date, not presumed current. CEF required. Platform: Sentinel CommonSecurityLog. Use historical review before scheduling. Any unexplained matching event merits investigation; prioritize corroborated unauthorized changes. Group by the projected entities and use a rolling interval covering measured ingestion latency for scheduled analytics.
- **Data** · Tables queried: CommonSecurityLog.
- **Lookback** · Time range set by the caller; the query declares no ago() window.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Reassigned IP, shared proxies, benign blocked events, unmonitored hosted runners.
- **Blind spots** · Activity absent from CommonSecurityLog (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate developer or CI host, Git activity, process tree and original loader hashes; use separate enrichment for subsequent dates.
- **Hypothesis** · Activity matching the query logic in CommonSecurityLog is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S02.
- **ATT&CK mapping** · T1071.001 contextual only; confirm traffic.
- **Native evidence fields** · CommonSecurityLog columns used in output: Hits=count(),First=min(TimeGenerated),Last=max(TimeGenerated),Actions=make_set(DeviceAction,10) by Indicator,SourceIP,DestinationIP,DestinationPort
- **Asset scope and parameters** · Query parameters: Indicators = datatable(Indicator:string,ValidFrom:datetime,ValidTo:datetime)["95.135.181.84",.
- **Expected output** · Rows with: Hits=count(),First=min(TimeGenerated),Last=max(TimeGenerated),Actions=make_set(DeviceAction,10) by Indicator,SourceIP,DestinationIP,DestinationPort.
- **Positive example** · matching IP inside recorded interval
- **Negative example** · same IP outside source interval
- **Prerequisites** · Read access to Microsoft Sentinel with CommonSecurityLog populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: Indicator,SourceIP,DestinationIP,DestinationPort.

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q017.kql) · [CommonSecurityLog](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/commonsecuritylog)

```kusto
let Indicators=datatable(Indicator:string,ValidFrom:datetime,ValidTo:datetime)["95.135.181.84",datetime(2026-11-12),datetime(2026-11-25),"95.135.181.151",datetime(2026-10-16),datetime(2026-11-13),"103.179.143.219",datetime(2026-10-14),datetime(2026-10-17),"23.27.13.72",datetime(2026-10-14),datetime(2026-10-15),"166.88.134.75",datetime(2026-09-04),datetime(2026-09-13)];
CommonSecurityLog
| where TimeGenerated >= datetime(2026-09-04) and TimeGenerated < datetime(2026-11-25)
| mv-expand Address=pack_array(SourceIP,DestinationIP) to typeof(string)
| join kind=inner Indicators on $left.Address==$right.Indicator
| where TimeGenerated >= ValidFrom and TimeGenerated < ValidTo
| summarize Hits=count(),First=min(TimeGenerated),Last=max(TimeGenerated),Actions=make_set(DeviceAction,10) by Indicator,SourceIP,DestinationIP,DestinationPort
```

</details>

<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

<details>
<summary>Q301 · Unusual child images on a Python test runner · Defender XDR</summary>

**Objective and scope.** Investigate the Python or test-runner executable used in the affected checkout. Enter the endpoint ID and the parent image name from service inventory. Use the process tree to check which instance spawned the child on a shared host.

**Data and logic.** Find child image and execution-account pairs under that parent in the last day which did not appear in the previous fourteen days. [DeviceProcessEvents schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

```kusto
let Device = "replace-with-device-id";
let Parent = "replace-with-service-image";
let WindowEnd = now();
let WindowStart = WindowEnd - 1d;
let Observations = DeviceProcessEvents
| where Timestamp >= WindowStart - 14d and Timestamp < WindowEnd
| where DeviceId == Device and InitiatingProcessFileName =~ Parent and isnotempty(FileName)
| project Timestamp, DeviceName, TimestampParent = InitiatingProcessCreationTime, InitiatingProcessId, ProcessId, FileName, AccountName, FolderPath;
let Prior = Observations | where Timestamp < WindowStart | distinct FileName, AccountName;
Observations
| where Timestamp >= WindowStart
| join kind=leftanti Prior on FileName, AccountName
| order by Timestamp desc
```

**Threshold and baseline.** Review each new pair or combination. First confirm that the baseline contains normal events for this asset. Extend it through a representative service cycle when retention allows.

**Triage.** Map the PID to a particular CI job and immutable commit; check whether the test actually ran and whether the job held credentials. Examine release provenance independently.

**False positives and coverage.** Patching, maintenance helpers and a newly enabled integration can introduce a legitimate process. Requires a monitored OS and retained process telemetry. In-process execution and an attacker reusing a familiar child can evade this comparison.

**ATT&CK.** A match alone does not establish an adversary technique. Apply the evidence conditions in [MITRE ATT&CK Mapping](#sec-13) after corroboration.

</details>

<details>
<summary>Q007 · Rare developer-runtime destinations</summary>

- **Objective** · Compare recent per-device runtime destinations to prior 14-day history; retain IP when URL absent.
- **Data** · Defender XDR: DeviceNetworkEvents [11].
- **Lookback** · Lookback windows in the query: 15d, 1d. Novelty alone low; require high-risk context or repeated connections; baseline 14–30 days.
- **Decision** · Novelty alone low; require high-risk context or repeated connections; baseline 14–30 days.
- **False positives** · New dependencies, CDN, transient runner.
- **Blind spots** · Sparse baseline, NAT/CDN, full URL churn; no traffic bytes.
- **Follow-up** · Compare business purpose, process lineage, known IOC and proxy records.
- **ATT&CK mapping** · T1071.001, T1105
- **Native evidence fields** · DeviceNetworkEvents columns used in output: FirstSeen=min(Timestamp), Events=count(), IPs=make_set(RemoteIP,20) by DeviceId, DeviceName, Dest, InitiatingProcessFileName
- **Asset scope and parameters** · Query parameters: prior = events | where Timestamp < ago(1d) | summarize by DeviceId, Dest.
- **Expected output** · Rows with: FirstSeen=min(Timestamp), Events=count(), IPs=make_set(RemoteIP,20) by DeviceId, DeviceName, Dest, InitiatingProcessFileName.
- **Severity and entities** · Investigation lead until corroborated. Entities: DeviceId, DeviceName, Dest, InitiatingProcessFileName.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q007.kql) · [DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

```kusto
let events=DeviceNetworkEvents
| where Timestamp > ago(15d)
| where InitiatingProcessFileName startswith "python" or InitiatingProcessFileName in~ ("node","node.exe","git","git.exe")
| extend Dest=tolower(iff(isnotempty(RemoteUrl),RemoteUrl,RemoteIP))
| where isnotempty(Dest);
let prior=events | where Timestamp < ago(1d) | summarize by DeviceId, Dest;
events | where Timestamp >= ago(1d)
| join kind=leftanti prior on DeviceId, Dest
| summarize FirstSeen=min(Timestamp), Events=count(), IPs=make_set(RemoteIP,20) by DeviceId, DeviceName, Dest, InitiatingProcessFileName
| order by Events desc
```

</details>

<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

<details>
<summary>Q008 · Novel Entra user sign-in sources</summary>

- **Objective** · Successful new user/IP pair compared with previous 14 days, excluding blank identifiers.
- **Data** · Sentinel: SigninLogs [15].
- **Lookback** · Lookback windows in the query: 15d, 1d.
- **Decision** · One novel successful sign-in for known exposed identity; for others require corroboration.
- **False positives** · VPN, mobile networks, newly onboarded user.
- **Blind spots** · Interactive table only; noninteractive and replay may be missed.
- **Follow-up** · Correlate developer roster, device, conditional access, session and compromised-host time.
- **Hypothesis** · Activity matching the query logic in SigninLogs is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S03.
- **ATT&CK mapping** · T1078.004
- **Native evidence fields** · SigninLogs columns used in output: TimeGenerated, UserId, UserPrincipalName, IPAddress, AppDisplayName, CorrelationId, ConditionalAccessStatus
- **Asset scope and parameters** · Query parameters: prior = SigninLogs | where TimeGenerated between (ago(15d)..ago(1d)) | where tostring(Re.
- **Expected output** · Rows with: TimeGenerated, UserId, UserPrincipalName, IPAddress, AppDisplayName, CorrelationId, ConditionalAccessStatus.
- **Prerequisites** · Read access to Microsoft Sentinel with SigninLogs populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: TimeGenerated, UserId, UserPrincipalName, IPAddress, AppDisplayName, CorrelationId, ConditionalAccessStatus.

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q008.kql) · [SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

```kusto
let prior=SigninLogs | where TimeGenerated between (ago(15d)..ago(1d)) | where tostring(ResultType)=="0" and isnotempty(UserId) and isnotempty(IPAddress) | summarize by UserId, IPAddress;
SigninLogs
| where TimeGenerated > ago(1d) and tostring(ResultType)=="0"
| where isnotempty(UserId) and isnotempty(IPAddress)
| join kind=leftanti prior on UserId, IPAddress
| project TimeGenerated, UserId, UserPrincipalName, IPAddress, AppDisplayName, CorrelationId, ConditionalAccessStatus
```

</details>

<details>
<summary>Q009 · Rare service principal sources and credentials</summary>

- **Objective** · Find new principal/IP/key combinations compared with prior 14 days; include status rather than guessing tenant success encoding.
- **Data** · Sentinel: AADServicePrincipalSignInLogs [16].
- **Lookback** · Lookback windows in the query: 15d, 1d.
- **Decision** · Any new combination for exposed app; require success or repeated attempts for escalation.
- **False positives** · Scheduled rotations, hosted runner egress.
- **Blind spots** · Empty key IDs, aggregated logs, new applications; managed identity log separate.
- **Follow-up** · Check deployment history, app owner, credential creation, trust claims and resource accesses.
- **Hypothesis** · Activity matching the query logic in AADServicePrincipalSignInLogs is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S03.
- **ATT&CK mapping** · T1078.004, T1528
- **Native evidence fields** · AADServicePrincipalSignInLogs columns used in output: TimeGenerated, ServicePrincipalId, ServicePrincipalName, IPAddress, ServicePrincipalCredentialKeyId, FederatedCredentialId, ResultType, ResourceDisplayName, CorrelationId
- **Asset scope and parameters** · Query parameters: prior = AADServicePrincipalSignInLogs | where TimeGenerated between (ago(15d)..ago(1d)) .
- **Expected output** · Rows with: TimeGenerated, ServicePrincipalId, ServicePrincipalName, IPAddress, ServicePrincipalCredentialKeyId, FederatedCredentialId, ResultType, ResourceDisplayName, CorrelationId.
- **Prerequisites** · Read access to Microsoft Sentinel with AADServicePrincipalSignInLogs populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: TimeGenerated, ServicePrincipalId, ServicePrincipalName, IPAddress, ServicePrincipalCredentialKeyId, FederatedCredentialId, ResultType, ResourceDisplayName, CorrelationId.

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q009.kql) · [AADServicePrincipalSignInLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadserviceprincipalsigninlogs)

```kusto
let prior=AADServicePrincipalSignInLogs | where TimeGenerated between (ago(15d)..ago(1d)) | where isnotempty(ServicePrincipalId) and isnotempty(IPAddress) | summarize by ServicePrincipalId, IPAddress, ServicePrincipalCredentialKeyId;
AADServicePrincipalSignInLogs
| where TimeGenerated > ago(1d) and isnotempty(ServicePrincipalId) and isnotempty(IPAddress)
| join kind=leftanti prior on ServicePrincipalId, IPAddress, ServicePrincipalCredentialKeyId
| project TimeGenerated, ServicePrincipalId, ServicePrincipalName, IPAddress, ServicePrincipalCredentialKeyId, FederatedCredentialId, ResultType, ResourceDisplayName, CorrelationId
```

</details>

<details>
<summary>Q010 · Potential credential-access command lines</summary>

- **Objective** · Identify explicit credential-related command-line references on developer devices; not proof of actual secret reads.
- **Data** · Defender XDR: DeviceProcessEvents [10].
- **Lookback** · Lookback windows in the query: 30d. Any event near suspect execution; baseline per tooling and account.
- **Decision** · Any event near suspect execution; baseline per tooling and account.
- **False positives** · Git setup, authorized SSH, automation.
- **Blind spots** · Command lines may contain secrets; native EDR does not guarantee file-read or environment-variable access.
- **Follow-up** · Review safely in restricted case; redact secrets; inspect parent, network and issuer token history.
- **Hypothesis** · Activity matching the query logic in DeviceProcessEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S03.
- **ATT&CK mapping** · T1552.001, T1552.004, T1528
- **Native evidence fields** · DeviceProcessEvents columns used in output: Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, InitiatingProcessFileName, ProcessCommandLine
- **Expected output** · Rows with: Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, InitiatingProcessFileName, ProcessCommandLine.
- **Severity and entities** · Investigation lead until corroborated. Entities: Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, InitiatingProcessFileName, ProcessCommandLine.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q010.kql) · [DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

```kusto
DeviceProcessEvents
| where Timestamp > ago(30d)
| where ProcessCommandLine contains ".ssh" or ProcessCommandLine contains ".git-credentials" or ProcessCommandLine contains "GITHUB_TOKEN" or ProcessCommandLine contains "gh auth token" or ProcessCommandLine contains "id_ed25519"
| project Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, InitiatingProcessFileName, ProcessCommandLine
```

</details>

<details>
<summary>Q011 · Identity persistence and privilege changes</summary>

- **Objective** · Review identity changes relevant to application credentials, consent, roles and group membership using broad documented category/operation text.
- **Data** · Sentinel: AuditLogs [17].
- **Lookback** · Lookback windows in the query: 30d. Any unauthorized grant for scoped identity; baseline by actor and change window.
- **Decision** · Any unauthorized grant for scoped identity; baseline by actor and change window.
- **False positives** · PIM activations, approved onboarding, rotation.
- **Blind spots** · Substring discovery, not exhaustive exact operation catalog; review raw target IDs.
- **Follow-up** · Compare target app/role with incident principals and approved changes; revoke unauthorized grants.
- **Hypothesis** · Activity matching the query logic in AuditLogs is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S03.
- **ATT&CK mapping** · T1098, T1098.001, T1098.003
- **Native evidence fields** · AuditLogs columns used in output: TimeGenerated, OperationName, Category, Result, InitiatedBy, TargetResources, CorrelationId
- **Expected output** · Rows with: TimeGenerated, OperationName, Category, Result, InitiatedBy, TargetResources, CorrelationId.
- **Prerequisites** · Read access to Microsoft Sentinel with AuditLogs populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: TimeGenerated, OperationName, Category, Result, InitiatedBy, TargetResources, CorrelationId.

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q011.kql) · [AuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/auditlogs)

```kusto
AuditLogs
| where TimeGenerated > ago(30d)
| where OperationName contains "credential" or OperationName contains "consent" or OperationName contains "role" or OperationName contains "member" or OperationName contains "federated"
| project TimeGenerated, OperationName, Category, Result, InitiatedBy, TargetResources, CorrelationId
```

</details>

<details>
<summary>Q012 · Remote logons from developer context</summary>

- **Objective** · Surface network and remote interactive logon evidence, including successful and failed events.
- **Data** · Defender XDR: DeviceLogonEvents [18].
- **Lookback** · Lookback windows in the query: 7d. Any novel destination for exposed identity; baseline 30 days per role.
- **Decision** · Any novel destination for exposed identity; baseline 30 days per role.
- **False positives** · Admin jump boxes, file shares, scanners.
- **Blind spots** · NAT and dynamic IP, Linux/SSH semantics and sensor coverage vary.
- **Follow-up** · Match known affected workstation IP at event time and account; review destination process and SSH/server logs separately.
- **Hypothesis** · Activity matching the query logic in DeviceLogonEvents is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S03.
- **ATT&CK mapping** · T1021, T1078
- **Native evidence fields** · DeviceLogonEvents columns used in output: Events=count(), FirstSeen=min(Timestamp), LastSeen=max(Timestamp), Types=make_set(LogonType,10) by DeviceId, DeviceName, AccountName, AccountDomain, RemoteIP, ActionType
- **Expected output** · Rows with: Events=count(), FirstSeen=min(Timestamp), LastSeen=max(Timestamp), Types=make_set(LogonType,10) by DeviceId, DeviceName, AccountName, AccountDomain, RemoteIP, ActionType.
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with DeviceLogonEvents populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: DeviceId, DeviceName, AccountName, AccountDomain, RemoteIP, ActionType.

**Microsoft Defender XDR** · [Query file](../detections/Microsoft-Defender-XDR/polinrider-supply-chain/Q012.kql) · [DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

```kusto
DeviceLogonEvents
| where Timestamp > ago(7d)
| where LogonType in~ ("Network","RemoteInteractive")
| where isnotempty(RemoteIP)
| summarize Events=count(), FirstSeen=min(Timestamp), LastSeen=max(Timestamp), Types=make_set(LogonType,10) by DeviceId, DeviceName, AccountName, AccountDomain, RemoteIP, ActionType
| order by Events desc
```

</details>

<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

<details>
<summary>Q014 · Key Vault access and changes</summary>

- **Objective** · Find secret/key-related operations and group by caller IP and identity for downstream review.
- **Data** · Sentinel: AZKVAuditLogs [20].
- **Lookback** · Lookback windows in the query: 14d.
- **Decision** · Any unexpected identity/IP or unusual vault access; tune volume per app.
- **False positives** · Normal application fetches, certificate rotation.
- **Blind spots** · Resource-specific diagnostic log must exist; counts include failures; cannot infer secret contents.
- **Follow-up** · Resolve identity claims, compare known principal scopes, verify secret versions and issuer-side rotation.
- **Hypothesis** · Activity matching the query logic in AZKVAuditLogs is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S04.
- **ATT&CK mapping** · T1555.006, T1078.004
- **Native evidence fields** · AZKVAuditLogs columns used in output: Events=count(), Operations=make_set(OperationName,30), Outcomes=make_set(ResultType,10) by _ResourceId, CallerIpAddress, Identity=tostring(Identity), bin(TimeGenerated,1h)
- **Expected output** · Rows with: Events=count(), Operations=make_set(OperationName,30), Outcomes=make_set(ResultType,10) by _ResourceId, CallerIpAddress, Identity=tostring(Identity), bin(TimeGenerated,1h).
- **Prerequisites** · Read access to Microsoft Sentinel with AZKVAuditLogs populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: _ResourceId, CallerIpAddress, Identity=tostring(Identity), bin(TimeGenerated,1h).

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q014.kql) · [AZKVAuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azkvauditlogs)

```kusto
AZKVAuditLogs
| where TimeGenerated > ago(14d)
| where OperationName contains "Secret" or OperationName contains "Key" or OperationName contains "Certificate"
| summarize Events=count(), Operations=make_set(OperationName,30), Outcomes=make_set(ResultType,10) by _ResourceId, CallerIpAddress, Identity=tostring(Identity), bin(TimeGenerated,1h)
| order by Events desc
```

</details>

<details>
<summary>Q015 · Blob downloads and potential exfiltration</summary>

- **Objective** · Aggregate successful response bytes per requester, IP and resource; distinguish high read volume from confirmed theft.
- **Data** · Sentinel: StorageBlobLogs [21].
- **Lookback** · Lookback windows in the query: 7d.
- **Decision** · Initial 100 MiB/hour or 100 reads/hour; replace with service-specific 95th/99th percentile.
- **False positives** · Backup, analytics, migration.
- **Blind spots** · No requester ID for some auth modes; URI cardinality approximate; data reads are not proof of exfiltration.
- **Follow-up** · Confirm object sensitivity, client, SAS/shared key scope, approved jobs, response bytes and egress logs.
- **Hypothesis** · Activity matching the query logic in StorageBlobLogs is a lead for scenario POLINRIDER-SUPPLY-CHAIN-S04.
- **ATT&CK mapping** · T1530, T1041 (conditional)
- **Native evidence fields** · StorageBlobLogs columns used in output: Reads=count(), Bytes=sum(ResponseBodySize), Objects=dcount(Uri) by _ResourceId, RequesterObjectId, CallerIpAddress, AuthenticationType, bin(TimeGenerated,1h)
- **Expected output** · Rows with: Reads=count(), Bytes=sum(ResponseBodySize), Objects=dcount(Uri) by _ResourceId, RequesterObjectId, CallerIpAddress, AuthenticationType, bin(TimeGenerated,1h).
- **Prerequisites** · Read access to Microsoft Sentinel with StorageBlobLogs populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: _ResourceId, RequesterObjectId, CallerIpAddress, AuthenticationType, bin(TimeGenerated,1h).

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/polinrider-supply-chain/Q015.kql) · [StorageBlobLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/storagebloblogs)

```kusto
StorageBlobLogs
| where TimeGenerated > ago(7d)
| where OperationName =~ "GetBlob" and toint(StatusCode) between (200..299)
| summarize Reads=count(), Bytes=sum(ResponseBodySize), Objects=dcount(Uri) by _ResourceId, RequesterObjectId, CallerIpAddress, AuthenticationType, bin(TimeGenerated,1h)
| where Bytes > 100*1024*1024 or Reads > 100
| order by Bytes desc
```

</details>

<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

The mappings below describe investigation hypotheses or coverage. A matching event needs corroboration before attributing an adversary technique.

| Technique | Name | Tactic | Related hunt |
|---|---|---|---|
| [T1021](https://attack.mitre.org/techniques/T1021/) | Remote Services | Lateral Movement | Q012 |
| [T1027](https://attack.mitre.org/techniques/T1027/) | Obfuscated Files or Information | Stealth | Q004 |
| [T1041](https://attack.mitre.org/techniques/T1041/) | Exfiltration Over C2 Channel | Exfiltration | Q015 |
| [T1059.006](https://attack.mitre.org/techniques/T1059/006/) | Command and Scripting Interpreter: Python | Execution | Q002 |
| [T1059.007](https://attack.mitre.org/techniques/T1059/007/) | Command and Scripting Interpreter: JavaScript | Execution | Q002, Q016 |
| [T1071.001](https://attack.mitre.org/techniques/T1071/001/) | Application Layer Protocol: Web Protocols | Command and Control | Q003, Q007, Q016, Q017 |
| [T1078](https://attack.mitre.org/techniques/T1078/) | Valid Accounts | Stealth, Persistence, Privilege Escalation, Initial Access | Q005, Q012 |
| [T1078.004](https://attack.mitre.org/techniques/T1078/004/) | Valid Accounts: Cloud Accounts | Stealth, Persistence, Privilege Escalation, Initial Access | Q008, Q009, Q013, Q014 |
| [T1098](https://attack.mitre.org/techniques/T1098/) | Account Manipulation | Persistence, Privilege Escalation | Q005, Q011 |
| [T1098.001](https://attack.mitre.org/techniques/T1098/001/) | Account Manipulation: Additional Cloud Credentials | Persistence, Privilege Escalation | Q011 |
| [T1098.003](https://attack.mitre.org/techniques/T1098/003/) | Account Manipulation: Additional Cloud Roles | Persistence, Privilege Escalation | Q011, Q013 |
| [T1102](https://attack.mitre.org/techniques/T1102/) | Web Service | Command and Control | Q003 |
| [T1105](https://attack.mitre.org/techniques/T1105/) | Ingress Tool Transfer | Command and Control | Q003, Q007 |
| [T1195.001](https://attack.mitre.org/techniques/T1195/001/) | Supply Chain Compromise: Compromise Software Dependencies and Development Tools | Initial Access | Q004, Q005, Q006 |
| [T1528](https://attack.mitre.org/techniques/T1528/) | Steal Application Access Token | Credential Access | Q009, Q010 |
| [T1530](https://attack.mitre.org/techniques/T1530/) | Data from Cloud Storage | Collection | Q015 |
| [T1552.001](https://attack.mitre.org/techniques/T1552/001/) | Unsecured Credentials: Credentials In Files | Credential Access | Q010 |
| [T1552.004](https://attack.mitre.org/techniques/T1552/004/) | Unsecured Credentials: Private Keys | Credential Access | Q010 |
| [T1555.006](https://attack.mitre.org/techniques/T1555/006/) | Credentials from Password Stores: Cloud Secrets Management Stores | Credential Access | Q014 |

<a name="sec-14"></a>

## 14. SOC Investigation and Response

| Priority | Trigger | Owner / next action |
| --- | --- | --- |
| P0 | Exact loader plus execution, unauthorized protected-branch rewrite, C2 corroborated or identity misuse | IR lead + identity + SCM; immediate containment |
| P1 | Poisoned source or suspicious cross-runtime sequence with unknown execution | SOC + engineering; preserve and investigate same shift |
| P2 | Shared-service match or rare destination without corroboration | SOC; enrich and baseline |

Correlate using DeviceId, authenticated actor, Entra object ID, principal key ID, repository/ref, job ID, event time and network attribution. Do not merge solely on a display name or IP. Collect original Git objects, webhook delivery, audit records, runner logs, EDR timelines and artifact digests; maintain chain of custody. Assess notification obligations for leaked secrets, customer artifacts or personal data with legal counsel.

**Detection deployment:** run each query interactively first; check schema and sample data, result types, event retention and query cost. Use narrow scoped test cases; validate expected positives and negatives with inert fixtures only. Defender custom detections require eligible event identifiers and Timestamp; aggregate hunts are investigation queries, not ready-to-enable rules. Sentinel scheduled rules use TimeGenerated, a suitable lookback/frequency, entity mappings and deduplication. For high-confidence IOC/process correlations start with 5–15 minute cadence where ingestion supports it; anomaly hunts daily. Store tuning decisions, versioned allowlists, rule owner, response SLA and last test date. Never auto-isolate solely for a shared RPC destination or force-push without context.

**Forensic minimum:** preserve volatile processes/network where possible, hashes and file metadata, repository before/after objects, authenticated actor, key IDs, sign-ins and resource logs; record acquisition time, tool and custodian. On hosted runners preserve workflow logs and artifact manifests before expiration.

> [!CAUTION]
> Revoke from a trusted device. Never introduce replacement credentials into a suspected host or runner. Preserve evidence before destructive cleanup when safe; active misuse takes priority.

- [ ] Activate IR, identify incident owner and legal/comms contacts; pause suspect release jobs and agent automation.
- [ ] Isolate affected devices/runners; preserve volatile state, relevant EDR evidence, Git objects and server logs using approved procedures.
- [ ] Revoke exposed PATs, OAuth grants, SSH/deploy keys, app credentials and sessions at the issuer; disable affected principals if misuse is active.
- [ ] Identify dependent services, rotate secrets and verify old credentials fail; review new grants, federation and privileged roles.
- [ ] Rebuild hosts/runners from trusted images; restore source from independently verified objects and review all refs with maintainers.
- [ ] Rebuild and sign artifacts from trusted source; revoke or quarantine compromised releases and notify consumers as appropriate.
- [ ] Reinstate branch protection, least privilege, required review, trusted release provenance and restricted workspace execution.

For critical services, coordinate dual-key cutover only when justified; do not keep an actively abused key alive for convenience. Check third-party issuers and credentials not tied to GitHub SSO. [6,7]

**Objective and logic:** Monitor known process pattern and C2 IP after cutover; replace the cutoff with actual UTC incident milestone.

**Required telemetry:** Defender XDR: DeviceProcessEvents, DeviceNetworkEvents [10,11].

| Investigation element | Guidance |
| --- | --- |
| Triage | Match affected asset list and approved tooling; any corroborated recurrence reopens incident; separately replay Git and identity hunts after cutover. |
| False positives | Legitimate tooling, stale IP. |
| Baseline / threshold | Daily for at least 14 days after final rotation, longer if risk/retention warrants. |
| Limitations | Cutover example must be replaced; does not prove old credentials revoked; no unmanaged assets. |
| ATT&CK | T1059.007, T1071.001 |

- [ ] Accountable owners approve complete repository, device, runner, identity and resource inventory; gaps recorded with risk owner.
- [ ] Known malicious objects quarantined, all refs and forks reviewed, trusted source restored, affected artifacts recalled or verified.
- [ ] All exposed credentials revoked or rotated at issuer; old access fails; grants, federation, roles and sessions reviewed.
- [ ] Affected execution environments rebuilt or independently proven clean; approved protections and sensors active.
- [ ] Downstream access and data exposure reviewed; affected consumers notified where appropriate; legal decisions recorded.
- [ ] At least 14 days of post-remediation monitoring completed (extend for risk); no unexplained high-confidence recurrence; coverage verified.
- [ ] Incident commander signs off evidence, residual risk, detection ownership and lessons learned.

> [!WARNING]
> Remaining gaps: no private-repository census, verified per-host execution count, current C2 ownership, full downstream impact, or campaign-specific official advisory. Git audit coverage and webhook availability vary. Endpoint file reads, ephemeral runner telemetry and token replay may be invisible. The investigation must explicitly record unavailable sources.

```mermaid
flowchart TD
node_signal["Signal received"] --> node_context["Correlate device, repo, identity and UTC"]
node_context --> node_confirm{"Execution or misuse corroborated?"}
node_confirm -->|Yes| node_incident["P0 isolate and revoke"]
node_confirm -->|Unknown| node_collect["Preserve evidence and widen scope"]
node_confirm -->|No| node_tune["Document explanation and tune"]
node_collect --> node_context
node_incident --> node_recovery["Rebuild, verify and monitor"]
```

*Figure 9. Triage decisions for PolinRider.*

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Link each affected checkout to its immutable revision and CI job IDs. Where a job ran, inventory the credentials available at job time and verify revocation at each issuer. Check release digests independently of the affected runner. Where job history expired, leave execution unresolved and assign the residual risk to the release owner. [SafeDep investigation](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

- [ ] Verify the owner’s remediation on all serving replicas and document any exceptions.
- [ ] Resolve or hand over unexplained findings, record visibility gaps, and confirm recovery with the service owner.

<details>
<summary>Previous publication checks · 29 November 2026</summary>

SafeDep recorded the Python loader in 375 repositories on 24 November and described a separate TypeScript finding in its 28 November update. [Primary source](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

All 17 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 16 of 17 exports.

- [Q005](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Unclassified/polinrider-supply-chain/Q005.kql) bound successfully on a second offline check using a declared schema for this dependency: GitHub Enterprise Audit Log connector table with TimeGenerated and ingested audit fields. Confirm the actual workspace or service configuration before use. [Platform reference](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/GitHub/Data%20Connectors/GitHubAuditLogs_AzStorage/ConnectorDefinition.json)

</details>

### References and evidence registers

[safedep.io](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

<details>
<summary>Source register</summary>

1. [SafeDep — Python loader, 24 Nov 2026](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

2. [Apiiro — 7,609-repository census and variants](https://apiiro.com/blog/polinrider-north-korea-worm-forged-github-commits)

4. [The Hacker News — 26 Nov 2026 reporting](https://thehackernews.com/2026/11/north-korea-linked-polinrider-poisons.html?m=0)

5. [Socket — campaign overview](https://socket.dev/supply-chain-attacks/polinrider)

6. [GitHub — investigation tools](https://docs.github.com/en/code-security/reference/security-incident-response/investigation-tools)

7. [GitHub — credential revocation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/revoking-your-credentials)

8. [GitHub — organization audit events](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization)

9. [Microsoft — Sentinel connector tables](https://learn.microsoft.com/en-us/azure/sentinel/sentinel-tables-connectors-reference)

10. [Microsoft — DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

11. [Microsoft — DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

12. [Microsoft — DeviceFileEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table)

13. [Microsoft — DeviceInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceinfo-table)

14. [GitHub — webhook events and payloads](https://docs.github.com/en/webhooks/webhook-events-and-payloads?actionType=dismiss)

15. [Microsoft — SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

16. [Microsoft — service principal sign-ins](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadserviceprincipalsigninlogs)

17. [Microsoft — AuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/auditlogs)

18. [Microsoft — DeviceLogonEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)

19. [Microsoft — AzureActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)

20. [Microsoft — AZKVAuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azkvauditlogs)

21. [Microsoft — StorageBlobLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/storagebloblogs)

22. [MITRE ATT&CK — Enterprise techniques](https://attack.mitre.org/techniques/)

</details>

[Publication record and source revision](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/publications/2026-11-29/reports/polinrider-supply-chain.md) · [Detailed platform assessment](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/polinrider-supply-chain/coverage-assessment.json) · [Source evidence](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/polinrider-supply-chain/source-evidence.csv) · [Recorded hunt checks](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/polinrider-supply-chain/hunt-validation.json)

### Validation and remaining gaps · 1 December 2026

The report's Mermaid flowcharts passed offline syntax checks. Q301 uses documented Defender XDR fields and received an offline logic and schema review. Live query execution, tenant-specific parser output, event retention and case outcomes remain unverified. The [primary incident source](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata) was reviewed for this edition. Older publication checks below apply to their dated editions.

### Earlier publication checks · 30 November 2026

All 17 KQL blocks passed offline syntax parsing. All 9 Mermaid figures rendered in the offline browser check. The reference check retrieved 42 of 42 distinct external URLs. Retrieval confirms access only. Attribution, affected local assets and the outcome of any activity depend on the evidence stated above. No query was run in a live tenant. Offline schema analysis used documented table columns and explicit environment-specific declarations for Q005.
