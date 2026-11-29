# PolinRider — Global Software Supply-Chain Attack

**Published working report · 29 November 2026**

[Collection](../README.md) · [Scenario assessments](../../../validation/polinrider-supply-chain/coverage-assessment.json) · [Source revision](https://github.com/intomonx/CTI-TH/blob/6076059bcdb2ebaa1fa37e9a4e495e1dbe453bae/reports/PolinRider_Supply-Chain_27%20NOV%202026.md)

### Verification for this edition

SafeDep recorded the Python loader in 375 repositories on 24 November and described a separate TypeScript finding in its 28 November update. [Primary source](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)

All 24 report sections and the source revision were checked. All 17 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 16 of 17 exports.

- [Q005](../../../detections/Unclassified/polinrider-supply-chain/Q005.kql) bound successfully on a second offline check using a declared schema for this dependency: GitHub Enterprise Audit Log connector table with TimeGenerated and ingested audit fields. Confirm the actual workspace or service configuration before use. [Platform reference](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/GitHub/Data%20Connectors/GitHubAuditLogs_AzStorage/ConnectorDefinition.json)

Independent approval of this issue and live validation remain open. Treat the scenarios and queries as investigation hypotheses. Confirm asset scope, telemetry coverage and event retention before drawing conclusions.

### Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| POLINRIDER-SUPPLY-CHAIN-S01 · Potential poisoned repository or runtime exposure | Visibility gap; see native evidence | Query Q001, Q005, Q006 |
| POLINRIDER-SUPPLY-CHAIN-S02 · Campaign network, loader or runtime behavior | Query Q017 | Query Q002, Q003, Q004, Q007 |
| POLINRIDER-SUPPLY-CHAIN-S03 · Potential credential or privilege misuse | Query Q008, Q009, Q011 | Query Q010, Q012 |
| POLINRIDER-SUPPLY-CHAIN-S04 · Potential downstream cloud access or recurrence | Query Q013, Q014, Q015 | Query Q016 |

The linked assessment gives the required evidence and owner procedure for each platform. Research dates, test results and tier labels in the original analysis below refer to its source revision. The verification above applies to this published working edition.

---

**Report navigation — v2.0**

- [00. Report metadata](#v2-00)
- [01. Executive briefing](#v2-01)
- [02. Incident chronology and intelligence confidence](#v2-02)
- [03. Vulnerability intelligence](#v2-03)
- [04. Threat actor and campaign intelligence](#v2-04)
- [05. Technical vulnerability analysis](#v2-05)
- [06. Technical architecture and trust boundaries](#v2-06)
- [07. Exposure assessment and asset inventory](#v2-07)
- [08. Attack scenarios and attack lifecycle](#v2-08)
- [09. Business impact and blast radius](#v2-09)
- [10. Dedicated IOC and IOA intelligence register](#v2-10)
- [11. Telemetry and forensic visibility](#v2-11)
- [12. Indicator-based threat hunting](#v2-12)
- [13. Behavior-based threat hunting](#v2-13)
- [14. Anomaly-based threat hunting](#v2-14)
- [15. Identity and downstream resource hunting](#v2-15)
- [16. Product-native forensic investigation](#v2-16)
- [17. Detection engineering](#v2-17)
- [18. SOC triage and investigation playbook](#v2-18)
- [19. Containment, remediation and recovery](#v2-19)
- [20. Post-remediation threat hunting](#v2-20)
- [21. Detection testing and validation](#v2-21)
- [22. Incident closure criteria](#v2-22)
- [23. References and unresolved intelligence gaps](#v2-23)

<a name="v2-00"></a>

## 00. Report metadata

**SOFTWARE SUPPLY CHAIN SECURITY**  
**POLINRIDER | 27 NOV 2026**  
Defensive guidance | Intelligence cutoff: 27 November 2026 (UTC)

---

| Metadata | Value |
|---|---|
| Report ID | polinrider-supply-chain |
| Original publication | 27 November 2026 IST |
| Revision | v2.0 content-structure migration, 28 November 2026 IST |
| Intelligence cutoff | Original cutoff preserved above/in chronology; no new intelligence collection claimed |
| Product scope | PolinRider developer and CI supply-chain exposure |
| Publication status | Previously published; v2.0 content review PARTIAL, not newly certified INTELLIGENCE REVIEWED |
| Validation | Historical claims retained; individual exported hunts UNASSESSED pending evidence review |

> [!NOTE]
> This revision reorganizes existing intelligence without changing the report URL. It does not certify current source completeness or detection readiness. The [report-specific validation manifest](../../../validation/polinrider-supply-chain/manifest.json), [candidate coverage matrix](../../../validation/polinrider-supply-chain/scenario-coverage.csv), and [indicator source records](../../../indicators/polinrider-supply-chain/source-rows.json) track outstanding work.

<a name="v2-01"></a>

## 01. Executive briefing

**Operational focus:** PolinRider developer and CI supply-chain exposure. Differentiate source-observed artifacts from shared service context and local execution. The original executive analysis and decisions follow.

<a name="section-01"></a>

### EXECUTIVE BRIEFING / 01

> [!IMPORTANT]
> **Response priority: critical (P0) for confirmed execution or unauthorized repository access; high (P1) for a verified poisoned checkout with execution unknown.** This is an analyst priority, not a CVSS rating. A clean repository does not establish a clean developer identity or endpoint.

| Incident profile | Assessment |
| --- | --- |
| Campaign | PolinRider; malicious changes to source repositories and build/test configuration. |
| Global scope | Apiiro reports 7,609 GitHub repositories across variants; SafeDep identifies 375 repositories under 260 accounts containing the November Python loader. Do not sum these potentially overlapping populations. [1,2] |
| Targets | Developers, maintainers, DevOps, CI/CD and coding-agent environments. |
| Attribution | North Korea-linked according to researchers; relationship to Contagious Interview assessed, not a confirmed state attribution for every incident. [3,4,5] |
| Exposure | Execution depends on checkout content, trigger, runtime and network access. Cloning alone is not evidence of execution. |
| Identifier | No campaign-specific CVE or vendor patch identified; this is a source-code and identity compromise, not a demonstrated GitHub platform vulnerability. |
| Business risk | Code integrity, credential theft, unauthorized releases, cloud/data access and reinfection. Actual downstream impact requires tenant evidence. |

**Immediate decisions:** establish an incident commander, halt suspect builds/releases, isolate execution hosts, preserve Git and identity evidence, revoke exposed credentials from a clean device and trace dependent services.


```mermaid
flowchart TD
node_repo["Poisoned source repository"] --> node_run["Developer or runner executes code"]
node_run --> node_secret["Credentials potentially exposed"]
node_secret --> node_repos["Additional repositories and cloud resources"]
node_repos -.-> node_repo
```

*Figure 1. Reinfection risk persists beyond source-code cleanup.*

### Report navigation

<details open>
<summary><strong>Table of contents — 15 sections</strong></summary>

1. [Executive Briefing](#section-01)
2. [Incident Intelligence](#section-02)
3. [Technical Architecture](#section-03)
4. [Exposure Assessment](#section-04)
5. [Attack Paths and Blast Radius](#section-05)
6. [Incident Response and Containment](#section-06)
7. [Forensic Visibility and Telemetry](#section-07)
8. [Asset Inventory and Coverage](#section-08)
9. [Detection Engineering](#section-09)
10. [Anomaly-Based Threat Hunting](#section-10)
11. [Credential and Identity Threat Hunting](#section-11)
12. [Downstream and Resource-Level Hunting](#section-12)
13. [MITRE ATT&CK Mapping](#section-13)
14. [SOC Investigation and Response](#section-14)
15. [Closure Criteria and References](#section-15)

</details>

---

<a name="v2-02"></a>

## 02. Incident chronology and intelligence confidence

The evidence IDs below identify investigation candidates derived from the preceding published revision. Primary-source citations in the preserved sections remain the authority; these new IDs are not claims of independent confirmation. See [evidence candidate register](../../../validation/polinrider-supply-chain/source-evidence.csv).

<a name="section-02"></a>

### INCIDENT INTELLIGENCE / 02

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



```mermaid
flowchart TD
node_old["2025 possible precursor"] -.-> node_mar["Mar 2026 documented wave"]
node_mar --> node_jul["Jul to Sep resolver changes"]
node_jul --> node_oct["Oct malicious PRs and loader revisions"]
node_oct --> node_nov["Nov Python research and wider census"]
```

*Figure 2. Campaign chronology; dotted edge is uncertain historical linkage.*


| Confidence | Finding |
| --- | --- |
| High — source-observed | Poisoned repository files, historical C2s and loader hashes reported by SafeDep; Apiiro independently reports rewritten history. [1,2] |
| Moderate — attribution | DPRK-linked cluster based on researcher linkage; do not assign Lazarus or a specific government unit to an individual host without corroboration. |
| Conditional | Older variants may have credential theft, remote access and application persistence capabilities; not proof every Python-loader execution delivered the same payload. [2,3,5] |
| Unknown | Private repository count, executed infections, first access for each account, current live C2, precise downstream theft, full victim list. |

> [!NOTE]
> Author and commit dates can be forged. Use server receipt time, webhook delivery, push audit, object IDs and independent timestamps. No authoritative campaign-specific CISA or NVD advisory was located in the reviewed material; absence is not evidence of no threat.

---

<a name="v2-03"></a>

## 03. Vulnerability intelligence

Use the versions, severity and mitigation statements in [executive briefing](#v2-01), [chronology](#v2-02), [technical analysis](#v2-05), and [exposure](#v2-07). Where specific CVSS vector, CWE, EPSS percentile or KEV dates are not established, they remain unverified rather than inferred. Recheck all metrics and current fixed versions against primary sources before operational action.

<a name="v2-04"></a>

## 04. Threat actor and campaign intelligence

Attribution and observed campaign behavior are limited to the existing cited evidence. Do not infer an actor from a vulnerability or IOC alone. See [chronology](#v2-02) and [indicator register](#v2-10); independent campaign-source review remains outstanding.

<a name="v2-05"></a>

## 05. Technical vulnerability analysis

**Defensive analysis focus:** PolinRider developer and CI supply-chain exposure. Differentiate source-observed artifacts from shared service context and local execution. Read [architecture](#v2-06), [vulnerability intelligence](#v2-03) and preserved source evidence. No exploitation instructions or new attack claims are added.

<a name="v2-06"></a>

## 06. Technical architecture and trust boundaries

Refer to the existing architectural diagrams, component scope, and [blast radius](#v2-09). Verify actual deployment and supported telemetry with the service owner.

<a name="section-03"></a>

### TECHNICAL ARCHITECTURE / 03

There is no known affected version range of Python, Node.js, pytest or Jest: the attack abuses ordinary execution behavior. Source review, build provenance and credential controls are the relevant mitigations. JavaScript variants target build configurations and IDE automation; the newer Python variant uses utility-module imports or pytest collection. Some application entry points failed to resolve the planted package in SafeDep's tests. [1,2,5]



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

*Figure 3. Conceptual architecture for the Python variant; a source file is not a sandbox.*


| Component | Exposure condition | Defensive check |
| --- | --- | --- |
| Python / pytest | Malicious import resolves or collection loads poisoned conftest.py | Inspect source without importing; identify executed test jobs. |
| Node.js / Jest | Poisoned config or child runtime executes | Inspect process lineage and test/build records. |
| GitHub | Account or app has write access to repos | Review push history, tokens, keys, apps, branch rules. |
| IDEs and coding agents | Workspace tasks or build tools execute untrusted content | Restricted mode, approved tasks, no inherited secrets. |
| CI runners | Checkout builds with accessible credentials or persistent workspace | Isolate runner, inspect job scopes and artifacts. |
| Cloud services | Exposed credential has reachable privileges | Review issuer, scope, identity and resource audit. |

The Python loader uses standard-library functionality and retrieves a JavaScript stage from Ethereum transaction data; the next stage resolves external infrastructure and can run beyond the original Python process. Dependency-only scans will miss this class of implanted source. Do not execute samples or contact C2 for validation.

<a name="v2-07"></a>

## 07. Exposure assessment and asset inventory

Identify affected instances through existing inventory, documented version checks and authorized records. Scope historical exposure independently from patch status. See [architecture](#v2-06) and [vulnerability intelligence](#v2-03).

<a name="section-04"></a>

### EXPOSURE ASSESSMENT / 04

Inventory organization and personal forks used for work, mirror repositories, developer endpoints (including WSL), codespaces, hosted and self-hosted runners, registries, release pipelines, cloud principals and shared service accounts. Compare every affected checkout and artifact against a known-good commit from an independent source.


```mermaid
flowchart TD
node_inventory["Enumerate repos, devices and jobs"] --> node_match{"Poisoned source or IOC match?"}
node_match -->|Yes| node_execution{"Evidence of execution?"}
node_match -->|No| node_review["Validate coverage and provenance"]
node_execution -->|Yes| node_p0["P0 isolate and revoke"]
node_execution -->|Unknown| node_p1["P1 preserve and investigate"]
node_execution -->|Excluded| node_scope["Remove source and verify exclusion"]
```

*Figure 4. Exposure classification; a missing log is not a negative execution finding.*


| Tier | Evidence | Action |
| --- | --- | --- |
| E0 | Inventory only, verified clean history and adequate telemetry | Monitor |
| E1 | Poisoned source present, no execution established | Quarantine checkout, stop job, investigate |
| E2 | Import/test/build executed, or execution cannot be excluded on privileged host | Isolate, presumptive credential rotation |
| E3 | C2, confirmed unauthorized push, credential abuse or malicious artifact | P0, full IR and downstream scoping |

Record repository ID, ref, before/after SHA, server timestamp, affected path, author versus authenticated actor, job ID, runner ID, device ID, user, credentials reachable, release digest and consumer list. Inspect all branches and tags, forks, PRs, release artifacts and caches; a clean main branch is insufficient. Use read-only object inspection from an isolated analysis system, not build or test execution.

---

<a name="section-08"></a>

### ASSET INVENTORY AND COVERAGE / 08

### Hunt 01 | Developer runtime inventory

**Objective and logic:** Find devices with recent development tooling and enrich with last reported sensor health; reconcile with HR/CMDB and runner inventory.

**Required telemetry:** Defender XDR: DeviceProcessEvents, DeviceInfo [10,13].

<details>
<summary>Expand KQL — Developer runtime inventory</summary>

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

| Investigation element | Guidance |
| --- | --- |
| Triage | Compare roster, managed and personal devices, runners and WSL; escalate missing or stale sensors. |
| False positives | Non-developers using runtimes; legitimate shared runners. |
| Baseline / threshold | 30-day inventory; stale over 24h for active devices, adjusted to policy. |
| Limitations | No visibility into unreported assets; runtime names incomplete. |
| ATT&CK | Coverage only; no malicious technique inferred. |

---

<a name="v2-08"></a>

## 08. Attack scenarios and attack lifecycle

The following scenario traceability is **candidate-level**, not measured detection coverage. Evidence IDs reference previously published report content; no ATT&CK mapping or source confirmation is newly certified. Individual source-supported behaviors must be reconciled against primary evidence before marking coverage complete.

| Scenario ID | Evidence ID | Attack behavior | Candidate hunt inventory IDs | Coverage |
|---|---|---|---|---|
| POLINRIDER-SUPPLY-CHAIN-S01 | POLINRIDER-SUPPLY-CHAIN-E01 | Potential poisoned repository or runtime exposure | Q001; Q005; Q006 | PARTIAL — candidate query mapping; not validated |
| POLINRIDER-SUPPLY-CHAIN-S02 | POLINRIDER-SUPPLY-CHAIN-E02 | Campaign network, loader or runtime behavior | Q002; Q003; Q004; Q007; Q017 | PARTIAL — candidate query mapping; not validated |
| POLINRIDER-SUPPLY-CHAIN-S03 | POLINRIDER-SUPPLY-CHAIN-E03 | Potential credential or privilege misuse | Q008; Q009; Q010; Q011; Q012 | PARTIAL — candidate query mapping; not validated |
| POLINRIDER-SUPPLY-CHAIN-S04 | POLINRIDER-SUPPLY-CHAIN-E04 | Potential downstream cloud access or recurrence | Q013; Q014; Q015; Q016 | PARTIAL — candidate query mapping; not validated |

[Machine-readable scenario coverage matrix](../../../validation/polinrider-supply-chain/scenario-coverage.csv).

<a name="section-05"></a>

### ATTACK PATHS AND BLAST RADIUS / 05

Initial access hypotheses include a malicious interview project, a poisoned dependency or repository, and abuse of existing stolen write credentials. Research describes earlier credential-stealing activity and repository propagation; the route into a specific organization remains unknown. [2,3,5]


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

*Figure 5. Potential blast radius, not proof that all paths were traversed.*



```mermaid
flowchart TD
node_host["Developer workstation or runner"] --> node_pat["PAT, OAuth or SSH credential"]
node_host --> node_env["Environment and cached credentials"]
node_pat --> node_repo["Repository permissions"]
node_env --> node_sp["Cloud principal or federated identity"]
node_sp --> node_vault["Resource and secret access"]
node_repo --> node_ci["CI secrets and publishing rights"]
```

*Figure 6. Credential dependencies for scoping issuer-side revocation.*


| Credential | Exposure / blast radius | Evidence to preserve |
| --- | --- | --- |
| GitHub PAT, OAuth, SSH/deploy key | Repositories, orgs, automation permitted by scope | Token ID/fingerprint, last-use, audit events; never raw secret |
| GitHub Actions token | Job/repository scope and job lifetime; other secrets may outlive it | Workflow permissions, run ID, actor, job logs |
| Entra user session | Apps and roles; refresh/access token lifecycle | Sign-in, conditional access, session/identity IDs |
| Service principal / OIDC | Cloud roles; federation only if trust claims match | App ID, key ID, federated subject, role assignments |
| Registry, SSH, database, API keys | Publishing, remote host and data access | Issuer access logs, artifact digests, key fingerprints |

Do not assume GitHub credentials automatically grant Azure access. Establish the actual trust, scope and lifetime, then assess every reachable resource and consumer.

---

<a name="section-13"></a>

### MITRE ATT&CK MAPPING / 13

ATT&CK mappings are analyst mappings to behaviors, not proof of actor identity. [22]

| Tactic | Technique | Status / evidence |
| --- | --- | --- |
| Initial access | [T1195.001](https://attack.mitre.org/techniques/T1195/001/) Compromise Software Dependencies and Development Tools | Observed source/build poisoning |
| Execution | [T1059.006](https://attack.mitre.org/techniques/T1059/006/) Python; [T1059.007](https://attack.mitre.org/techniques/T1059/007/) JavaScript | Observed loader logic |
| Defense evasion | [T1027](https://attack.mitre.org/techniques/T1027/) Obfuscated Files or Information | Reported hidden/obfuscated source |
| Credential access | [T1552.001](https://attack.mitre.org/techniques/T1552/001/) Credentials In Files; [T1552.004](https://attack.mitre.org/techniques/T1552/004/) Private Keys; [T1528](https://attack.mitre.org/techniques/T1528/) Steal Application Access Token | Reported broader theft; specific private-key access is a hunt hypothesis |
| Persistence / privilege escalation | [T1098](https://attack.mitre.org/techniques/T1098/) Account Manipulation; T1098.001 Additional Cloud Credentials; T1098.003 Additional Cloud Roles | Conditional downstream activity |
| Initial access / persistence | [T1078.004](https://attack.mitre.org/techniques/T1078/004/) Cloud Accounts | Conditional use of stolen identity |
| C2 | [T1102](https://attack.mitre.org/techniques/T1102/) Web Service; [T1071.001](https://attack.mitre.org/techniques/T1071/001/) Web Protocols; [T1105](https://attack.mitre.org/techniques/T1105/) Ingress Tool Transfer | Reported blockchain and HTTP retrieval |
| Lateral movement | [T1021](https://attack.mitre.org/techniques/T1021/) Remote Services | Hypothesis, not established campaign-wide |
| Collection / exfiltration | [T1530](https://attack.mitre.org/techniques/T1530/) Data from Cloud Storage; [T1041](https://attack.mitre.org/techniques/T1041/) Exfiltration Over C2 Channel; [T1555.006](https://attack.mitre.org/techniques/T1555/006/) Cloud Secrets Management Stores | Conditional downstream or broader variant capability |

---

<a name="v2-09"></a>

## 09. Business impact and blast radius

Assess PolinRider developer and CI supply-chain exposure dependencies, conditional identity and downstream resource exposure, continuity and owner acceptance. Do not treat potential impact as observed impact.

<a name="v2-10"></a>

## 10. Dedicated IOC and IOA intelligence register

Existing source-attributed indicators and IOAs are retained below where available. [CSV](../../../indicators/polinrider-supply-chain/source-rows.csv) and [JSON](../../../indicators/polinrider-supply-chain/source-rows.json) are source-table staging records, not a normalized verified IOC list or blocklist. Public source-category reconciliation and individual indicator IDs/validity checks remain outstanding. No absent-category assumption is made.

### Indicators of compromise — source register [1]

| Indicator (defanged where applicable) | Type | Observed context |
| --- | --- | --- |
| 95.135.181[.]84 | IPv4 | C2 from 12 Nov; current as of 24 Nov research; HTTP on port 443 |
| 95.135.181[.]151 | IPv4 | 16 Oct–12 Nov |
| 103.179.143[.]219 | IPv4 | 14–16 Oct |
| 23.27.13[.]72 | IPv4 | 14 Oct, one heartbeat |
| 166.88.134[.]75 | IPv4 | 4–12 Sep |
| hxxp://95.135.181[.]84:443/0x/cls | URL | Reported stage endpoint |
| hxxp://95.135.181[.]84:443/0x/ls | URL | Reported stage endpoint |
| 45f1e5c405d1253b0014a17619581d31e1b94fdca8733519d84b9795a460f53a | SHA-256 | Python loader LF |
| adf94e02b0dea9efbf0c02c522fd39d7b833adc41067e747c3eb0843e36a1f91 | SHA-256 | Python loader CRLF |
| 0302eeba73c5e1b9717b60e6c07de110349cb4e9 | Git blob | LF; not a raw file SHA-1 |
| e9e0e43379fbb8297d0b2d57b57b4ab94217d7e4 | Git blob | CRLF |
| 0x3b1574417524c11a7403c4b232CAcBb320CceBC6 | Ethereum wallet | Python payload reference |
| 0x1eEf0849EDa15d87f64e51C73C8442Cf3c8bCEF3 | Ethereum wallet | C2 resolver reference |
| 0x6e82b409a357be8d8e88e7d4fcb588ded3de104f | Ethereum wallet | Funding relationship; not proof of identity |
| api.ethplorer[.]io; ethereum.publicnode[.]com | Shared service domains | Context-only, not malicious domains |

> [!WARNING]
> Historical IPs can be reassigned. Expire or revalidate blocks with the threat-intelligence owner; retain historical matches. Shared blockchain services require process and business-context correlation, not blanket malicious classification. No live probing was performed.

**IOAs:** Python spawning Node.js from a temporary path; unexpected Node.js interactive children; source changes to conftest.py, jest.config.js or utility modules; large hidden changes in build configs; history rewrites preserving commit metadata; unapproved new keys or app grants; previously unseen runtime network destinations.

---

<a name="quality-ioc"></a>

### IOC AND IOA INTELLIGENCE

The original [source-attributed indicator table](#section-03) contains five historical/current IPs, two URLs, two SHA-256 loader hashes, two Git object IDs, three wallet references and two shared-service contextual domains. [SafeDep's 24 Nov original research](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata) supplies the loader evidence. Git blob IDs are not raw SHA-1 file hashes; shared blockchain endpoints are not malicious by themselves. Historical IPs may change ownership. Use the original 16 hunts and the additional Sentinel time-scoped match below. Retain all original confidence and supply-chain attribution caveats.

<a name="v2-11"></a>

## 11. Telemetry and forensic visibility

Use actual collected logs, retention and supported product telemetry; note missing historical periods. Preserve read-only evidence with collector, UTC, scope, hash and chain of custody.

<a name="section-07"></a>

### FORENSIC VISIBILITY AND TELEMETRY / 07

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



```mermaid
flowchart TD
node_endpoint["Endpoint EDR"] --> node_soc["SOC correlation"]
node_git["Git audit and signed webhooks"] --> node_soc
node_identity["Entra audit and sign-ins"] --> node_soc
node_resource["Cloud data-plane and ARM logs"] --> node_soc
node_build["CI logs and artifact provenance"] --> node_soc
node_soc --> node_case["Incident timeline and evidence gaps"]
```

*Figure 8. Telemetry must cover each trust boundary independently.*


> [!TIP]
> Preserve UTC event and ingestion timestamps, raw evidence, source identifiers and collection hashes. Export retained Git events immediately; GitHub documents different retention for Git and non-Git events. Configure longer retention prospectively, not as a claim of historical visibility. [6,8,9]

**KQL conventions:** Defender XDR uses Timestamp; Sentinel Log Analytics uses TimeGenerated. The queries below target the indicated native platform; for streamed endpoint tables inspect the workspace schema and time field before porting. No query has been executed in a live tenant. Standard tables and fields are documentation-reviewed, not tenant-validated. Never interpret zero matches as clean without checking coverage.

---

<a name="v2-12"></a>

## 12. Indicator-based threat hunting

Use exact source-attributed and time-scoped IOC matches only where applicable; exposure artifacts are not malicious indicators. See [indicator register](#v2-10) and [query inventory](../../../validation/polinrider-supply-chain/README.md). Unmapped/unsupported matches remain an explicit review gap.

### Hunt 03 | Reported C2 and shared blockchain-service correlation

**Objective and logic:** Match five reported IPs; separately flag Python/Node access to shared public blockchain services.

**Required telemetry:** Defender XDR: DeviceNetworkEvents [11].

<details>
<summary>Expand KQL — Reported C2 and shared blockchain-service correlation</summary>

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

| Investigation element | Guidance |
| --- | --- |
| Triage | Check event outcome, historical IOC interval, process tree, proxy URL and bytes; enrich offline. |
| False positives | Web3 tooling, recycled IP, blocked attempts. |
| Baseline / threshold | One reported-IP hit warrants review; shared-service hits require independent context. |
| Limitations | URL may be absent; no payload or byte evidence; IP may be stale. |
| ATT&CK | T1102, T1071.001, T1105 |

### Hunt 04 | Loader hashes and suspicious source changes

**Objective and logic:** Find known loader hashes and changes to candidate config/utility files; prioritize non-Git unexpected writers.

**Required telemetry:** Defender XDR: DeviceFileEvents [12].

<details>
<summary>Expand KQL — Loader hashes and suspicious source changes</summary>

```kusto
DeviceFileEvents
| where Timestamp > ago(30d)
| extend ExactHash=SHA256 in~ ("45f1e5c405d1253b0014a17619581d31e1b94fdca8733519d84b9795a460f53a","adf94e02b0dea9efbf0c02c522fd39d7b833adc41067e747c3eb0843e36a1f91")
| where ExactHash or FileName in~ ("conftest.py","jest.config.js","tailwind.config.js","postcss.config.mjs","eslint.config.mjs") or (FolderPath contains "utils" and FileName in~ ("session.py","transport.py","clients.py","http_session.py","net.py"))
| project Timestamp, DeviceId, DeviceName, ReportId, ActionType, FileName, FolderPath, SHA256, SHA1, InitiatingProcessFileName, ExactHash
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Compare with trusted Git objects, check actual diff and code provenance; confirm hashes offline. |
| False positives | Routine checkout, edits, test setup. |
| Baseline / threshold | Any exact hash; path-only hits triage with process/network evidence. |
| Limitations | File events may not record hashes; Git blob IDs are not file SHA-1; no file-content visibility. |
| ATT&CK | T1195.001, T1027 |

<a name="quality-hunts"></a>

### POL-H17 | Historical campaign IP matching at the network boundary

**Objective and prerequisite:** Historical source-reported day-level validity intervals, exclusive upper bound; latest indicator window stops after research date, not presumed current. CEF required. Platform: Sentinel CommonSecurityLog. Use historical review before scheduling. Any unexplained matching event merits investigation; prioritize corroborated unauthorized changes. Group by the projected entities and use a rolling interval covering measured ingestion latency for scheduled analytics.

<details>
<summary>Expand complete KQL</summary>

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

| Decision | Guidance |
|---|---|
| Investigation | Correlate developer or CI host, Git activity, process tree and original loader hashes; use separate enrichment for subsequent dates. |
| False positives and blind spots | Reassigned IP, shared proxies, benign blocked events, unmonitored hosted runners. |
| Positive test fixture | matching IP inside recorded interval |
| Negative test fixture | same IP outside source interval |
| ATT&CK | T1071.001 contextual only; confirm traffic. |


[CommonSecurityLog schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/commonsecuritylog). Manual review only; no live or parser test. **Change history:** 28 Nov 2026 IST — added prominent IOC/IOA navigation and time-bounded network correlation; original content and publication date retained.

<a name="v2-13"></a>

## 13. Behavior-based threat hunting

Use the scenario-specific hunts and candidate behaviors below; interpret results in product context. No live testing or deployment is asserted.

### Hunt 02 | Python to Node.js process lineage

**Objective and logic:** Detect direct Python-to-Node process creation; temporary JavaScript path and interactive child are corroboration, not requirements.

**Required telemetry:** Defender XDR: DeviceProcessEvents [10].

<details>
<summary>Expand KQL — Python to Node.js process lineage</summary>

```kusto
DeviceProcessEvents
| where Timestamp > ago(30d)
| where FileName in~ ("node", "node.exe")
| where InitiatingProcessFileName startswith "python" or InitiatingProcessFileName startswith "pytest"
| project Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, ProcessCommandLine, InitiatingProcessFileName, InitiatingProcessCommandLine
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Inspect parent, repository, test run, temporary script and network within 10 minutes; isolate if corroborated. |
| False positives | Python build wrappers, frontend integrations. |
| Baseline / threshold | Any hit initially; baseline known parent/child tooling for 14–30 days. |
| Limitations | Indirect shell ancestry, renamed binaries, missing EDR; stdin payload not logged. |
| ATT&CK | T1059.006, T1059.007 |

### Hunt 05 | Force-push and repository audit

**Objective and logic:** Locate pushes and key/app-related audit records without assuming a connector-specific forced field.

**Required telemetry:** Sentinel: GitHubAuditLogsV3_CL via enterprise audit connector [8,9]; optional push webhooks.

<details>
<summary>Expand KQL — Force-push and repository audit</summary>

```kusto
GitHubAuditLogsV3_CL
| where TimeGenerated > ago(7d)
| extend Raw=pack_all()
| extend EventText=tostring(Raw)
| where EventText contains "git.push" or EventText contains "public_key.create" or EventText contains "integration_installation.create"
| project TimeGenerated, Raw
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Extract actual actor/repo from raw schema; correlate signed push webhook forced=true, before/after, ref, delivery ID and independent Git history. Review PR/build changes and approved change record. |
| False positives | Approved rebases, key enrollment, app installs. |
| Baseline / threshold | Any forced protected-branch push; burst of 3 repos per actor/hour after normalization. |
| Limitations | Raw text discovery may match incidental values; cannot prove force push; connector may not exist. Git events require specific collection. |
| ATT&CK | T1195.001, T1098, T1078 |

### Hunt 06 | Push webhook force flag — payload test

**Objective and logic:** Validate forced-field parsing against a benign synthetic fixture; replace the datatable with the locally documented ingested payload projection before deployment.

**Required telemetry:** Sentinel KQL: inline datatable fixture; no native table assumed; GitHub push payload [14].

<details>
<summary>Expand KQL — Push webhook force flag — payload test</summary>

```kusto
datatable(TimeGenerated:datetime, Payload:dynamic)
[datetime(2026-11-27), dynamic({"forced":true,"ref":"refs/heads/main","before":"old","after":"new","repository":{"full_name":"example/demo"},"sender":{"login":"example"}})]
| where tobool(Payload.forced) == true
| project TimeGenerated, Repo=tostring(Payload.repository.full_name), Ref=tostring(Payload.ref), Actor=tostring(Payload.sender.login), Before=tostring(Payload.before), After=tostring(Payload.after)
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Verify one synthetic hit after tenant execution; ingest verified webhook payload and delivery metadata, compare changed objects. |
| False positives | Authorized history repair. |
| Baseline / threshold | Any forced push on protected branches; tune approved maintenance. |
| Limitations | Fixture is not production telemetry; no actor IP in guaranteed push fields; missed delivery means missed signal. |
| ATT&CK | T1195.001 |

---

### Hunt 13 | Cloud administrative actions

**Objective and logic:** Surface changes and action calls by caller/source; prioritize authorization and credential-related operations without fabricating exact action names.

**Required telemetry:** Sentinel: AzureActivity [19].

<details>
<summary>Expand KQL — Cloud administrative actions</summary>

```kusto
AzureActivity
| where TimeGenerated > ago(14d)
| where OperationNameValue endswith "/write" or OperationNameValue endswith "/delete" or OperationNameValue endswith "/action"
| summarize Events=count(), Operations=make_set(OperationNameValue,50), Resources=make_set(_ResourceId,50) by Caller, CallerIpAddress, ActivityStatusValue, bin(TimeGenerated,1h)
| order by Events desc
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Filter to exposed callers and app identities, check RBAC changes and ARM correlation IDs in raw events. |
| False positives | Infrastructure-as-code, deployments, automation. |
| Baseline / threshold | Any unapproved role change; start with 10 actions/hour for burst review, tune per automation. |
| Limitations | ARM not data plane; caller representation varies; aggregated lists truncated. |
| ATT&CK | T1098.003, T1078.004 |

<a name="v2-14"></a>

## 14. Anomaly-based threat hunting

Compare current events to a separately scoped clean baseline where applicable; tune against legitimate operations and actual telemetry coverage. See [validation](#v2-21) for remaining query checks.

<a name="section-10"></a>

### ANOMALY-BASED THREAT HUNTING / 10

### Hunt 07 | Rare developer-runtime destinations

**Objective and logic:** Compare recent per-device runtime destinations to prior 14-day history; retain IP when URL absent.

**Required telemetry:** Defender XDR: DeviceNetworkEvents [11].

<details>
<summary>Expand KQL — Rare developer-runtime destinations</summary>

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

| Investigation element | Guidance |
| --- | --- |
| Triage | Compare business purpose, process lineage, known IOC and proxy records. |
| False positives | New dependencies, CDN, transient runner. |
| Baseline / threshold | Novelty alone low; require high-risk context or repeated connections; baseline 14–30 days. |
| Limitations | Sparse baseline, NAT/CDN, full URL churn; no traffic bytes. |
| ATT&CK | T1071.001, T1105 |

<a name="v2-15"></a>

## 15. Identity and downstream resource hunting

Review human and workload identities, trust relationships and downstream activity only in scope. Correlate native audit and resource-owner evidence; see [scenario matrix](#v2-08).

### Hunt 08 | Novel Entra user sign-in sources

**Objective and logic:** Successful new user/IP pair compared with previous 14 days, excluding blank identifiers.

**Required telemetry:** Sentinel: SigninLogs [15].

<details>
<summary>Expand KQL — Novel Entra user sign-in sources</summary>

```kusto
let prior=SigninLogs | where TimeGenerated between (ago(15d)..ago(1d)) | where tostring(ResultType)=="0" and isnotempty(UserId) and isnotempty(IPAddress) | summarize by UserId, IPAddress;
SigninLogs
| where TimeGenerated > ago(1d) and tostring(ResultType)=="0"
| where isnotempty(UserId) and isnotempty(IPAddress)
| join kind=leftanti prior on UserId, IPAddress
| project TimeGenerated, UserId, UserPrincipalName, IPAddress, AppDisplayName, CorrelationId, ConditionalAccessStatus
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Correlate developer roster, device, conditional access, session and compromised-host time. |
| False positives | VPN, mobile networks, newly onboarded user. |
| Baseline / threshold | One novel successful sign-in for known exposed identity; for others require corroboration. |
| Limitations | Interactive table only; noninteractive and replay may be missed. |
| ATT&CK | T1078.004 |

### Hunt 09 | Rare service principal sources and credentials

**Objective and logic:** Find new principal/IP/key combinations compared with prior 14 days; include status rather than guessing tenant success encoding.

**Required telemetry:** Sentinel: AADServicePrincipalSignInLogs [16].

<details>
<summary>Expand KQL — Rare service principal sources and credentials</summary>

```kusto
let prior=AADServicePrincipalSignInLogs | where TimeGenerated between (ago(15d)..ago(1d)) | where isnotempty(ServicePrincipalId) and isnotempty(IPAddress) | summarize by ServicePrincipalId, IPAddress, ServicePrincipalCredentialKeyId;
AADServicePrincipalSignInLogs
| where TimeGenerated > ago(1d) and isnotempty(ServicePrincipalId) and isnotempty(IPAddress)
| join kind=leftanti prior on ServicePrincipalId, IPAddress, ServicePrincipalCredentialKeyId
| project TimeGenerated, ServicePrincipalId, ServicePrincipalName, IPAddress, ServicePrincipalCredentialKeyId, FederatedCredentialId, ResultType, ResourceDisplayName, CorrelationId
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Check deployment history, app owner, credential creation, trust claims and resource accesses. |
| False positives | Scheduled rotations, hosted runner egress. |
| Baseline / threshold | Any new combination for exposed app; require success or repeated attempts for escalation. |
| Limitations | Empty key IDs, aggregated logs, new applications; managed identity log separate. |
| ATT&CK | T1078.004, T1528 |

---

<a name="section-11"></a>

### CREDENTIAL AND IDENTITY THREAT HUNTING / 11

### Hunt 10 | Potential credential-access command lines

**Objective and logic:** Identify explicit credential-related command-line references on developer devices; not proof of actual secret reads.

**Required telemetry:** Defender XDR: DeviceProcessEvents [10].

<details>
<summary>Expand KQL — Potential credential-access command lines</summary>

```kusto
DeviceProcessEvents
| where Timestamp > ago(30d)
| where ProcessCommandLine contains ".ssh" or ProcessCommandLine contains ".git-credentials" or ProcessCommandLine contains "GITHUB_TOKEN" or ProcessCommandLine contains "gh auth token" or ProcessCommandLine contains "id_ed25519"
| project Timestamp, DeviceId, DeviceName, ReportId, AccountName, FileName, InitiatingProcessFileName, ProcessCommandLine
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Review safely in restricted case; redact secrets; inspect parent, network and issuer token history. |
| False positives | Git setup, authorized SSH, automation. |
| Baseline / threshold | Any event near suspect execution; baseline per tooling and account. |
| Limitations | Command lines may contain secrets; native EDR does not guarantee file-read or environment-variable access. |
| ATT&CK | T1552.001, T1552.004, T1528 |

### Hunt 11 | Identity persistence and privilege changes

**Objective and logic:** Review identity changes relevant to application credentials, consent, roles and group membership using broad documented category/operation text.

**Required telemetry:** Sentinel: AuditLogs [17].

<details>
<summary>Expand KQL — Identity persistence and privilege changes</summary>

```kusto
AuditLogs
| where TimeGenerated > ago(30d)
| where OperationName contains "credential" or OperationName contains "consent" or OperationName contains "role" or OperationName contains "member" or OperationName contains "federated"
| project TimeGenerated, OperationName, Category, Result, InitiatedBy, TargetResources, CorrelationId
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Compare target app/role with incident principals and approved changes; revoke unauthorized grants. |
| False positives | PIM activations, approved onboarding, rotation. |
| Baseline / threshold | Any unauthorized grant for scoped identity; baseline by actor and change window. |
| Limitations | Substring discovery, not exhaustive exact operation catalog; review raw target IDs. |
| ATT&CK | T1098, T1098.001, T1098.003 |

### Hunt 12 | Remote logons from developer context

**Objective and logic:** Surface network and remote interactive logon evidence, including successful and failed events.

**Required telemetry:** Defender XDR: DeviceLogonEvents [18].

<details>
<summary>Expand KQL — Remote logons from developer context</summary>

```kusto
DeviceLogonEvents
| where Timestamp > ago(7d)
| where LogonType in~ ("Network","RemoteInteractive")
| where isnotempty(RemoteIP)
| summarize Events=count(), FirstSeen=min(Timestamp), LastSeen=max(Timestamp), Types=make_set(LogonType,10) by DeviceId, DeviceName, AccountName, AccountDomain, RemoteIP, ActionType
| order by Events desc
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Match known affected workstation IP at event time and account; review destination process and SSH/server logs separately. |
| False positives | Admin jump boxes, file shares, scanners. |
| Baseline / threshold | Any novel destination for exposed identity; baseline 30 days per role. |
| Limitations | NAT and dynamic IP, Linux/SSH semantics and sensor coverage vary. |
| ATT&CK | T1021, T1078 |

---

<a name="section-12"></a>

### DOWNSTREAM AND RESOURCE-LEVEL HUNTING / 12

### Hunt 14 | Key Vault access and changes

**Objective and logic:** Find secret/key-related operations and group by caller IP and identity for downstream review.

**Required telemetry:** Sentinel: AZKVAuditLogs [20].

<details>
<summary>Expand KQL — Key Vault access and changes</summary>

```kusto
AZKVAuditLogs
| where TimeGenerated > ago(14d)
| where OperationName contains "Secret" or OperationName contains "Key" or OperationName contains "Certificate"
| summarize Events=count(), Operations=make_set(OperationName,30), Outcomes=make_set(ResultType,10) by _ResourceId, CallerIpAddress, Identity=tostring(Identity), bin(TimeGenerated,1h)
| order by Events desc
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Resolve identity claims, compare known principal scopes, verify secret versions and issuer-side rotation. |
| False positives | Normal application fetches, certificate rotation. |
| Baseline / threshold | Any unexpected identity/IP or unusual vault access; tune volume per app. |
| Limitations | Resource-specific diagnostic log must exist; counts include failures; cannot infer secret contents. |
| ATT&CK | T1555.006, T1078.004 |

### Hunt 15 | Blob downloads and potential exfiltration

**Objective and logic:** Aggregate successful response bytes per requester, IP and resource; distinguish high read volume from confirmed theft.

**Required telemetry:** Sentinel: StorageBlobLogs [21].

<details>
<summary>Expand KQL — Blob downloads and potential exfiltration</summary>

```kusto
StorageBlobLogs
| where TimeGenerated > ago(7d)
| where OperationName =~ "GetBlob" and toint(StatusCode) between (200..299)
| summarize Reads=count(), Bytes=sum(ResponseBodySize), Objects=dcount(Uri) by _ResourceId, RequesterObjectId, CallerIpAddress, AuthenticationType, bin(TimeGenerated,1h)
| where Bytes > 100*1024*1024 or Reads > 100
| order by Bytes desc
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Confirm object sensitivity, client, SAS/shared key scope, approved jobs, response bytes and egress logs. |
| False positives | Backup, analytics, migration. |
| Baseline / threshold | Initial 100 MiB/hour or 100 reads/hour; replace with service-specific 95th/99th percentile. |
| Limitations | No requester ID for some auth modes; URI cardinality approximate; data reads are not proof of exfiltration. |
| ATT&CK | T1530, T1041 (conditional) |

<a name="v2-16"></a>

## 16. Product-native forensic investigation

Use product-supported audit/configuration and approved read-only collection; do not invent native schemas or assume endpoint sensor availability. Where procedure details remain incomplete, see [validation manifest](../../../validation/polinrider-supply-chain/manifest.json).

<a name="v2-17"></a>

## 17. Detection engineering

The [query inventory](../../../validation/polinrider-supply-chain/README.md) links the existing KQL files. Historical hunts are not scheduled analytics or custom detections until event identifiers, entity mappings, ingestion latency, tuning and deployment evidence are reviewed. The 27-field hunt specification is not certified merely by this reorganization.

<a name="section-09"></a>

### DETECTION ENGINEERING / 09

<a name="v2-18"></a>

## 18. SOC triage and investigation playbook

Use the [report-specific investigation playbook](../../../playbooks/polinrider-supply-chain.md) as a triage navigation aid and consult the source-specific response procedures. Severity and escalation depend on corroborated local evidence, safety and continuity.

<a name="section-14"></a>

### SOC INVESTIGATION AND RESPONSE / 14

### SOC investigation and response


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

*Figure 9. Triage decision tree; unknown evidence remains open until resolved or risk accepted.*


| Priority | Trigger | Owner / next action |
| --- | --- | --- |
| P0 | Exact loader plus execution, unauthorized protected-branch rewrite, C2 corroborated or identity misuse | IR lead + identity + SCM; immediate containment |
| P1 | Poisoned source or suspicious cross-runtime sequence with unknown execution | SOC + engineering; preserve and investigate same shift |
| P2 | Shared-service match or rare destination without corroboration | SOC; enrich and baseline |

Correlate using DeviceId, authenticated actor, Entra object ID, principal key ID, repository/ref, job ID, event time and network attribution. Do not merge solely on a display name or IP. Collect original Git objects, webhook delivery, audit records, runner logs, EDR timelines and artifact digests; maintain chain of custody. Assess notification obligations for leaked secrets, customer artifacts or personal data with legal counsel.

**Detection deployment:** run each query interactively first; check schema and sample data, result types, event retention and query cost. Use narrow scoped test cases; validate expected positives and negatives with inert fixtures only. Defender custom detections require eligible event identifiers and Timestamp; aggregate hunts are investigation queries, not ready-to-enable rules. Sentinel scheduled rules use TimeGenerated, a suitable lookback/frequency, entity mappings and deduplication. For high-confidence IOC/process correlations start with 5–15 minute cadence where ingestion supports it; anomaly hunts daily. Store tuning decisions, versioned allowlists, rule owner, response SLA and last test date. Never auto-isolate solely for a shared RPC destination or force-push without context.

**Forensic minimum:** preserve volatile processes/network where possible, hashes and file metadata, repository before/after objects, authenticated actor, key IDs, sign-ins and resource logs; record acquisition time, tool and custodian. On hosted runners preserve workflow logs and artifact manifests before expiration.

---

<a name="v2-19"></a>

## 19. Containment, remediation and recovery

Follow supported remediation and recovery guidance; preserve evidence, coordinate service-owner changes, maintain rollback and rotate potentially exposed credentials in dependency order. No operational action was performed.

<a name="section-06"></a>

### INCIDENT RESPONSE AND CONTAINMENT / 06

> [!CAUTION]
> Revoke from a trusted device. Never introduce replacement credentials into a suspected host or runner. Preserve evidence before destructive cleanup when safe; active misuse takes priority.

- [ ] Activate IR, identify incident owner and legal/comms contacts; pause suspect release jobs and agent automation.
- [ ] Isolate affected devices/runners; preserve volatile state, relevant EDR evidence, Git objects and server logs using approved procedures.
- [ ] Revoke exposed PATs, OAuth grants, SSH/deploy keys, app credentials and sessions at the issuer; disable affected principals if misuse is active.
- [ ] Identify dependent services, rotate secrets and verify old credentials fail; review new grants, federation and privileged roles.
- [ ] Rebuild hosts/runners from trusted images; restore source from independently verified objects and review all refs with maintainers.
- [ ] Rebuild and sign artifacts from trusted source; revoke or quarantine compromised releases and notify consumers as appropriate.
- [ ] Reinstate branch protection, least privilege, required review, trusted release provenance and restricted workspace execution.


```mermaid
flowchart TD
node_isolate["Isolate and preserve"] --> node_revoke["Revoke or disable exposed access"]
node_revoke --> node_clean["Establish clean host and trusted source"]
node_clean --> node_replace["Issue least-privilege replacement"]
node_replace --> node_verify["Verify old access fails and new works"]
node_verify --> node_monitor["Monitor for recurrence"]
```

*Figure 7. Rotation workflow: contain identity and execution surfaces together.*


For critical services, coordinate dual-key cutover only when justified; do not keep an actively abused key alive for convenience. Check third-party issuers and credentials not tied to GitHub SSO. [6,7]

---

<a name="v2-20"></a>

## 20. Post-remediation threat hunting

Review recurrence and configuration/trust integrity after remediation. Use applicable preserved hunts with post-fix time bounds; determine monitoring duration and owner acceptance according to risk.

### Hunt 16 | Post-remediation recurrence

**Objective and logic:** Monitor known process pattern and C2 IP after cutover; replace the cutoff with actual UTC incident milestone.

**Required telemetry:** Defender XDR: DeviceProcessEvents, DeviceNetworkEvents [10,11].

<details>
<summary>Expand KQL — Post-remediation recurrence</summary>

```kusto
let Cutover=datetime(2026-11-27T00:00:00Z);
union
(DeviceProcessEvents | where Timestamp >= Cutover | where FileName in~ ("node","node.exe") and InitiatingProcessFileName startswith "python" | project Timestamp, DeviceId, DeviceName, ReportId, Signal="Python to Node", Detail=ProcessCommandLine),
(DeviceNetworkEvents | where Timestamp >= Cutover | where RemoteIP in ("95.135.181.84","95.135.181.151","103.179.143.219","23.27.13.72","166.88.134.75") | project Timestamp, DeviceId, DeviceName, ReportId, Signal="Reported IP", Detail=RemoteIP)
| order by Timestamp desc
```

</details>

| Investigation element | Guidance |
| --- | --- |
| Triage | Match affected asset list and approved tooling; any corroborated recurrence reopens incident; separately replay Git and identity hunts after cutover. |
| False positives | Legitimate tooling, stale IP. |
| Baseline / threshold | Daily for at least 14 days after final rotation, longer if risk/retention warrants. |
| Limitations | Cutover example must be replaced; does not prove old credentials revoked; no unmanaged assets. |
| ATT&CK | T1059.007, T1071.001 |

---

<a name="v2-21"></a>

## 21. Detection testing and validation

**Validation state:** No parser, synthetic, Mermaid rendering, authorized tenant backtest or deployment performed during this migration. The [per-report manifest](../../../validation/polinrider-supply-chain/manifest.json) records exact code inventory and outstanding checks. Historical validation statements below retain their original scope. No maturity promotion is made.

### Validation record

Source facts checked against the cited research; table/column names reviewed against Microsoft documentation. 16 KQL blocks (including one clearly labeled synthetic webhook fixture) are statically reviewed, **not live-executed**. Verify schema, operation values, connector-specific fields and retention in the target tenant. Mermaid uses conservative flowcharts, prefixed IDs, quoted labels and closed subgraphs; syntax and navigation are structurally checked; actual GitHub rendering is not verified here. No live malware, blockchain or C2 access was attempted.

<a name="v2-22"></a>

## 22. Incident closure criteria

Closure requires actual affected-asset disposition, trusted recovery, incident evidence review, identity and dependency checks, post-remediation monitoring and accountable owner acceptance. Unresolved telemetry/validation remains documented.

<a name="section-15"></a>

### CLOSURE CRITERIA AND REFERENCES / 15

### Closure checklist

- [ ] Accountable owners approve complete repository, device, runner, identity and resource inventory; gaps recorded with risk owner.
- [ ] Known malicious objects quarantined, all refs and forks reviewed, trusted source restored, affected artifacts recalled or verified.
- [ ] All exposed credentials revoked or rotated at issuer; old access fails; grants, federation, roles and sessions reviewed.
- [ ] Affected execution environments rebuilt or independently proven clean; approved protections and sensors active.
- [ ] Downstream access and data exposure reviewed; affected consumers notified where appropriate; legal decisions recorded.
- [ ] At least 14 days of post-remediation monitoring completed (extend for risk); no unexplained high-confidence recurrence; coverage verified.
- [ ] Incident commander signs off evidence, residual risk, detection ownership and lessons learned.

> [!WARNING]
> Remaining gaps: no private-repository census, verified per-host execution count, current C2 ownership, full downstream impact, or campaign-specific official advisory. Git audit coverage and webhook availability vary. Endpoint file reads, ephemeral runner telemetry and token replay may be invisible. The investigation must explicitly record unavailable sources.

<a name="v2-23"></a>

## 23. References and unresolved intelligence gaps

**Revision history:** 28 November 2026 IST — reorganized existing content into the 24-section v2.0 structure; preserved original report URL, source references, diagrams and query bodies. Source reconciliation, normalized verified indicators, individual hunt validation and full coverage review remain PARTIAL. See [migration and quality ledger](../../../validation/Report-Quality-Ledger.md).

### Source register — 22 references

1. [SafeDep — Python loader, 24 Nov 2026](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata)
2. [Apiiro — 7,609-repository census and variants](https://apiiro.com/blog/polinrider-north-korea-worm-forged-github-commits)
3. [OpenSourceMalware — PolinRider dossier](https://github.com/OpenSourceMalware/PolinRider)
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

[Return to executive briefing](#section-01)
