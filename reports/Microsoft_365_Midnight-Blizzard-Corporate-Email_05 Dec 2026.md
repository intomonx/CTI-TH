# Midnight Blizzard · Microsoft corporate email compromise

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Investigate the trust relationship between dormant test identities and production mail. Microsoft linked an intrusion originating in a test tenant to corporate mailbox access. Removing the initial user alone leaves workload identities and their permissions to examine. [S01](#s01) [S02](#s02)

**Priority.** Escalate if an unowned test application retains production permissions or a known client reads unexpected executive, legal or security mailboxes.


> [!IMPORTANT]
> Trace the user, application object, tenant service principal, credentials and mailbox grants separately. Each has a different owner and control.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| Late November 2023 | Microsoft dates the initial password spray against a legacy account to this period. [S01](#s01) |
| 12 January 2024 | Microsoft detected the incident. [S01](#s01) |
| 19–25 January 2024 | MSRC disclosed email theft; the responder analysis described application trust and Exchange Web Services activity. [S01](#s01) [S02](#s02) |
| 8 March 2024 | MSRC reported access to some internal systems and source repositories using information from stolen mail. [S03](#s03) |

**Attribution.** Microsoft attributed its own intrusion to Midnight Blizzard. An OAuth anomaly elsewhere requires independent attribution. [S01](#s01) [S02](#s02)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["Late November 2023 · Initial access"]
    node_2["12 January 2024 · Detection"]
    node_3["19–25 January 2024 · Mail scope"]
    node_4["8 March 2024 · Scope expanded"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

A non-production identity and an OAuth application were connected to production authorization. The app boundary mattered because workload authentication can continue independently of the original user. Microsoft identified Exchange Web Services in its investigation. [S02](#s02)

| Component or authority | Trust decision and evidence |
|---|---|
| Legacy Entra test tenant | Export users, effective MFA controls and the historical test tenant owner. |
| OAuth applications and service principals | Resolve home and resource tenants, app roles, credentials and historical owners. |
| Exchange Online | Preserve audit for mailbox owners and application clients, including shared mailboxes. |

```mermaid
flowchart TD
    node_1["Legacy test identity"]
    node_2["Application ownership boundary"]
    node_3["Production workload authorization"]
    node_4["Corporate mailbox"]
    node_5["Internal resource owner"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** This was a cloud identity and authorization incident. Microsoft identified no enabling product vulnerability or patch range. [S01](#s01)

**Exposure decision.** Identify test-owned or ownerless applications with production consent. A grant establishes capability; successful workload authentication and mailbox audit establish distinct steps.

```mermaid
flowchart TD
    node_1["Legacy Entra test tenant"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Production mail grant"]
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
| Spray → test account | Observed | MFA was absent on the affected account. [S02](#s02) |
| Application authority → production mail | Observed | Reconstruct grants effective at event time. [S02](#s02) |
| Stolen correspondence → internal systems | Observed at Microsoft | Scope individual repositories and secrets against the March update. [S03](#s03) |
| Customer asset access | Unknown locally | Require a specific notification or local audit evidence. |

**Indicators of compromise.** The investigation describes residential proxies. Shared egress lacks sufficient specificity for an actor-wide IP blocklist. Preserve case-specific key IDs, client IDs and message identifiers with time bounds. [S02](#s02)

**Indicators of attack.** A new service credential, a previously unseen workload sign-in source, and mailbox reads outside the app’s business role form a stronger case when the client ID and times agree.

**Credential dependency.** User password, workload secret/certificate and secrets found in mail need separate disposition. Preserve key identifiers without copying live secret values into the case.

```mermaid
flowchart TD
    node_1["Production mail grant"]
    node_2["Corporate mailbox"]
    node_3["Internal resource owner"]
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

- [ ] Preserve test and production directory snapshots, grant history, sign-ins and Exchange audit.
- [ ] Disable the compromised identity and revoke its sessions. Remove unapproved app grants and disable implicated workload identities in the resource tenant.
- [ ] Identify mail-exposed credentials with their owners. Replace those still usable, test dependants, then verify invalidation.
- [ ] Review source-code access and audit histories for the affected accounts and repositories. Restore only approved client access.

> [!CAUTION]
> Deleting an application can remove evidence and interrupt legitimate dependencies. Preserve object IDs, grants, key IDs and owner records before removal when containment urgency allows.

```mermaid
flowchart TD
    node_1["Disable implicated principal"]
    node_2["Replace exposed credentials"]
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
| Which identity signed in? | User and workload sign-ins from both tenants | One tenant can lack the counterpart record. |
| What changed? | Directory audit, app grants and credential metadata | Current grants can differ from historical state. |
| Which messages were read? | Exchange mail audit plus client and mailbox identifiers | Bind and sync evidence have different granularity. See [S04](#s04). |

> [!WARNING]
> Graph activity alone cannot reconstruct Exchange Web Services access. Prioritize Exchange resource audit.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** Reconcile all active workload principals with directory exports, including dormant applications and test-owned clients. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory active application identities

Find applications authenticating to Exchange and identify the owner of each client.

**Platform and sources** · Microsoft Sentinel · `AADServicePrincipalSignInLogs` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
AADServicePrincipalSignInLogs
| where TimeGenerated >= ago(30d) and ResultType == "0"
| where ResourceDisplayName contains "Exchange"
| summarize LastUsed=max(TimeGenerated), Events=count(), IPs=dcount(IPAddress) by AppId, ServicePrincipalId, ServicePrincipalName, ResourceDisplayName
| order by LastUsed desc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Observed successful sign-ins enumerate active workload identities. |
| Triage and pivots | Compare returned app and tenant-specific principal IDs with directory permissions, owners and exception register. |
| False positives and baseline | Include one successful event; sanctioned sync and service integrations are routine. Review monthly and after onboarding. |
| Limitations | Silent grants and missing exports are absent; separately export app roles and credentials. |
| ATT&CK | Coverage measurement; no technique inferred. |


<a name="sec-09"></a>

## 9. Detection Engineering

Correlate an unexpected grant, a new app sign-in and resource access. Group by tenant and immutable app identifier; the user that granted consent can differ from the mailbox owner.

### H02 · Review authentication failures across accounts

Look for spray-like authentication preceding test-tenant compromise.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
SigninLogs
| where TimeGenerated >= ago(7d) and ResultType == "50126"
| where isnotempty(IPAddress) and isnotempty(UserPrincipalName)
| summarize Users=dcount(UserPrincipalName), Attempts=count(), Examples=make_set(UserPrincipalName, 5) by IPAddress, bin(TimeGenerated, 6h)
| where Users >= 3
| order by Users desc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Groups invalid-credential results across distinct users sharing a source in a six-hour window. |
| Triage and pivots | Inspect identities individually for subsequent success and corroborate with risk events and known corporate egress. |
| False positives and baseline | Three users is a pilot threshold. Shared NAT and broken clients inflate counts; compare 30 days per egress. |
| Limitations | Distributed, low-volume activity can fall below threshold. This does not identify the password attempted. |
| ATT&CK | T1110.003 · Password Spraying |

### H03 · Inspect directory changes affecting the suspect client

Find changes to the production-authorized test application.

**Platform and sources** · Microsoft Sentinel · `AuditLogs` [S08](#s08)

<details>
<summary>Show hunting query</summary>

```kusto
let caseApp = "REPLACE_WITH_VERIFIED_APP_ID";
AuditLogs
| where TimeGenerated >= ago(7d)
| where tostring(TargetResources) contains caseApp
| project TimeGenerated, ActivityDisplayName, Result, InitiatedBy, TargetResources, CorrelationId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Searches recorded targets and modified properties for the app identifier. Includes failed changes for context. |
| Triage and pivots | Repeat with both application object ID and service principal object ID. Verify initiating actor, changed value and approval. |
| False positives and baseline | Review every successful change in the case interval; certificate rollover and deployment pipelines are common. |
| Limitations | Some records carry only an object ID or put the relevant value outside TargetResources. |
| ATT&CK | T1098.001 · Additional Cloud Credentials |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare against the same identity, asset class or approved client. Retain the previous baseline when provisioning or source coverage changes.

### H04 · Find a new source for an established application

Detect unusual workload sign-in origins for mail-capable clients.

**Platform and sources** · Microsoft Sentinel · `AADServicePrincipalSignInLogs` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let activity = AADServicePrincipalSignInLogs
    | where TimeGenerated >= ago(30d) and ResultType == "0" and isnotempty(IPAddress) and isnotempty(AppId)
    | project TimeGenerated, AppId, IPAddress, ServicePrincipalName, ResourceDisplayName;
let before = activity | where TimeGenerated < ago(1d) | distinct AppId, IPAddress;
activity
| where TimeGenerated >= ago(1d)
| join kind=leftanti before on AppId, IPAddress
| summarize First=min(TimeGenerated), Last=max(TimeGenerated), Resources=make_set(ResourceDisplayName, 12) by AppId, IPAddress, ServicePrincipalName
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns unseen app/IP pairs during the last day, including clients with no prior history. |
| Triage and pivots | Verify owner, credential key, egress provider and access to the affected workload. |
| False positives and baseline | Review one novel pair for a sensitive client; baseline 29 prior days. Cloud runners can change addresses. |
| Limitations | Trusted egress reuse evades novelty. New does not mean malicious. |
| ATT&CK | T1078.004 · Cloud Accounts |

### H05 · Trace sign-ins from a case source

Scope other accounts around a source preserved from the test-tenant incident.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let caseIP = "REPLACE_WITH_VERIFIED_IP";
SigninLogs
| where TimeGenerated >= ago(7d)
| where IPAddress == caseIP
| summarize First=min(TimeGenerated), Last=max(TimeGenerated), Successes=countif(ResultType == "0"), Results=make_set(ResultType, 10) by UserId, UserPrincipalName, AppDisplayName, ResourceDisplayName
| order by Successes desc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Enumerates other identities sharing a verified source, retaining failures and successes. |
| Triage and pivots | Check which users shared the proxy legitimately. Prioritize a success inconsistent with user intent. |
| False positives and baseline | Begin with one corroborated IP and review its prior 30-day tenant prevalence. Shared VPNs can match many users. |
| Limitations | A rotating proxy can fragment a case. An IP overlap alone cannot link two compromises. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Use the stable app ID and the tenant-specific principal ID. Record key identifiers before rotation. [S05](#s05)

### H06 · Identify service credentials used during the incident

Identify which application credential may have outlived the initial account containment.

**Platform and sources** · Microsoft Sentinel · `AADServicePrincipalSignInLogs` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let caseApp = "REPLACE_WITH_VERIFIED_APP_ID";
AADServicePrincipalSignInLogs
| where TimeGenerated >= ago(7d)
| where AppId =~ caseApp
| project TimeGenerated, ServicePrincipalId, ServicePrincipalCredentialKeyId, ClientCredentialType, IPAddress, ResourceDisplayName, ResultType, CorrelationId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Shows which credential identifiers appear during successful and failed workload authentication. |
| Triage and pivots | Resolve key IDs against live and preserved registration metadata. Check expiry, issuer, owner, and deployment history. |
| False positives and baseline | Review one unexpected key on a sensitive client; planned credential overlap during rotation is typical. |
| Limitations | Key identifiers can be absent. A successful token issuance does not prove resource access. |
| ATT&CK | T1098.001 · Additional Cloud Credentials |

### H07 · Inspect administrative workload actions

Determine whether a suspected administrator changed downstream SaaS objects.

**Platform and sources** · Microsoft Defender XDR · `CloudAppEvents` [S09](#s09)

<details>
<summary>Show hunting query</summary>

```kusto
let caseObjectId = "REPLACE_WITH_USER_OBJECT_ID";
CloudAppEvents
| where Timestamp >= ago(7d) and AccountObjectId =~ caseObjectId and IsAdminOperation == true
| project Timestamp, Application, ActionType, ObjectName, IPAddress, ReportId, RawEventData
| order by Timestamp asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Selects actions flagged administrative by connected cloud applications for the suspect actor. |
| Triage and pivots | Validate affected object and resulting entitlement, review change approval, and preserve raw audit IDs. |
| False positives and baseline | Review any unapproved action; compare 30 days of role-holder duties. Delegated administration can be legitimate. |
| Limitations | Depends on Defender for Cloud Apps coverage and user identity mapping. App-only actors may have no matching user. |
| ATT&CK | T1098.003 · Additional Cloud Roles |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Review both mailbox reads and any sensitive dependencies discovered in that correspondence. Source-control and secret-store audits sit outside Exchange.

### H08 · Find audited mailbox access

Inspect audited access to each sensitive mailbox named in the incident.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S10](#s10)

<details>
<summary>Show hunting query</summary>

```kusto
let mailbox = "analyst-replace@example.invalid";
OfficeActivity
| where TimeGenerated >= ago(7d)
| where OfficeWorkload =~ "Exchange" and Operation =~ "MailItemsAccessed"
| where MailboxOwnerUPN =~ mailbox
| project TimeGenerated, MailboxOwnerUPN, UserId, ClientIP, ClientInfoString, AppId, ClientAppId, OperationProperties, Folders, OfficeId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Mailbox-owner filtering retains delegated and application access where the owner is populated. |
| Triage and pivots | Resolve bind versus sync and corroborate client, principal, folder and item identifiers with native Purview records. |
| False positives and baseline | Review every row in the suspect interval. Normal mail clients and backups generate reads; compare same-client history. |
| Limitations | Aggregation, licensing, retention and missing item detail limit estimates. A row does not count messages exfiltrated. |
| ATT&CK | T1114.002 · Remote Email Collection |

### H09 · Measure activity against downstream mailboxes

Estimate mailbox reach for the suspect production client.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S10](#s10)

<details>
<summary>Show hunting query</summary>

```kusto
let caseApp = "REPLACE_WITH_VERIFIED_APP_ID";
OfficeActivity
| where TimeGenerated >= ago(7d)
| where OfficeWorkload =~ "Exchange" and Operation =~ "MailItemsAccessed"
| where AppId =~ caseApp or ClientAppId =~ caseApp
| summarize Records=count(), FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated) by MailboxOwnerUPN, ClientIP
| order by Records desc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Lists logged mailbox owners reached by one verified client identifier. |
| Triage and pivots | Classify each owner, identify delegated/shared mailboxes, and obtain item-level evidence or record uncertainty. |
| False positives and baseline | Start at one unexpected mailbox. Approved discovery and migration tools can touch many mailboxes. |
| Limitations | Blank or mismapped client IDs and older audit intervals can exclude genuine access. |
| ATT&CK | T1114.002 · Remote Email Collection |

### H10 · Check application activity after containment

Verify that the retired application can no longer obtain fresh access.

**Platform and sources** · Microsoft Sentinel · `AADServicePrincipalSignInLogs` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let caseApp = "REPLACE_WITH_VERIFIED_APP_ID";
let cutoff = datetime(null); // Set to the recorded UTC control time.
AADServicePrincipalSignInLogs
| where isnotnull(cutoff) and CreatedDateTime between (cutoff .. (cutoff + 72h))
| where AppId =~ caseApp
| project CreatedDateTime, ResultType, ServicePrincipalCredentialKeyId, ResourceDisplayName, IPAddress, CorrelationId
| order by CreatedDateTime asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns post-control attempts by the exact app. A null cutoff produces no rows. |
| Triage and pivots | Separate approved replacement credential activity from old key reuse. Cross-check subsequent mail reads using H08–H09. |
| False positives and baseline | Review each unexplained success, starting with 72 hours; extend for source latency and application session lifetime. |
| Limitations | Previously issued tokens can access resources without a new workload sign-in. |
| ATT&CK | T1550.001 · Application Access Token |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Credential Access | T1110.003 · Password Spraying [S11](#s11) | Review authentication failures across accounts |
| Persistence / Privilege Escalation | T1098.001 · Additional Cloud Credentials [S12](#s12) | Inspect directory changes affecting the suspect client, Identify service credentials used during the incident |
| Initial Access / Persistence / Privilege Escalation | T1078.004 · Cloud Accounts [S13](#s13) | Find a new source for an established application, Trace sign-ins from a case source |
| Persistence / Privilege Escalation | T1098.003 · Additional Cloud Roles [S14](#s14) | Inspect administrative workload actions |
| Collection | T1114.002 · Remote Email Collection [S15](#s15) | Find audited mailbox access, Measure activity against downstream mailboxes |
| Lateral Movement | T1550.001 · Application Access Token [S16](#s16) | Check application activity after containment |

These mappings describe the behavior each hunt tests. Assign a technique to a local incident only after confirming the behavior in its source records.

<a name="sec-14"></a>

## 14. SOC Investigation and Response

| Disposition | Decision and handoff |
|---|---|
| Exposure only | Assign an owner to each test-to-production grant. |
| Suspected compromise | Identity engineering validates the granting actor and application credential. |
| Confirmed impact | Messaging and repository owners quantify accessed data and rotate affected secrets. |

```mermaid
flowchart TD
    node_1["Production mail grant"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Disable implicated principal"]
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
> When reconstructing mail scope, keep the mailbox owner separate from the authenticated user or application.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Account, app and grant owners document containment and trusted restoration.
- [ ] Mailbox owners record corroborated access and any item-level uncertainty.
- [ ] Repository and credential owners attest to review of downstream access.
- [ ] Post-control sign-ins and mailbox reads are reconciled. Reopen on unexplained use of an old key.

**Outstanding intelligence and telemetry.** No local tenant evidence was supplied. Customer-specific mailbox items, credentials used downstream, and visibility into test tenants remain unresolved.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [MSRC · January disclosure](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/)

<a name="s02"></a>

**S02** · [Microsoft Threat Intelligence · investigation and responder guidance](https://www.microsoft.com/en-us/security/blog/2024/01/25/midnight-blizzard-guidance-for-responders-on-nation-state-attack/)

<a name="s03"></a>

**S03** · [MSRC · March update on downstream access](https://www.microsoft.com/en-us/msrc/blog/2024/03/update-on-microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard)

<a name="s04"></a>

**S04** · [Microsoft Purview · interpreting MailItemsAccessed](https://learn.microsoft.com/en-us/purview/audit-log-investigate-accounts)

<a name="s05"></a>

**S05** · [Microsoft Entra · emergency access revocation](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)

<a name="s06"></a>

**S06** · [Microsoft Learn · AADServicePrincipalSignInLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadserviceprincipalsigninlogs)

<a name="s07"></a>

**S07** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s08"></a>

**S08** · [Microsoft Learn · AuditLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/auditlogs)

<a name="s09"></a>

**S09** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s10"></a>

**S10** · [Microsoft Learn · OfficeActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/officeactivity)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Password Spraying](https://attack.mitre.org/techniques/T1110/003/)

<a name="s12"></a>

**S12** · [MITRE ATT&CK · Additional Cloud Credentials](https://attack.mitre.org/techniques/T1098/001/)

<a name="s13"></a>

**S13** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s14"></a>

**S14** · [MITRE ATT&CK · Additional Cloud Roles](https://attack.mitre.org/techniques/T1098/003/)

<a name="s15"></a>

**S15** · [MITRE ATT&CK · Remote Email Collection](https://attack.mitre.org/techniques/T1114/002/)

<a name="s16"></a>

**S16** · [MITRE ATT&CK · Application Access Token](https://attack.mitre.org/techniques/T1550/001/)
