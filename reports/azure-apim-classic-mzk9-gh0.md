# Azure API Management Classic

Norway's NSM reported that access tokens, secrets and named values in Azure API Management Classic were targeted. Patching the management service does not invalidate credentials already obtained.

## Investigate

Identify affected Classic instances, including retired gateways. Compare management activity with vault access and downstream use of each exposed identity. Retain the issuer, consumer and last-use time for each credential.

## Respond

Rotate exposed credentials at their issuers, update dependent services, verify traffic uses the replacement, and revoke the old credential. Coordinate earlier revocation if records show active misuse.

## Disclosure timeline and confidence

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

| Confidence | Finding / qualification |
| --- | --- |
| High | NSM confirms an unknown actor actively targeted access tokens, secrets and Named Values. Impact spans industries and countries. [1] |
| High | Microsoft confirms affected tiers and mitigation dates through a statement reported by BleepingComputer. [2] |
| High | Vendor instructions establish the need to rotate credentials at their issuer; replacement in APIM alone is insufficient. [3] |
| Moderate | Legacy Direct Management API is a plausible component; independent research identifies an ARM logging gap. Exact exploit path remains unconfirmed. [4,5] |
| Unverified | Administrator alleges authentication bypass to a system user, Key Vault access using an administrator token and silent global patch. These are not independently established. [2,14] |
| Unknown | Earliest exploitation, actor attribution, precise exposure criteria, customer count, definitive campaign IOCs and public CVE/CVSS. |

**Victim context:** NSM identifies Equinor and Skagerak Energi among affected organizations. Their public statements should not be interpreted as confirmation of stolen data or operational disruption. [1,2]

> [!WARNING]
> No validated campaign-specific IOC set or public exploit identifier was established from the primary sources reviewed. Treat IP addresses from secondary feeds as leads until corroborated with trusted intelligence and tenant evidence. Microsoft’s restricted advisory remains the authoritative source for subscription-specific impact. [1,2]

## Affected versions and exposure

Use advisory-listed resource IDs as the primary scope and reconcile them with present and historical inventories.

| APIM SKU | Advisory scope | Classic VNet injection |
| --- | --- | --- |
| Developer | Affected tier | Supported |
| Basic | Affected tier | Not supported |
| Standard | Affected tier | Not supported |
| Premium | Affected tier | Supported |
| Consumption | Reported excluded | Not applicable |
| Basic v2 / Standard v2 / Premium v2 | Reported excluded | Different model |

Microsoft reportedly tied exposure to deviations from documented best practices. The administrator claims their configuration was the default. These assertions do not resolve the technical root cause. Classic Basic and Standard lack full VNet injection; public ingress and management isolation are different controls. Assess what was technically available at deployment time and record compensating controls. [2,6]

Include development, test, disaster recovery, forgotten subscriptions, acquired tenants and assets deleted or migrated during the review period. A current Resource Graph snapshot alone cannot prove historical configuration. Export advisory records and infrastructure change history.

> [!NOTE]
> Exposure is a vulnerability or accessible credential; compromise requires evidence of unauthorized access or use. Record them separately. An excluded tier can still be a downstream target if it trusts a credential obtained from an affected Classic deployment.

Start with credentials capable of administrative access, broad data access, cross-tenant authentication or direct internet access. Next rotate scoped backend and subscription keys. Include non-production secrets if reused in production. Track dependencies and revocation evidence separately from replacement status.

Platform: Azure Resource Graph (inventory) and Log Analytics (telemetry checks). Scope all authorized subscriptions.

**KQL — Inventory affected Classic assets**

Export full normalized APIM resource IDs to a Sentinel watchlist named APIMClassicAssets, with the APIMId column selected as SearchKey. Include migrated or deleted instances from historic CMDB and advisory exports. Preserve a dated snapshot of the asset list. [9]

**KQL — Inspect operation names**

| Prerequisite | Validation |
| --- | --- |
| Resource IDs | Exact parent ID, lowercase, no trailing slash; avoid substring or service-name-only matching. |
| Coverage | Compare known asset subscriptions with observed subscriptions; no activity can also mean no events. |
| Identity map | Maintain app client IDs, service principal object IDs, APIM managed identity IDs and vault IDs. |
| Time window | Use 90 days or maximum retention for initial hunting; select a fixed pre/post-mitigation window for evidence. |

## Business impact and telemetry

Assess APIM management plane and downstream secret access dependencies, conditional identity and downstream resource exposure, continuity and owner acceptance. Do not treat potential impact as observed impact.

Determine each credential’s issuer, permissions, consumers, lifetime and whether the old value remains valid.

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

> [!WARNING]
> Missing management logs are a central risk. Build an evidence chain across control plane, identity and target systems.

| Source / table | Coverage / blind spot |
| --- | --- |
| `AzureActivity` | ARM administrative events; not every provider-internal or legacy operation. |
| `ApiManagementGatewayLogs` | Requests, subscription identifiers, IP, API and response status; not direct secret extraction. |
| `APIMDevPortalAuditDiagnosticLog` | Portal user and audit events, if configured; validate schema. |
| `AZKVAuditLogs` / `AzureDiagnostics` | Key Vault retrieval attempts and HTTP results; depends on diagnostics and retention. |
| `AADServicePrincipalSignInLogs` / `AADManagedIdentitySignInLogs` | App and managed identity authentication; successful sign-ins do not by themselves prove misuse. |
| `MicrosoftGraphActivityLogs` / backend audit | Subsequent Graph, storage, database and API operations; scope to linked identities. |
| Microsoft internal telemetry | Ask support for resource-specific management evidence and timestamps. |

Confirm retention, ingestion delay, resource coverage and workspace routing. Preserve UTC timestamps, operation/correlation IDs, source addresses, identity object IDs, request targets and outcome codes. Use fixed UTC bounds for reproducible cases. Record missing periods explicitly; exporting logs after the incident does not recover events never collected.

> [!TIP]
> If resource-specific tables are missing, inspect AzureDiagnostics categories and adapt field mappings before querying. Use application and identity provider records even if APIM logs are absent. Ask Microsoft for backend-managed telemetry that cannot be collected by customer diagnostics.

**KQL — Validate watchlist population**

**KQL — Check telemetry by subscription**

Cross-check IP, object ID, app ID, credential version and UTC time against target-side logs. A sign-in can be legitimate even when the source is new; require corroboration such as unapproved resource access or actions.

## Incident response and recovery

Prioritize successful access from an unexplained source, repeated failed attempts against several secrets, or activity that continues after revocation. Verify normal APIM secret refresh and scheduled workload behavior before concluding that a Key Vault read or service-principal sign-in is malicious.

| Signal | SOC action |
| --- | --- |
| Burst / cross-instance access | Check CI/CD identity, deployment records and shared NAT; expand investigation across subscriptions. |
| Secret retrieval / policy change | Confirm authorization and exact target; inspect downstream use and integrity. |
| New identity or IP | Validate ownership, source, credential and expected workload patterns. |
| Target-side unauthorized access | Escalate as confirmed credential misuse where evidence supports it; contain and preserve evidence. |

Parallelize evidence preservation, runtime verification and credential remediation under an incident commander.

In Azure portal, open Service Health → Security advisories → MZK9-GH0 → Impacted Resources. Review Health History and all relevant subscriptions with appropriate security permissions. Export the latest revision. [8]

| Runtime pattern | NSM minimum / action |
| --- | --- |
| 0.52.x | 0.52.31936 or higher |
| 0.53.x | 0.53.31938 or higher |
| Other formats | Check SKU; v2/Consumption use different patterns. Contact Microsoft for ambiguous or below-threshold builds. |

| When / owner | Action |
| --- | --- |
| Immediate / SOC + cloud | Preserve available logs, advisory evidence, configuration and runtime; restrict active abuse. |
| Same day / app + identity | Rotate high-privilege, internet-reachable and production credentials first; verify old values fail. |
| Next 24–72 h / IR | Complete remaining rotation, correlate downstream access, validate policies and permissions. |
| Recovery / platform | Restore services safely; review network isolation, legacy dependencies, logging, alerts and v2 migration. |

Request Microsoft’s per-resource exposure evidence, earliest exploitation date, affected network/configuration criteria, root cause, customer-inaccessible telemetry and Key Vault/identity impact. Close only when all of the following criteria are met:

- [ ] All assets reconciled.
- [ ] Runtime mitigation verified.
- [ ] Potentially exposed credentials revoked.
- [ ] Dependent systems investigated.
- [ ] Suspicious evidence resolved or escalated.
- [ ] Residual gaps accepted by the incident owner.

| Record category | Minimum fields |
| --- | --- |
| Affected asset | Full resource ID, SKU, advisory revision, runtime, verification UTC. |
| Observed activity | Identity/object ID, source IP, operation, target, outcome, correlation ID. |
| Credential response | Issuer, identifier/version, consumers, replacement and revocation times. |
| Closure | Log coverage, finding disposition, owner, unresolved gaps and risk acceptance. |

Original PDF diagram artwork: Azure APIM / Key Vault icons adapted from benc-uk/icon-collection; Font Awesome Free. Markdown diagrams use Mermaid.

## Publication evidence, 29 November 2026

NSM documented targeting of credentials held in Azure API Management and recommended credential rotation. [Primary source](https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)

All 11 KQL blocks passed syntax parsing. Offline semantic analysis returned no diagnostics for 5 of 11 exports.

- [Q002](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q002.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q005](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q005.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q006](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q006.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q007](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q007.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q010](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q010.kql) bound successfully on a second offline check using a declared schema for this dependency: APIMClassicAssets watchlist exposing the configured SearchKey. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/sentinel/watchlists-queries)
- [Q001](https://github.com/intomonx/CTI-TH/blob/5a2e32578dff8950ea36db52073671eefafab0d0/detections/Unclassified/azure-apim-classic-mzk9-gh0/Q001.kql) bound successfully on a second offline check using a declared schema for this dependency: Azure Resource Graph Resources table with the resource fields used in the export. Confirm the actual workspace or service configuration before use. [Platform reference](https://learn.microsoft.com/en-us/azure/governance/resource-graph/concepts/query-language)

## Investigation diagrams

<details>
<summary>Incident overview</summary>

```mermaid
flowchart TD
    node_exposure["APIM exposure · Management access"] --> node_theft["Credential theft · Secrets remain valid"]
    node_theft --> node_downstream["Downstream access · Identity, APIs, data"]
    node_mitigation["19 Nov mitigation · Closes access path"] -.->|Does not revoke| node_theft
```

</details>

<details>
<summary>Architecture and trust boundaries</summary>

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

</details>

<details>
<summary>Exposure assessment</summary>

```mermaid
flowchart TD
    node_inventory["Inventory APIM · All subscriptions"] --> node_classic["Classic affected SKU · Match advisory IDs"]
    node_inventory --> node_excluded["Excluded tier · Document rationale"]
    node_classic --> node_unknown["Exposure unknown · Treat as suspected"]
    node_classic --> node_impacted["Advisory impacted · P0 response"]
    node_classic --> node_unmatched["No match · Validate coverage"]
```

</details>

<details>
<summary>Business dependencies</summary>

```mermaid
flowchart TD
    node_apim["APIM Classic · Stored / referenced secrets"] --> node_named["Named Values · Backend keys / passwords"]
    node_apim --> node_identity["Identity credentials · OIDC / app secrets"]
    node_apim --> node_keys["APIM keys / tokens · Subscription / management"]
    node_named --> node_data["Data services · SQL / storage / messaging"]
    node_identity --> node_graph["Entra / Graph · Token and resource access"]
    node_keys --> node_apis["APIs / AI services · Direct or gateway usage"]
```

</details>

<details>
<summary>Telemetry coverage</summary>

```mermaid
flowchart TD
    node_arm["ARM activity · AzureActivity"] --> node_soc["SOC correlation · Asset + actor + time"]
    node_gateway["Gateway requests · Gateway diagnostics"] --> node_soc
    node_legacy["Legacy direct access · Reported visibility gap"] -.->|Request vendor telemetry| node_soc
    node_identity["Identity evidence · Entra sign-ins / audit"] --> node_soc
    node_target["Target-side evidence · Vault, Graph, APIs, data"] --> node_soc
```

</details>

<details>
<summary>Triage decisions</summary>

```mermaid
flowchart TD
    node_detect["01. Detect signal · Burst / new source"] --> node_validate["02. Validate context · Asset, actor, change"]
    node_validate --> node_correlate["03. Correlate evidence · Vault, Entra, target"]
    node_correlate --> node_assess{"04. Assess outcome · Unauthorized access?"}
    node_assess -->|Suspected or confirmed misuse| node_contain["05. Contain and rotate · Issuer and consumers"]
    node_assess -->|Benign finding| node_record["06. Record disposition · Evidence / residual risk"]
    node_contain --> node_record
```

</details>

<details>
<summary>Recovery decisions</summary>

```mermaid
flowchart TD
    node_map["01. Map dependencies · Issuer, consumers, owner"] --> node_create["02. Create replacement · New key or secret"]
    node_create --> node_update["03. Update consumers · APIM, vault, backends"]
    node_update --> node_validate["04. Validate traffic · Test, monitor, refresh"]
    node_validate --> node_revoke["05. Revoke old value · At issuing system"]
    node_revoke --> node_verify["06. Verify rejection · Audit and monitor"]
```

</details>

## Scenario coverage

**S01** · Unexpected management-plane activity

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables AzureActivity, Resources. Evidence: AzureActivity, Resources. Hunts: Q002, Q003, Q004, Q005, Q006.
- **Defender XDR** · Query available. Existing Defender XDR query mapped to this scenario on documented tables Resources. Evidence: Resources. Hunts: Q001.

**S02** · Potential exposed secret access or change

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables AZKVAuditLogs, AzureActivity. Evidence: AZKVAuditLogs, AzureActivity. Hunts: Q007, Q008.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Microsoft-operated Azure service; customer telemetry is Azure Activity, APIM gateway and Entra logs in Sentinel. Evidence: Validate affected resource and approved secret access, preserve event identifiers..

**S03** · Potential use of downstream service identity or key

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, ApiManagementGatewayLogs, MicrosoftGraphActivityLogs, Resources. Evidence: AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, ApiManagementGatewayLogs, MicrosoftGraphActivityLogs, Resources. Hunts: Q009, Q010, Q011.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Microsoft-operated Azure service; customer telemetry is Azure Activity, APIM gateway and Entra logs in Sentinel. Evidence: Review role, vault and API owner evidence; do not infer compromise from access alone..

## Hunting queries and procedures

<details>
<summary>Shared hunt specifications</summary>

| Applies to | Field | Archived guidance |
|---|---|---|
| Q001, Q002, Q003, Q004, Q005, Q006 | Intelligence and evidence | AZURE-APIM-CLASSIC-MZK9-GH0-E01 |
| Q001, Q002, Q003, Q004, Q005, Q006 | Scenario | AZURE-APIM-CLASSIC-MZK9-GH0-S01 |
| All hunts | IOC or IOA | Behavioural lead from the query logic; staged indicators are listed in the indicator export. |
| All hunts | ATT&CK mapping | Not asserted in the report for this hunt. |
| Q001, Q002, Q003, Q004, Q005, Q007 | Asset scope and parameters | Query parameters: none declared in the query. |
| All hunts | Tuning and exclusions | Add approved sources or assets to the query parameters; do not suppress unknowns. |
| All hunts | Positive example | An event inside the window that meets every filter returns a row. |
| All hunts | Negative example | An event outside the scoped assets or window, or excluded by a filter, returns no row. |
| Q001, Q002, Q003, Q004, Q005, Q006, Q007, Q010 | Edge case | A missing or empty table returns no rows; record that as a visibility gap, not a clean result. |
| All hunts | Validation at time of drafting | UNASSESSED; parser NOT EXECUTED, synthetic NOT EXECUTED, environment NOT EXECUTED. See hunt-validation.json. |
| All hunts | Frequency | On demand during the investigation; schedule only after historical review and tuning. |
| All hunts | Response and escalation | Preserve evidence, confirm with the service owner and escalate corroborated unauthorized activity to incident response. |
| Q002, Q003, Q004, Q006, Q007, Q008, Q009, Q010, Q011 | Platform | Microsoft Sentinel |
| Q003, Q004 | Hypothesis | Activity matching the query logic in AzureActivity is a lead for scenario listed in the coverage matrix. |
| Q003, Q004, Q007 | Prerequisites | Read access to Microsoft Sentinel with AzureActivity populated. |
| Q005, Q006 | Hypothesis | Activity matching the query logic in AzureActivity, Resources is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S01. |
| Q005, Q006 | Prerequisites | Read access to Microsoft Sentinel with AzureActivity, Resources populated. |
| Q007, Q008 | Intelligence and evidence | AZURE-APIM-CLASSIC-MZK9-GH0-E02 |
| Q007, Q008 | Scenario | AZURE-APIM-CLASSIC-MZK9-GH0-S02 |
| Q008, Q009, Q011 | Edge case | Placeholder parameters return no rows until real assets are supplied; report that as unexecuted, not clean. |
| Q009, Q010, Q011 | Intelligence and evidence | AZURE-APIM-CLASSIC-MZK9-GH0-E03 |
| Q009, Q010, Q011 | Scenario | AZURE-APIM-CLASSIC-MZK9-GH0-S03 |
| Q010, Q011 | Expected output | Rows with: Requests=count(), FirstSeen=min(TimeGenerated),. |
| Q010, Q011 | Severity and entities | Investigation lead until corroborated. Entities: Requests=count(), FirstSeen=min(TimeGenerated),. |

</details>

<details>
<summary>Hunting queries (11)</summary>

- [Inventory and coverage](../detections/Unclassified/azure-apim-classic-mzk9-gh0/Q001.kql) (Unclassified)
- [Q002](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q002.kql) (Sentinel)
- [Q003](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q003.kql) (Sentinel)
- [Q004](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q004.kql) (Sentinel)
- [Administrative bursts](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q005.kql) (Sentinel)
- [Novel callers and sources](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q006.kql) (Sentinel)
- [Secret access and changes](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q007.kql) (Sentinel)
- [Q008](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q008.kql) (Sentinel)
- [Q009](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q009.kql) (Sentinel)
- [Q010](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q010.kql) (Sentinel)
- [Q011](../detections/Microsoft-Sentinel/azure-apim-classic-mzk9-gh0/Q011.kql) (Sentinel)

</details>

<details>
<summary>Q001 · Inventory and coverage</summary>

- **Objective** · Platform: Azure Resource Graph (inventory) and Log Analytics (telemetry checks).
- **Data** · Tables queried: Resources.
- **Lookback** · Time range set by the caller; the query declares no ago() window.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from Resources (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in Resources is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S01.
- **Platform** · Microsoft Defender XDR Advanced Hunting
- **Native evidence fields** · Resources columns used in output: APIMId=tolower(id), ServiceName=name, subscriptionId,
- **Expected output** · Rows with: APIMId=tolower(id), ServiceName=name, subscriptionId,.
- **Prerequisites** · Read access to Microsoft Defender XDR Advanced Hunting with Resources populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: APIMId=tolower(id), ServiceName=name, subscriptionId,.

</details>

<details>
<summary>Q002 · Check that the watchlist and telemetry are populated</summary>

- **Objective** · KQL — Validate watchlist population KQL — Check telemetry by subscription.
- **Data** · Tables queried: see query.
- **Lookback** · Time range set by the caller; the query declares no ago() window.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from the queried table (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in the queried table is a lead for scenario listed in the coverage matrix.
- **Native evidence fields** · Queried table columns used in output: Rows=count(), DistinctAssets=dcount(tolower(tostring(SearchKey)))
- **Expected output** · Rows with: Rows=count(), DistinctAssets=dcount(tolower(tostring(SearchKey))).
- **Prerequisites** · Read access to Microsoft Sentinel with the queried table populated.
- **Severity and entities** · Investigation lead until corroborated. Entities: Rows=count(), DistinctAssets=dcount(tolower(tostring(SearchKey))).

</details>

<details>
<summary>Q003 · Check that the watchlist and telemetry are populated</summary>

- **Objective** · KQL — Validate watchlist population KQL — Check telemetry by subscription.
- **Data** · Tables queried: AzureActivity.
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AzureActivity (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Native evidence fields** · AzureActivity columns used in output: Records=count(), FirstSeen=min(TimeGenerated),
- **Expected output** · Rows with: Records=count(), FirstSeen=min(TimeGenerated),.
- **Severity and entities** · Investigation lead until corroborated. Entities: Records=count(), FirstSeen=min(TimeGenerated),.

</details>

<details>
<summary>Q004 · Inspect actual operation names before deploying rules</summary>

- **Objective** · KQL — Inspect operation names ---.
- **Data** · Validation
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AzureActivity (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Native evidence fields** · AzureActivity columns used in output: Events=count() by OperationNameValue, ActivityStatusValue
- **Expected output** · Rows with: Events=count() by OperationNameValue, ActivityStatusValue.
- **Severity and entities** · Investigation lead until corroborated. Entities: OperationNameValue, ActivityStatusValue.

</details>

<details>
<summary>Q005 · Administrative bursts</summary>

- **Objective** · Platform: Microsoft Sentinel / AzureActivity.
- **Data** · Tables queried: AzureActivity, Resources.
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AzureActivity, Resources (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Native evidence fields** · AzureActivity, Resources columns used in output: Operations=count(), OpTypes=dcount(Op),
- **Expected output** · Rows with: Operations=count(), OpTypes=dcount(Op),.
- **Severity and entities** · Investigation lead until corroborated. Entities: Operations=count(), OpTypes=dcount(Op),.

</details>

<details>
<summary>Q006 · Novel callers and sources</summary>

- **Objective** · Detect low-volume activity that a burst threshold may miss.
- **Data** · Tables queried: AzureActivity, Resources.
- **Lookback** · Lookback windows in the query: 7d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AzureActivity, Resources (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Native evidence fields** · AzureActivity, Resources columns used in output: FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated),
- **Asset scope and parameters** · Query parameters: Review = 7d; Baseline = 60d.
- **Expected output** · Rows with: FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated),.
- **Severity and entities** · Investigation lead until corroborated. Entities: FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated),.

</details>

<details>
<summary>Q007 · Secret access and changes</summary>

- **Objective** · Search sensitive management actions without requiring a burst or unfamiliar source.
- **Data** · Tables queried: AzureActivity.
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AzureActivity (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in AzureActivity is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S02.
- **Native evidence fields** · AzureActivity columns used in output: TimeGenerated, Category, Caller, CallerIpAddress, OperationNameValue,
- **Expected output** · Rows with: TimeGenerated, Category, Caller, CallerIpAddress, OperationNameValue,.
- **Severity and entities** · Investigation lead until corroborated. Entities: TimeGenerated, Category, Caller, CallerIpAddress, OperationNameValue,.

</details>

<details>
<summary>Q008 · 05 Key Vault audit: reads and enumeration</summary>

- **Objective** · KQL — Key Vault audit A successful SecretGet indicates a value was returned; list operations expose identifiers/metadata.
- **Data** · Tables queried: AZKVAuditLogs.
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AZKVAuditLogs (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in AZKVAuditLogs is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S02.
- **Native evidence fields** · AZKVAuditLogs columns used in output: Requests=count(),
- **Asset scope and parameters** · Query parameters: Vaults = dynamic([]). Replace the documentation example values with authorized assets before running.
- **Expected output** · Rows with: Requests=count(),.
- **Prerequisites** · Read access to Microsoft Sentinel with AZKVAuditLogs populated. Replace example parameters.
- **Severity and entities** · Investigation lead until corroborated. Entities: Requests=count(),.

</details>

<details>
<summary>Q009 · 06 Entra service principals and managed identities</summary>

- **Objective** · KQL — Entra workload identity sign-ins Investigate unfamiliar IPs, resources, credential IDs (where present), unusual sign-in frequency and post-rotation success.
- **Data** · Tables queried: AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, Resources.
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, Resources (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, Resources is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S03.
- **Native evidence fields** · AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, Resources columns used in output: SignIns=count(), FirstSeen=min(TimeGenerated),
- **Asset scope and parameters** · Query parameters: AppIds = dynamic([]); MIObjectIds = dynamic([]). Replace the documentation example values with authorized assets before running.
- **Expected output** · Rows with: SignIns=count(), FirstSeen=min(TimeGenerated),.
- **Prerequisites** · Read access to Microsoft Sentinel with AADManagedIdentitySignInLogs, AADServicePrincipalSignInLogs, Resources populated. Replace example parameters.
- **Severity and entities** · Investigation lead until corroborated. Entities: SignIns=count(), FirstSeen=min(TimeGenerated),.

</details>

<details>
<summary>Q010 · 07 New source for APIM subscription-key identifier</summary>

- **Objective** · KQL — New gateway subscription source > [!NOTE] > Subscription identifier is not the secret key.
- **Data** · Tables queried: ApiManagementGatewayLogs.
- **Lookback** · Lookback windows in the query: 67d, 7d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from ApiManagementGatewayLogs (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in ApiManagementGatewayLogs is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S03.
- **Native evidence fields** · ApiManagementGatewayLogs columns used in output: Requests=count(), FirstSeen=min(TimeGenerated),
- **Asset scope and parameters** · Query parameters: Review = 7d.
- **Prerequisites** · Read access to Microsoft Sentinel with ApiManagementGatewayLogs populated.

</details>

<details>
<summary>Q011 · 08 Graph requests by exposed application identities</summary>

- **Objective** · KQL — Graph activity by application Review read/write operations against directory, mail, files and other resources only where the app had those permissions.
- **Data** · Tables queried: MicrosoftGraphActivityLogs.
- **Lookback** · Lookback windows in the query: 90d.
- **Decision** · Any returned row is a lead for analyst review; the query sets no numeric threshold.
- **False positives** · Approved administration, maintenance and expected service traffic that match the same conditions.
- **Blind spots** · Activity absent from MicrosoftGraphActivityLogs (missing connector, retention gap or unlogged path) is not visible.
- **Follow-up** · Correlate returned entities with change records, owner inventory and the product-native audit in section 16.
- **Hypothesis** · Activity matching the query logic in MicrosoftGraphActivityLogs is a lead for scenario AZURE-APIM-CLASSIC-MZK9-GH0-S03.
- **Native evidence fields** · MicrosoftGraphActivityLogs columns used in output: Requests=count(), FirstSeen=min(TimeGenerated),
- **Asset scope and parameters** · Query parameters: AppIds = dynamic([]). Replace the documentation example values with authorized assets before running.
- **Prerequisites** · Read access to Microsoft Sentinel with MicrosoftGraphActivityLogs populated. Replace example parameters.

</details>

## Indicators and observables

[Open the 4 indicator records](../indicators/azure-apim-classic-mzk9-gh0.json). Classifications in the original register include 3 behavioral ioa, 1 unknown.

## Sources

[nsm.no](https://nsm.no/fagomrader/digital-sikkerhet/digital-hendelseshandtering/varsler-fra-nsm/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)

<details>
<summary>Source register</summary>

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

- [\[15\] Microsoft, AADManagedIdentitySignInLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs)

- [\[16\] Microsoft, ApiManagementGatewayLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apimanagementgatewaylogs)

- [\[17\] Microsoft, MicrosoftGraphActivityLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/microsoftgraphactivitylogs)

</details>

[Publication record and source revision](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/publications/2026-11-29/reports/azure-apim-classic-mzk9-gh0.md) · [Detailed platform assessment](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/azure-apim-classic-mzk9-gh0/coverage-assessment.json) · [Source evidence](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/azure-apim-classic-mzk9-gh0/source-evidence.csv) · [Recorded hunt checks](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/azure-apim-classic-mzk9-gh0/hunt-validation.json)
