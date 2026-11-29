# Azure API Management Classic

**Published working report · 29 November 2026**

[Collection](../README.md) · [Scenario assessments](../../../validation/azure-apim-classic-mzk9-gh0/coverage-assessment.json) · [Source revision](https://github.com/intomonx/CTI-TH/blob/6076059bcdb2ebaa1fa37e9a4e495e1dbe453bae/reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md)

### Verification for this edition

NSM documented targeting of credentials held in Azure API Management and recommended credential rotation. [Primary source](https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)

All 24 report sections and the source revision were checked. All 11 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 5 of 11 exports.

- [Q002](../../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q002.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q005](../../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q005.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q006](../../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q006.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q007](../../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q007.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q010](../../../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q010.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q001](../../../detections/Unclassified/azure-apim-classic-mzk9-gh0/Q001.kql) bound successfully on a second offline check using a declared schema for this dependency: Azure Resource Graph Resources table with the resource fields used in the export. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/governance/resource-graph/concepts/query-language)

Independent approval of this issue and live validation remain open. Treat the scenarios and queries as investigation hypotheses. Confirm asset scope, telemetry coverage and event retention before drawing conclusions.

### Scenario coverage

| Scenario | Microsoft Sentinel | Defender XDR |
|---|---|---|
| AZURE-APIM-CLASSIC-MZK9-GH0-S01 · Unexpected management-plane activity | Query Q002, Q003, Q004, Q005, Q006 | Query Q001 |
| AZURE-APIM-CLASSIC-MZK9-GH0-S02 · Potential exposed secret access or change | Query Q007, Q008 | Visibility gap; see native evidence |
| AZURE-APIM-CLASSIC-MZK9-GH0-S03 · Potential use of downstream service identity or key | Query Q009, Q010, Q011 | Visibility gap; see native evidence |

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

**CLOUD SECURITY**  
**MZK9-GH0 | 25 NOV 2026**  
Defensive guidance

| Metadata | Value |
|---|---|
| Report ID | azure-apim-classic-mzk9-gh0 |
| Original publication | 25 November 2026 IST |
| Revision | v2.0 content-structure migration, 28 November 2026 IST |
| Intelligence cutoff | Original cutoff preserved above/in chronology; no new intelligence collection claimed |
| Product scope | APIM management plane and downstream secret access |
| Publication status | Previously published; v2.0 content review PARTIAL, not newly certified INTELLIGENCE REVIEWED |
| Validation | Historical claims retained; individual exported hunts UNASSESSED pending evidence review |

> [!NOTE]
> This revision reorganizes existing intelligence without changing the report URL. It does not certify current source completeness or detection readiness. The [report-specific validation manifest](../../../validation/azure-apim-classic-mzk9-gh0/manifest.json), [candidate coverage matrix](../../../validation/azure-apim-classic-mzk9-gh0/scenario-coverage.csv), and [indicator source records](../../../indicators/azure-apim-classic-mzk9-gh0/source-rows.json) track outstanding work.

<a name="v2-01"></a>

## 01. Executive briefing

**Operational focus:** APIM management plane and downstream secret access. Confirm APIM Classic scope and provider advisory; administrative and credential activity are investigation leads. The original executive analysis and decisions follow.

<a name="section-01"></a>

### EXECUTIVE BRIEFING / 01

Security advisory MZK9-GH0 | Threat intelligence, exposure analysis, incident response and Microsoft Sentinel hunting

> [!IMPORTANT]
> **Assessment.** A management access weakness in APIM Classic could expose customer-held credentials. Norway’s NSM reports active targeting of secrets and tokens, including incidents involving energy-sector organizations. Microsoft mitigated the access path on 19 November 2026, but customer credentials previously acquired remain a separate risk. [1–3]

| Incident profile | Current assessment |
| --- | --- |
| Response priority | Critical / P0 for potentially exposed deployments (analyst recommendation, not a CVSS score). |
| Scope | Classic Developer, Basic, Standard, Premium; Consumption and v2 excluded by Microsoft reporting. |
| Status | Provider mitigation deployed; verify runtime and independently complete customer remediation. |
| Evidence | NSM public notice, vendor rotation guidance, reporting on restricted Service Health advisory. |
| Unresolved | Root cause, full attack window, number of tenants, specific indicators, per-instance impact. |

### Why the risk persists

```mermaid
flowchart TD
    node_exposure["APIM exposure · Management access"] --> node_theft["Credential theft · Secrets remain valid"]
    node_theft --> node_downstream["Downstream access · Identity, APIs, data"]
    node_mitigation["19 Nov mitigation · Closes access path"] -.->|Does not revoke| node_theft
```

*Figure 1. Provider remediation and customer credential exposure are separate response tracks.*

### Immediate executive decisions

> [!CAUTION]
> Authorize cross-subscription inventory, forensic preservation and coordinated secret replacement. Assign a single incident owner with authority across cloud platform, identity, application and data teams. Escalate evidence of active misuse immediately. Do not wait for perfect attribution or a public CVE before acting.

### Report navigation

<details open>
<summary><strong>Table of contents — 15 sections</strong></summary>

1. [Executive Briefing](#section-01)
2. [Chronology and evidence confidence](#section-02)
3. [Management plane and trust boundaries](#section-03)
4. [Determine which assets are at risk](#section-04)
5. [Map the downstream blast radius](#section-05)
6. [Containment and safe credential rotation](#section-06)
7. [Telemetry and detection coverage](#section-07)
8. [Hunt 01 | Inventory and coverage](#section-08)
9. [Hunt 02 | Administrative bursts](#section-09)
10. [Hunt 03 | Novel callers and sources](#section-10)
11. [Hunt 04 | Secret access and changes](#section-11)
12. [Hunts 05–06 | Vault and identity](#section-12)
13. [Hunts 07–08 | Gateway and Graph](#section-13)
14. [Triage, rule deployment and ATT&CK](#section-14)
15. [Closure criteria and source register](#section-15)

</details>

| Research and response | Detection and operationalization |
| --- | --- |
| 02–05 Evidence, architecture, exposure, blast radius | 08–12 Inventory, ARM bursts, novel sources, downstream hunts |
| 06–07 Containment and telemetry coverage | 13–15 Gateway/Graph, SOC triage, closure and references |

---

<a name="v2-02"></a>

## 02. Incident chronology and intelligence confidence

The evidence IDs below identify investigation candidates derived from the preceding published revision. Primary-source citations in the preserved sections remain the authority; these new IDs are not claims of independent confirmation. See [evidence candidate register](../../../validation/azure-apim-classic-mzk9-gh0/source-evidence.csv).

<a name="section-02"></a>

### INCIDENT INTELLIGENCE / 02 — Chronology and evidence confidence

> [!NOTE]
> The public record supports urgent remediation. It does not establish that every Classic instance was accessed.

| Date (2026) | Publicly reported development |
| --- | --- |
| 17 Nov | Equinor reports an ongoing IT security incident. It later reports no indication of data theft or alteration. |
| 18 Nov | Microsoft identifies the APIM issue; Skagerak Energi reports a suspected attempted attack. |
| 19 Nov | Provider closes unauthorized management access path; rotates its own credentials where appropriate. |
| 20 Nov | NSM issues mitigation guidance; Microsoft publishes customer rotation guidance. |
| 21 Nov | Additional Microsoft credential rotation guidance and independent investigation material appear. |
| 23 Nov | NSM updates its advisory; reporting reproduces details of the private Microsoft advisory. |
| 24–25 Nov | Further industry analysis highlights identity, downstream and AI gateway risks. [13] |

### Evidence register

| Confidence | Finding / qualification |
| --- | --- |
| High | NSM confirms an unknown actor actively targeted access tokens, secrets and Named Values. Impact spans industries and countries. [1] |
| High | Microsoft confirms affected tiers and mitigation dates through a statement reported by BleepingComputer. [2] |
| High | Vendor instructions establish the need to rotate credentials at their issuer; replacement in APIM alone is insufficient. [3] |
| Moderate | Legacy Direct Management API is a plausible component; independent research identifies an ARM logging gap. Exact exploit path remains unconfirmed. [4,5] |
| Unverified | Administrator alleges authentication bypass to a system user, Key Vault access using an administrator token and silent global patch. These are not independently established. [2,14] |
| Unknown | Earliest exploitation, actor attribution, precise exposure criteria, customer count, definitive campaign IOCs and public CVE/CVSS. |

**Victim context:** NSM identifies Equinor and Skagerak Energi among affected organizations. Their public statements should not be interpreted as confirmation of stolen data or operational disruption. [1,2]

### Intelligence gaps to track

> [!WARNING]
> No validated campaign-specific IOC set or public exploit identifier was established from the primary sources reviewed. Treat IP addresses from secondary feeds as leads until corroborated with trusted intelligence and tenant evidence. Microsoft’s restricted advisory remains the authoritative source for subscription-specific impact. [1,2]

---

<a name="v2-03"></a>

## 03. Vulnerability intelligence

Use the versions, severity and mitigation statements in [executive briefing](#v2-01), [chronology](#v2-02), [technical analysis](#v2-05), and [exposure](#v2-07). Where specific CVSS vector, CWE, EPSS percentile or KEV dates are not established, they remain unverified rather than inferred. Recheck all metrics and current fixed versions against primary sources before operational action.

<a name="v2-04"></a>

## 04. Threat actor and campaign intelligence

Attribution and observed campaign behavior are limited to the existing cited evidence. Do not infer an actor from a vulnerability or IOC alone. See [chronology](#v2-02) and [indicator register](#v2-10); independent campaign-source review remains outstanding.

<a name="v2-05"></a>

## 05. Technical vulnerability analysis

**Defensive analysis focus:** APIM management plane and downstream secret access. Confirm APIM Classic scope and provider advisory; administrative and credential activity are investigation leads. Read [architecture](#v2-06), [vulnerability intelligence](#v2-03) and preserved source evidence. No exploitation instructions or new attack claims are added.

### Technical interpretation

The retired Direct Management REST API used SAS authentication and was documented for Classic deployments. Its retirement date was 15 March 2025. Independent investigation notes that legacy direct management operations are not visible in Azure Activity Log. Neither the legacy interface nor an authentication bypass has been officially confirmed as the exact vulnerability. [4,5]

APIM may contain credential material directly or reference it from Key Vault. Policies can resolve these credentials at runtime for backend authentication. A principal with access to configuration, secret retrieval or policy modification may expose sensitive values. The precise capability of the exploited management function is unknown. [3,7]

### Security control implications

Private endpoints for ingress, virtual-network injection, management-plane access controls and backend firewall rules protect different boundaries. Verify the actual configuration against the current Service Health advisory, rather than using any single network setting as evidence of non-exposure.

### Network-control review

Validate effective administrative connectivity and legacy interface state separately from gateway ingress, outbound destinations and backend firewall restrictions. Record the evidence for each boundary.

---

<a name="v2-06"></a>

## 06. Technical architecture and trust boundaries

Refer to the existing architectural diagrams, component scope, and [blast radius](#v2-09). Verify actual deployment and supported telemetry with the service owner.

<a name="section-03"></a>

### TECHNICAL ARCHITECTURE / 03 — Management plane and trust boundaries

> [!IMPORTANT]
> The gateway and administrative plane serve different purposes. Detection at the gateway cannot be assumed to cover management interfaces.

```mermaid
flowchart TD
    subgraph node_entry["Actors and entry points"]
        node_admin["Administrator / CI/CD · Entra-authenticated ARM requests"]
        node_consumer["API consumer · Subscription key / JWT"]
        node_suspected["Suspected access · Legacy path; unverified"]
    end
    subgraph node_azure["Azure management and gateway"]
        node_arm["ARM management · Azure Activity Log"]
        node_apim["APIM Classic · Gateway and configuration"]
        node_management["Management functions · Named Values / keys"]
    end
    subgraph node_services["Dependent services"]
        node_vault["Azure Key Vault · Secret resolution / audit"]
        node_backend["Backend APIs · Service credential audit"]
        node_identity["Identity provider · Entra sign-in logs"]
    end
    node_admin --> node_arm --> node_apim
    node_consumer --> node_apim
    node_suspected -.-> node_management
    node_management -.-> node_apim
    node_apim --> node_vault
    node_apim --> node_backend
    node_apim --> node_identity
```

*Figure 2. Conceptual trust-boundary map. Dashed edges represent an alleged or hypothesized unauthorized access path, not a verified exploit chain.*

<a name="v2-07"></a>

## 07. Exposure assessment and asset inventory

Identify affected instances through existing inventory, documented version checks and authorized records. Scope historical exposure independently from patch status. See [architecture](#v2-06) and [vulnerability intelligence](#v2-03).

<a name="section-04"></a>

### EXPOSURE ASSESSMENT / 04 — Determine which assets are at risk

Use advisory-listed resource IDs as the primary scope and reconcile them with present and historical inventories.

| APIM SKU | Advisory scope | Classic VNet injection |
| --- | --- | --- |
| Developer | Affected tier | Supported |
| Basic | Affected tier | Not supported |
| Standard | Affected tier | Not supported |
| Premium | Affected tier | Supported |
| Consumption | Reported excluded | Not applicable |
| Basic v2 / Standard v2 / Premium v2 | Reported excluded | Different model |

### Exposure decision workflow

```mermaid
flowchart TD
    node_inventory["Inventory APIM · All subscriptions"] --> node_classic["Classic affected SKU · Match advisory IDs"]
    node_inventory --> node_excluded["Excluded tier · Document rationale"]
    node_classic --> node_unknown["Exposure unknown · Treat as suspected"]
    node_classic --> node_impacted["Advisory impacted · P0 response"]
    node_classic --> node_unmatched["No match · Validate coverage"]
```

*Figure 3. Absence from a local inventory or advisory export is not proof of non-exposure. Resolve coverage gaps with Microsoft.*

### Default configuration and shared responsibility

Microsoft reportedly tied exposure to deviations from documented best practices. The administrator claims their configuration was the default. These assertions do not resolve the technical root cause. Classic Basic and Standard lack full VNet injection; public ingress and management isolation are different controls. Assess what was technically available at deployment time and record compensating controls. [2,6]

Include development, test, disaster recovery, forgotten subscriptions, acquired tenants and assets deleted or migrated during the review period. A current Resource Graph snapshot alone cannot prove historical configuration. Export advisory records and infrastructure change history.

### Evidence of exposure vs. impact

> [!NOTE]
> Exposure is a vulnerability or accessible credential; compromise requires evidence of unauthorized access or use. Record them separately. An excluded tier can still be a downstream target if it trusts a credential obtained from an affected Classic deployment.

---

### Priority scoring for rotation

Start with credentials capable of administrative access, broad data access, cross-tenant authentication or direct internet access. Next rotate scoped backend and subscription keys. Include non-production secrets if reused in production. Track dependencies and revocation evidence separately from replacement status.

---

<a name="section-08"></a>

### DETECTION ENGINEERING / 08 — Hunt 01 | Inventory and coverage

Platform: Azure Resource Graph (inventory) and Log Analytics (telemetry checks). Scope all authorized subscriptions.

**KQL — Inventory affected Classic assets**

```kusto
Resources
| where type =~ "microsoft.apimanagement/service"
| where tostring(sku.name) in~ ("Developer","Basic","Standard","Premium")
| project APIMId=tolower(id), ServiceName=name, subscriptionId,
    resourceGroup, location, Tier=tostring(sku.name),
    VNetMode=tostring(properties.virtualNetworkType),
    PublicAccess=tostring(properties.publicNetworkAccess),
    IdentityType=tostring(identity.type), PrincipalId=tostring(identity.principalId)
| order by subscriptionId asc, ServiceName asc
```

Export full normalized APIM resource IDs to a Sentinel watchlist named APIMClassicAssets, with the APIMId column selected as SearchKey. Include migrated or deleted instances from historic CMDB and advisory exports. Preserve a dated snapshot of the asset list. [9]

### Inspect actual operation names before deploying rules

**KQL — Inspect operation names**

```kusto
AzureActivity
| where TimeGenerated >= ago(90d)
| where ResourceProviderValue =~ "MICROSOFT.APIMANAGEMENT"
| summarize Events=count() by OperationNameValue, ActivityStatusValue
| order by Events desc
```

| Prerequisite | Validation |
| --- | --- |
| Resource IDs | Exact parent ID, lowercase, no trailing slash; avoid substring or service-name-only matching. |
| Coverage | Compare known asset subscriptions with observed subscriptions; no activity can also mean no events. |
| Identity map | Maintain app client IDs, service principal object IDs, APIM managed identity IDs and vault IDs. |
| Time window | Use 90 days or maximum retention for initial hunting; select a fixed pre/post-mitigation window for evidence. |

---

<a name="v2-08"></a>

## 08. Attack scenarios and attack lifecycle

The following scenario traceability is **candidate-level**, not measured detection coverage. Evidence IDs reference previously published report content; no ATT&CK mapping or source confirmation is newly certified. Individual source-supported behaviors must be reconciled against primary evidence before marking coverage complete.

| Scenario ID | Evidence ID | Attack behavior | Candidate hunt inventory IDs | Coverage |
|---|---|---|---|---|
| AZURE-APIM-CLASSIC-MZK9-GH0-S01 | AZURE-APIM-CLASSIC-MZK9-GH0-E01 | Unexpected management-plane activity | Q001; Q005; Q006 | PARTIAL — candidate query mapping; not validated |
| AZURE-APIM-CLASSIC-MZK9-GH0-S02 | AZURE-APIM-CLASSIC-MZK9-GH0-E02 | Potential exposed secret access or change | Q007; Q008 | PARTIAL — candidate query mapping; not validated |
| AZURE-APIM-CLASSIC-MZK9-GH0-S03 | AZURE-APIM-CLASSIC-MZK9-GH0-E03 | Potential use of downstream service identity or key | Q009; Q010; Q011 | PARTIAL — candidate query mapping; not validated |

[Machine-readable scenario coverage matrix](../../../validation/azure-apim-classic-mzk9-gh0/scenario-coverage.csv).

### MITRE ATT&CK mapping (investigation hypotheses)

| Technique | ID |
| --- | --- |
| Exploit Public-Facing Application; Unsecured Credentials | T1190; T1552 |
| Steal Application Access Token; Valid Accounts: Cloud Accounts | T1528; T1078.004 |
| Cloud Service Discovery; Cloud Infrastructure Discovery | T1526; T1580 |
| Use Alternate Authentication Material: Application Access Token | T1550.001 |
| Data from Cloud Storage | T1530 |

---

<a name="v2-09"></a>

## 09. Business impact and blast radius

Assess APIM management plane and downstream secret access dependencies, conditional identity and downstream resource exposure, continuity and owner acceptance. Do not treat potential impact as observed impact.

<a name="section-05"></a>

### CREDENTIAL EXPOSURE / 05 — Map the downstream blast radius

Determine each credential’s issuer, permissions, consumers, lifetime and whether the old value remains valid.

```mermaid
flowchart TD
    node_apim["APIM Classic · Stored / referenced secrets"] --> node_named["Named Values · Backend keys / passwords"]
    node_apim --> node_identity["Identity credentials · OIDC / app secrets"]
    node_apim --> node_keys["APIM keys / tokens · Subscription / management"]
    node_named --> node_data["Data services · SQL / storage / messaging"]
    node_identity --> node_graph["Entra / Graph · Token and resource access"]
    node_keys --> node_apis["APIs / AI services · Direct or gateway usage"]
```

*Figure 4. Potential credential dependencies. Actual blast radius is determined by permissions, validity and reachable services.*

| Credential class | Required response / investigation |
| --- | --- |
| Named Values (plain or secret) | Identify each backend and issuer; include secrets embedded in policies and configuration. |
| Key Vault references | Rotate at issuer where exposure cannot be ruled out; refresh references, verify versions and review SecretGet. |
| Identity provider / OIDC | Replace client secrets, review app permissions and service-principal sign-ins. |
| APIM subscription keys | Regenerate primary/secondary keys in a controlled sequence; examine abnormal gateway consumption. |
| Management API keys / tokens | Revoke or regenerate applicable customer keys; disable unused legacy access after dependency review. |
| Backend credentials / certificates | Replace passwords, keys and private-key material where present; verify issuer revocation and application health. |
| AI / storage / messaging / external APIs | Review usage, egress, billing, sensitive data and third-party audit logs. Rotate at each provider. |

> [!NOTE]
> **Managed identity:** inspect access scope, sign-ins and target-side audit logs. Restrict or disable access when necessary; managed identities are not rotated in the same way as application client secrets. No claim of token extraction is established for this incident.

<a name="v2-10"></a>

## 10. Dedicated IOC and IOA intelligence register

Existing source-attributed indicators and IOAs are retained below where available. [CSV](../../../indicators/azure-apim-classic-mzk9-gh0/source-rows.csv) and [JSON](../../../indicators/azure-apim-classic-mzk9-gh0/source-rows.json) are source-table staging records, not a normalized verified IOC list or blocklist. Public source-category reconciliation and individual indicator IDs/validity checks remain outstanding. No absent-category assumption is made.

<a name="quality-ioc"></a>

### DEDICATED IOC AND IOA REGISTER

| Type | Indicator / artifact | Evidence classification and scope | Source / date | Confidence / pivot |
|---|---|---|---|---|
| Advisory ID | MZK9-GH0 | Provider advisory identifier, not IOC | Original report references; 19–25 Nov 2026 | High as scope identifier; consult tenant Service Health |
| Management activity | Unexpected APIM administrative caller or secret access | Behavioral lead; original hunts 02–04 | Original report evidence register | Investigate exact asset, caller, operation and time |
| Identity | Unfamiliar principal or source in downstream identity logs | Behavioral hypothesis | Original hunts 05–08 | Correlate with tenant and key exposure |
| Credential | Use of superseded key or secret after rotation | Behavioral hypothesis | Original rotation workflow | Escalate confirmed old-key usage; distinguish cached clients |

No publicly validated campaign IP, domain, hash, filename or malicious account is established in the original evidence register. Do not promote secondary feed values or secret material to public IOCs. Use the original inventory, administrative, vault, Entra, gateway and Graph hunts 01–08; collect tenant-specific confirmed caller IDs, source IPs, operations and timestamps through the restricted provider advisory and authorized incident evidence. This addition makes the IOC/IOA location explicit without duplicating or reducing the original 11 KQL blocks.

**Change history:** 28 Nov 2026 IST — added a dedicated indicator register, cross-referencing existing detailed hunts and source limitations. Original evidence, publication date and hunting sections retained.

<a name="v2-11"></a>

## 11. Telemetry and forensic visibility

Use actual collected logs, retention and supported product telemetry; note missing historical periods. Preserve read-only evidence with collector, UTC, scope, hash and chain of custody.

<a name="section-07"></a>

### FORENSIC VISIBILITY / 07 — Telemetry and detection coverage

> [!WARNING]
> Missing management logs are a central risk. Build an evidence chain across control plane, identity and target systems.

```mermaid
flowchart TD
    node_arm["ARM activity · AzureActivity"] --> node_soc["SOC correlation · Asset + actor + time"]
    node_gateway["Gateway requests · Gateway diagnostics"] --> node_soc
    node_legacy["Legacy direct access · Reported visibility gap"] -.->|Request vendor telemetry| node_soc
    node_identity["Identity evidence · Entra sign-ins / audit"] --> node_soc
    node_target["Target-side evidence · Vault, Graph, APIs, data"] --> node_soc
```

*Figure 6. Correlate independently collected evidence. Dashed connection indicates incomplete customer visibility.*

| Source / table | Coverage / blind spot |
| --- | --- |
| `AzureActivity` | ARM administrative events; not every provider-internal or legacy operation. |
| `ApiManagementGatewayLogs` | Requests, subscription identifiers, IP, API and response status; not direct secret extraction. |
| `APIMDevPortalAuditDiagnosticLog` | Portal user and audit events, if configured; validate schema. |
| `AZKVAuditLogs` / `AzureDiagnostics` | Key Vault retrieval attempts and HTTP results; depends on diagnostics and retention. |
| `AADServicePrincipalSignInLogs` / `AADManagedIdentitySignInLogs` | App and managed identity authentication; successful sign-ins do not by themselves prove misuse. |
| `MicrosoftGraphActivityLogs` / backend audit | Subsequent Graph, storage, database and API operations; scope to linked identities. |
| Microsoft internal telemetry | Ask support for resource-specific management evidence and timestamps. |

### Evidence preparation

Confirm retention, ingestion delay, resource coverage and workspace routing. Preserve UTC timestamps, operation/correlation IDs, source addresses, identity object IDs, request targets and outcome codes. Use fixed UTC bounds for reproducible cases. Record missing periods explicitly; exporting logs after the incident does not recover events never collected.

### Evidence gaps and alternate paths

> [!TIP]
> If resource-specific tables are missing, inspect AzureDiagnostics categories and adapt field mappings before querying. Use application and identity provider records even if APIM logs are absent. Ask Microsoft for backend-managed telemetry that cannot be collected by customer diagnostics.

---

### Check that the watchlist and telemetry are populated

**KQL — Validate watchlist population**

```kusto
_GetWatchlist('APIMClassicAssets')
| summarize Rows=count(), DistinctAssets=dcount(tolower(tostring(SearchKey)))
```

**KQL — Check telemetry by subscription**

```kusto
AzureActivity
| where TimeGenerated >= ago(90d)
| where ResourceProviderValue =~ "MICROSOFT.APIMANAGEMENT"
| summarize Records=count(), FirstSeen=min(TimeGenerated),
    LastSeen=max(TimeGenerated), Statuses=make_set(ActivityStatusValue, 20)
    by SubscriptionId
| order by FirstSeen asc
```

### Evidence pivots

Cross-check IP, object ID, app ID, credential version and UTC time against target-side logs. A sign-in can be legitimate even when the source is new; require corroboration such as unapproved resource access or actions.

<a name="v2-12"></a>

## 12. Indicator-based threat hunting

Use exact source-attributed and time-scoped IOC matches only where applicable; exposure artifacts are not malicious indicators. See [indicator register](#v2-10) and [query inventory](../../../validation/azure-apim-classic-mzk9-gh0/README.md). Unmapped/unsupported matches remain an explicit review gap.

<a name="v2-13"></a>

## 13. Behavior-based threat hunting

Use the scenario-specific hunts and candidate behaviors below; interpret results in product context. No live testing or deployment is asserted.

<a name="section-11"></a>

### DETECTION ENGINEERING / 11 — Hunt 04 | Secret access and changes

Search sensitive management actions without requiring a burst or unfamiliar source. Validate operation strings against Hunt 01.

<details open>
<summary><strong>KQL — Hunt sensitive actions</strong></summary>

```kusto
let Assets = _GetWatchlist('APIMClassicAssets')
    | project APIMId=tolower(tostring(SearchKey)) | distinct APIMId;
let ParentPattern = @"^(/subscriptions/[^/]+/resourcegroups/[^/]+/"
    @"providers/microsoft\.apimanagement/service/[^/]+)(?:/|$)";
AzureActivity
| where TimeGenerated >= ago(90d)
| where ResourceProviderValue =~ "MICROSOFT.APIMANAGEMENT"
| extend APIMId=extract(ParentPattern,1,tolower(coalesce(_ResourceId,ResourceId)))
| where APIMId in (Assets)
| extend Op=tolower(OperationNameValue)
| extend Category=case(
    Op contains "listsecrets" or Op contains "listvalue"
        or Op contains "listkeys", "Credential retrieval",
    Op contains "regenerate", "Credential regeneration",
    Op contains "/policies/" and Op endswith "/write", "Policy change",
    Op contains "/namedvalues/" and Op endswith "/write", "Named Value change",
    Op contains "/backends/" and Op endswith "/write", "Backend change",
    Op contains "/identityproviders/" or Op contains "/openidconnectproviders/",
        "Identity configuration",
    Op endswith "/delete", "Resource deletion", "Other")
| where Category != "Other"
| project TimeGenerated, Category, Caller, CallerIpAddress, OperationNameValue,
    ActivityStatusValue, SubscriptionId, APIMId, _ResourceId, CorrelationId
| order by TimeGenerated desc
```

</details>

### Configuration integrity review

| Object | Compare with known-good baseline |
| --- | --- |
| Policies (global/API/product/operation) | Check changes to authentication, backend routing, tracing, headers and request forwarding. |
| Named Values / backends | Review added or modified references, endpoint hosts, credentials and TLS validation settings. |
| Identity providers / portal | Inspect new providers, app settings, users, groups and unexpected sign-up or subscription activity. |
| RBAC and identities | Review role grants and managed identity configuration through AzureActivity and Entra AuditLogs. |

> [!NOTE]
> Credential retrieval does not automatically prove theft, and a successful configuration operation does not establish malicious intent. Compare against approved change records and preserve configuration snapshots without exporting secrets. [5,7,10]

### High-risk configuration changes

Investigate additions of privileged role assignments, new application credentials and unexpected backend endpoints. Inspect Entra AuditLogs and AzureActivity for role and identity changes; compare against deployment manifests. A changed policy may affect multiple APIs and products.

---

<a name="v2-14"></a>

## 14. Anomaly-based threat hunting

Compare current events to a separately scoped clean baseline where applicable; tune against legitimate operations and actual telemetry coverage. See [validation](#v2-21) for remaining query checks.

<a name="section-09"></a>

### DETECTION ENGINEERING / 09 — Hunt 02 | Administrative bursts

Platform: Microsoft Sentinel / AzureActivity. Detect concentrated management operations and credential-related activity; inspired by the supplied IP-based detection. [10,14]

<details open>
<summary><strong>KQL — Detect administrative bursts</strong></summary>

```kusto
let Assets = _GetWatchlist('APIMClassicAssets')
    | project APIMId=tolower(tostring(SearchKey)) | distinct APIMId;
let ParentPattern = @"^(/subscriptions/[^/]+/resourcegroups/[^/]+/"
    @"providers/microsoft\.apimanagement/service/[^/]+)(?:/|$)";
AzureActivity
| where TimeGenerated >= ago(90d)
| where ResourceProviderValue =~ "MICROSOFT.APIMANAGEMENT"
| extend APIMId=extract(ParentPattern,1,tolower(coalesce(_ResourceId,ResourceId)))
| where APIMId in (Assets)
| extend Op=tolower(OperationNameValue), IP=tostring(CallerIpAddress),
    Actor=tolower(tostring(Caller)), Status=tolower(ActivityStatusValue)
| where Status in ("success","succeeded","failed","failure")
| extend Source=iff(isnotempty(IP),IP,strcat("identity:",Actor))
| where Source != "identity:"
| extend Sensitive=Op matches regex @"/(listsecrets|listvalue|listkeys)/action$",
    Changed=Op endswith "/write" or Op endswith "/delete"
| extend OpKey=coalesce(OperationId,EventDataId,
    strcat(CorrelationId,"|",Op,"|",APIMId,"|",tostring(TimeGenerated)))
| summarize arg_max(TimeGenerated,*) by APIMId, Op, OpKey, Source
| summarize Operations=count(), OpTypes=dcount(Op),
    Instances=dcount(APIMId), Subscriptions=dcount(SubscriptionId),
    SecretOps=countif(Sensitive), Changes=countif(Changed),
    SecretSuccess=countif(Sensitive and Status in ("success","succeeded")),
    Failed=countif(Status in ("failed","failure")),
    Actors=make_set(Actor,25), IPs=make_set(IP,25),
    Resources=make_set(APIMId,50), OpNames=make_set(Op,50),
    Correlations=make_set(CorrelationId,50), FirstSeen=min(TimeGenerated),
    LastSeen=max(TimeGenerated) by Source, TimeWindow=bin(TimeGenerated,5m)
| where Operations >= 25 or Instances >= 3 or SecretOps >= 3 or SecretSuccess > 0
| extend Priority=case(SecretSuccess > 0 and Instances >= 3,"Critical",
    SecretOps >= 3 or SecretSuccess > 0 or (Instances >= 3 and Changes > 0),
    "High","Medium")
| extend Rank=case(Priority == "Critical",3,Priority == "High",2,1)
| order by Rank desc, SecretSuccess desc, Operations desc
```

</details>

| Condition (5 min) | Triage priority |
| --- | --- |
| ≥25 completed operations or ≥3 instances | Medium; investigate automation / shared IPs. |
| ≥3 credential operations or 1 successful retrieval | High; validate the credential owner and scope. |
| Successful retrieval + ≥3 instances | Critical investigation priority, not confirmed compromise. |

Improvements: exact asset matching; completed-operation deduplication; source fallback to caller; target and correlation context. Terminal filtering can miss incomplete events. Fixed bins can split bursts: rerun with a shifted window. Thresholds are analyst defaults, not campaign IOCs.

<a name="section-10"></a>

### DETECTION ENGINEERING / 10 — Hunt 03 | Novel callers and sources

Detect low-volume activity that a burst threshold may miss. A 60-day historical baseline precedes a seven-day review window.

<details open>
<summary><strong>KQL — Identify novel callers and sources</strong></summary>

```kusto
let Review = 7d;
let Baseline = 60d;
let Assets = _GetWatchlist('APIMClassicAssets')
    | project APIMId=tolower(tostring(SearchKey)) | distinct APIMId;
let ParentPattern = @"^(/subscriptions/[^/]+/resourcegroups/[^/]+/"
    @"providers/microsoft\.apimanagement/service/[^/]+)(?:/|$)";
let A = materialize(AzureActivity
    | where TimeGenerated >= ago(Baseline + Review)
    | where ResourceProviderValue =~ "MICROSOFT.APIMANAGEMENT"
    | extend APIMId=extract(ParentPattern,1,
        tolower(coalesce(_ResourceId,ResourceId)))
    | where APIMId in (Assets)
    | where isnotempty(CallerIpAddress) and isnotempty(Caller)
    | extend Actor=tolower(Caller), IP=CallerIpAddress
    | project TimeGenerated, Actor, IP, APIMId,
        OperationNameValue, ActivityStatusValue, CorrelationId);
let Known = A | where TimeGenerated < ago(Review)
    | distinct Actor, IP, APIMId;
A | where TimeGenerated >= ago(Review)
| join kind=leftanti Known on Actor, IP, APIMId
| summarize FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated),
    Events=count(), Operations=make_set(OperationNameValue,30),
    Results=make_set(ActivityStatusValue,10),
    Resources=make_set(APIMId,30), Correlations=make_set(CorrelationId,30)
    by Actor, IP
| order by Events desc
```

</details>

### Historical investigation window

> [!IMPORTANT]
> For this incident, freeze review boundaries around the suspected exposure period and extend beyond 19 November to catch post-mitigation reuse. A recent rolling seven-day window may miss early activity if the query is run weeks later. Retain exact UTC times and correlate to the relevant resource ID.

<a name="v2-15"></a>

## 15. Identity and downstream resource hunting

Review human and workload identities, trust relationships and downstream activity only in scope. Correlate native audit and resource-owner evidence; see [scenario matrix](#v2-08).

<a name="section-12"></a>

### DETECTION ENGINEERING / 12 — Hunts 05–06 | Vault and identity

Investigate potentially stolen credentials at the systems where they are used. Scope IDs using the dependency inventory.

### 05 Key Vault audit: reads and enumeration

**KQL — Key Vault audit**

```kusto
let Vaults=dynamic([]); // Populate full lowercase vault resource IDs
AZKVAuditLogs
| where TimeGenerated >= ago(90d)
| where tolower(_ResourceId) in (Vaults)
| where OperationName in~ ("SecretGet","SecretList","SecretListVersions")
| extend Actor=tostring(Identity), IP=tostring(CallerIpAddress),
    Allowed=toint(HttpStatusCode) between (200 .. 299)
| summarize Requests=count(),
    SuccessfulGets=countif(OperationName =~ "SecretGet" and Allowed),
    Lists=countif(OperationName in~ ("SecretList","SecretListVersions")),
    Targets=make_set(RequestUri,50), Codes=make_set(HttpStatusCode,10),
    VaultCount=dcount(_ResourceId), VaultIds=make_set(_ResourceId,25),
    FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated)
    by Actor, IP, Window=bin(TimeGenerated,10m)
| where Requests >= 20 or VaultCount >= 3 or SuccessfulGets > 0
| order by SuccessfulGets desc, Requests desc
```

A successful SecretGet indicates a value was returned; list operations expose identifiers/metadata. Pivot to individual events and exact secret URIs. The identity object is retained for initial review; extract stable object IDs from actual claims for production correlation. [11]

### 06 Entra service principals and managed identities

**KQL — Entra workload identity sign-ins**

```kusto
let AppIds=dynamic([]); // Populate app client IDs
let MIObjectIds=dynamic([]); // Populate managed identity principal IDs
union withsource=LogType AADServicePrincipalSignInLogs,
    AADManagedIdentitySignInLogs
| where TimeGenerated >= ago(90d)
| where AppId in~ (AppIds) or ServicePrincipalId in~ (MIObjectIds)
| summarize SignIns=count(), FirstSeen=min(TimeGenerated),
    LastSeen=max(TimeGenerated), Results=make_set(ResultType,10),
    Resources=make_set(ResourceDisplayName,25)
    by LogType, AppId, ServicePrincipalId, ServicePrincipalName, IPAddress
| order by LastSeen desc
```

Investigate unfamiliar IPs, resources, credential IDs (where present), unusual sign-in frequency and post-rotation success. If a table is unavailable, run the other separately. Empty scope arrays intentionally return no results until populated. [12,15]

<a name="section-13"></a>

### DETECTION ENGINEERING / 13 — Hunts 07–08 | Gateway and Graph

Extend coverage beyond management activity. A stolen subscription key may be reused at the gateway; stolen app credentials may be used directly against downstream services.

### 08 Graph requests by exposed application identities

**KQL — Graph activity by application**

```kusto
let AppIds=dynamic([]); // Populate APIM-linked application IDs
MicrosoftGraphActivityLogs
| where TimeGenerated >= ago(90d)
| where AppId in~ (AppIds)
| summarize Requests=count(), FirstSeen=min(TimeGenerated),
    LastSeen=max(TimeGenerated), URIs=make_set(RequestUri,30),
    Methods=make_set(RequestMethod,10), Codes=make_set(ResponseStatusCode,15)
    by AppId, IPAddress
| order by Requests desc
```

Review read/write operations against directory, mail, files and other resources only where the app had those permissions. Graph logging must have been enabled. Inspect raw event IDs, target and response status before attributing impact. [17]

<a name="v2-16"></a>

## 16. Product-native forensic investigation

Use product-supported audit/configuration and approved read-only collection; do not invent native schemas or assume endpoint sensor availability. Where procedure details remain incomplete, see [validation manifest](../../../validation/azure-apim-classic-mzk9-gh0/manifest.json).

<a name="v2-17"></a>

## 17. Detection engineering

The [query inventory](../../../validation/azure-apim-classic-mzk9-gh0/README.md) links the existing KQL files. Historical hunts are not scheduled analytics or custom detections until event identifiers, entity mappings, ingestion latency, tuning and deployment evidence are reviewed. The 27-field hunt specification is not certified merely by this reorganization.

### Implementation notes

Keep the IP-only grouping for shared-source detection, then pivot by individual actor and resource. Examine failed and successful attempts separately. Use operation IDs to investigate repeated terminal records and compare event time with ingestion time before setting a scheduled lookback.

---

### Hunt interpretation

| Signal | Validate before escalation |
| --- | --- |
| New actor / IP / resource tuple | Check approved deployment, identity ownership, VPN/NAT or CI/CD changes and ticket history. |
| New resource for known identity | Examine expansion of RBAC, cross-subscription permissions and associated sensitive operations. |
| Few events from an unfamiliar source | Inspect individual actions rather than dismissing activity below volume threshold. |
| Empty or sparse baseline | Do not treat all new activity as anomalous; confirm retention and use change records. |

### Enrichment fields for analyst review

Retain the source IP, resolved user or service-principal object ID, affected APIM resource ID, correlation ID, exact operation name and result. Compare with identity sign-ins and authorization changes within the same period. Do not include credential values in alert custom details.

---

### 07 New source for APIM subscription-key identifier

<details open>
<summary><strong>KQL — New gateway subscription source</strong></summary>

```kusto
let Review=7d;
let Assets=_GetWatchlist('APIMClassicAssets')
    | project APIMId=tolower(tostring(SearchKey)) | distinct APIMId;
let G=materialize(ApiManagementGatewayLogs
    | where TimeGenerated >= ago(67d)
    | extend APIMId=tolower(_ResourceId)
    | where APIMId in (Assets)
    | where isnotempty(ApimSubscriptionId) and isnotempty(CallerIpAddress)
    | project TimeGenerated, APIMId, ApimSubscriptionId, CallerIpAddress,
        ApiId, ResponseCode);
let Known=G | where TimeGenerated < ago(Review)
    | distinct APIMId, ApimSubscriptionId, CallerIpAddress;
G | where TimeGenerated >= ago(Review)
| join kind=leftanti Known on APIMId, ApimSubscriptionId, CallerIpAddress
| summarize Requests=count(), FirstSeen=min(TimeGenerated),
    LastSeen=max(TimeGenerated), APIs=make_set(ApiId,30),
    Statuses=make_set(ResponseCode,15)
    by APIMId, ApimSubscriptionId, CallerIpAddress
| order by Requests desc
```

</details>

> [!NOTE]
> Subscription identifier is not the secret key. Validate new customers, legitimate network changes, success/error patterns and rate limits. Inspect downstream request logs and AI service consumption where applicable. [16]

### Additional downstream coverage

Use database audit, StorageBlobLogs, application access logs, firewall logs, third-party audit and billing telemetry as appropriate. Evaluate direct backend access, unexpected API volume, data reads or export events and resource access after credential revocation.

### Developer portal and tracing pivots

Review configured developer-portal audit records for unexpected sign-ups, new subscriptions or account changes. Inspect trace-related management actions and available gateway trace telemetry. Compare to support tickets and authorized debugging sessions; avoid collecting raw payloads or secrets unnecessarily. [5,16]

---

### Scheduled analytics deployment

Use historical queries for retrospective hunting; for scheduled rules, begin with 5-minute frequency and 20-minute lookback, calibrated to measured ingestion lag and supported rule settings. Deduplicate completed windows, group related alerts by source and resource, map individual account/IP/resource entities rather than arrays, and retain full arrays as custom details. Do not automate destructive revocation without approved procedures.

<a name="v2-18"></a>

## 18. SOC triage and investigation playbook

Use the [report-specific investigation playbook](../../../playbooks/azure-apim-classic-mzk9-gh0.md) as a triage navigation aid and consult the source-specific response procedures. Severity and escalation depend on corroborated local evidence, safety and continuity.

### Escalation criteria

Prioritize successful access from an unexplained source, repeated failed attempts against several secrets, or activity that continues after revocation. Verify normal APIM secret refresh and scheduled workload behavior before concluding that a Key Vault read or service-principal sign-in is malicious.

---

<a name="section-14"></a>

### SOC OPERATIONS / 14 — Triage, rule deployment and ATT&CK

> [!IMPORTANT]
> Translate hunting results into a consistent investigation process. No single query proves exploitation of the APIM vulnerability.

```mermaid
flowchart TD
    node_detect["01. Detect signal · Burst / new source"] --> node_validate["02. Validate context · Asset, actor, change"]
    node_validate --> node_correlate["03. Correlate evidence · Vault, Entra, target"]
    node_correlate --> node_assess{"04. Assess outcome · Unauthorized access?"}
    node_assess -->|Suspected or confirmed misuse| node_contain["05. Contain and rotate · Issuer and consumers"]
    node_assess -->|Benign finding| node_record["06. Record disposition · Evidence / residual risk"]
    node_contain --> node_record
```

*Figure 7. Analyst investigation sequence. Escalate active misuse immediately; benign results proceed to documented closure.*

| Signal | SOC action |
| --- | --- |
| Burst / cross-instance access | Check CI/CD identity, deployment records and shared NAT; expand investigation across subscriptions. |
| Secret retrieval / policy change | Confirm authorization and exact target; inspect downstream use and integrity. |
| New identity or IP | Validate ownership, source, credential and expected workload patterns. |
| Target-side unauthorized access | Escalate as confirmed credential misuse where evidence supports it; contain and preserve evidence. |

<a name="v2-19"></a>

## 19. Containment, remediation and recovery

Follow supported remediation and recovery guidance; preserve evidence, coordinate service-owner changes, maintain rollback and rotate potentially exposed credentials in dependency order. No operational action was performed.

<a name="section-06"></a>

### INCIDENT RESPONSE / 06 — Containment and safe credential rotation

Parallelize evidence preservation, runtime verification and credential remediation under an incident commander.

### Verify provider mitigation

In Azure portal, open Service Health → Security advisories → MZK9-GH0 → Impacted Resources. Review Health History and all relevant subscriptions with appropriate security permissions. Export the latest revision. [8]

```text
https://<your-gateway-hostname>/internal-status-0123456789abcdef
```

| Runtime pattern | NSM minimum / action |
| --- | --- |
| 0.52.x | 0.52.31936 or higher |
| 0.53.x | 0.53.31938 or higher |
| Other formats | Check SKU; v2/Consumption use different patterns. Contact Microsoft for ambiguous or below-threshold builds. |

### Credential replacement workflow

```mermaid
flowchart TD
    node_map["01. Map dependencies · Issuer, consumers, owner"] --> node_create["02. Create replacement · New key or secret"]
    node_create --> node_update["03. Update consumers · APIM, vault, backends"]
    node_update --> node_validate["04. Validate traffic · Test, monitor, refresh"]
    node_validate --> node_revoke["05. Revoke old value · At issuing system"]
    node_revoke --> node_verify["06. Verify rejection · Audit and monitor"]
```

*Figure 5. Normal dual-credential rotation. Active misuse may require immediate revocation before replacement, with approved outage handling.*

### Operational priorities

| When / owner | Action |
| --- | --- |
| Immediate / SOC + cloud | Preserve available logs, advisory evidence, configuration and runtime; restrict active abuse. |
| Same day / app + identity | Rotate high-privilege, internet-reachable and production credentials first; verify old values fail. |
| Next 24–72 h / IR | Complete remaining rotation, correlate downstream access, validate policies and permissions. |
| Recovery / platform | Restore services safely; review network isolation, legacy dependencies, logging, alerts and v2 migration. |

---

<a name="v2-20"></a>

## 20. Post-remediation threat hunting

Review recurrence and configuration/trust integrity after remediation. Use applicable preserved hunts with post-fix time bounds; determine monitoring duration and owner acceptance according to risk.

<a name="v2-21"></a>

## 21. Detection testing and validation

**Validation state:** No parser, synthetic, Mermaid rendering, authorized tenant backtest or deployment performed during this migration. The [per-report manifest](../../../validation/azure-apim-classic-mzk9-gh0/manifest.json) records exact code inventory and outstanding checks. Historical validation statements below retain their original scope. No maturity promotion is made.

<a name="v2-22"></a>

## 22. Incident closure criteria

Closure requires actual affected-asset disposition, trusted recovery, incident evidence review, identity and dependency checks, post-remediation monitoring and accountable owner acceptance. Unresolved telemetry/validation remains documented.

### Closure and vendor escalation

Request Microsoft’s per-resource exposure evidence, earliest exploitation date, affected network/configuration criteria, root cause, customer-inaccessible telemetry and Key Vault/identity impact. Close only when all of the following criteria are met:

- [ ] All assets reconciled.
- [ ] Runtime mitigation verified.
- [ ] Potentially exposed credentials revoked.
- [ ] Dependent systems investigated.
- [ ] Suspicious evidence resolved or escalated.
- [ ] Residual gaps accepted by the incident owner.

### Incident record: required evidence

| Record category | Minimum fields |
| --- | --- |
| Affected asset | Full resource ID, SKU, advisory revision, runtime, verification UTC. |
| Observed activity | Identity/object ID, source IP, operation, target, outcome, correlation ID. |
| Credential response | Issuer, identifier/version, consumers, replacement and revocation times. |
| Closure | Log coverage, finding disposition, owner, unresolved gaps and risk acceptance. |

Original PDF diagram artwork: Azure APIM / Key Vault icons adapted from benc-uk/icon-collection; Font Awesome Free. Markdown diagrams use Mermaid.

<a name="v2-23"></a>

## 23. References and unresolved intelligence gaps

**Revision history:** 28 November 2026 IST — reorganized existing content into the 24-section v2.0 structure; preserved original report URL, source references, diagrams and query bodies. Source reconciliation, normalized verified indicators, individual hunt validation and full coverage review remain PARTIAL. See [migration and quality ledger](../../../validation/Report-Quality-Ledger.md).

<a name="section-15"></a>

### GOVERNANCE / 15 — Closure criteria and source register

Sources checked 25 November 2026. Private advisory access and live query validation were outside the scope of this report.

### Reference register

<details open>
<summary><strong>17 references and source notes</strong></summary>

- [\[1\] NSM, official mitigation notice (20 Nov; updated 23 Nov)](https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)
- [\[2\] BleepingComputer, Microsoft advisory reporting (23 Nov)](https://www.bleepingcomputer.com/news/security/microsoft-azure-flaw-exploited-to-steal-customers-api-credentials/)
- [\[3\] Microsoft, rotating credentials in APIM (21 Nov)](https://techcommunity.microsoft.com/blog/IntegrationsonAzureBlog/rotating-credentials-in-azure-api-management/4575478)
- [\[4\] Microsoft, Direct Management API retirement](https://learn.microsoft.com/en-us/azure/api-management/breaking-changes/direct-management-api-retirement-march-2025)
- [\[5\] Anders Kristiansen, investigation and hunting (21 Nov)](https://anderskristiansen.com/post/2026/apim-legacy-access/)
- [\[6\] Microsoft, APIM virtual network concepts](https://learn.microsoft.com/en-us/azure/api-management/virtual-network-concepts)
- [\[7\] Microsoft, APIM Named Values and Key Vault references](https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-properties)
- [\[8\] Microsoft, Service Health impacted resources](https://learn.microsoft.com/en-us/azure/service-health/impacted-resources-security)
- [\[9\] Microsoft, Sentinel watchlist queries](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [\[10\] Microsoft, AzureActivity schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)
- [\[11\] Microsoft, AZKVAuditLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azkvauditlogs)
- [\[12\] Microsoft, AADServicePrincipalSignInLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadserviceprincipalsigninlogs)
- [\[13\] Cloud Security Alliance, AI gateway risk (24 Nov)](https://labs.cloudsecurityalliance.org/research/csa-research-note-azure-apim-classic-secret-theft-20261124-c/)
- \[14\] User-supplied administrator account and hunting query (conceptual input)
- [\[15\] Microsoft, AADManagedIdentitySignInLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs)
- [\[16\] Microsoft, ApiManagementGatewayLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apimanagementgatewaylogs)
- [\[17\] Microsoft, MicrosoftGraphActivityLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/microsoftgraphactivitylogs)

</details>

### Evidence and query limitations

> [!WARNING]
> No private advisory or customer environment was accessed. No definitive campaign IP list, public CVE, exact exploit path or attack duration was established from primary sources reviewed. The diagrams are conceptual, not forensic reconstructions. The KQL is original defensive guidance based on documented schemas and the uploaded query; it has not been executed against a live Sentinel workspace. Validate table availability, thresholds, operation names, IDs and retention before production use.
