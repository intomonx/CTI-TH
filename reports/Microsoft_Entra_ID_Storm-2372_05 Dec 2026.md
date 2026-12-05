# Microsoft Entra ID | Storm-2372 device-code phishing

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Decision for the incident lead.** Treat an unexpected device-code sign-in followed by an unrecognized device registration or unexplained mailbox reads as a high-priority identity incident. Preserve the identifiers, revoke the affected sessions, and assign an owner to the mailbox investigation. A meeting invitation or a visit to a Microsoft sign-in page alone warrants triage.

| Question | Assessment as of 5 December 2026 |
|---|---|
| What happened? | Microsoft observed a phishing campaign that obtained user tokens and collected email through Microsoft Graph. It also documented phishing sent from compromised mailboxes. [S01](#s01) |
| Who is at risk? | Entra tenants permitting device-code sign-in, especially users with access to sensitive correspondence. Additional exposure depends on registration policy and the user's actual permissions. |
| What should change? | Inventory legitimate device-code use. Pilot restrictions in Conditional Access. Require an owner, purpose, expiry, and monitoring for each exception. [S03](#s03) |
| What does this establish locally? | This is a campaign assessment. Tenant exposure, compromise, persistence, and disclosure each need separate evidence. |

> [!IMPORTANT]
> A password reset alone does not resolve this case. Record session revocation, verify device ownership, and check affected applications for residual access. [S04](#s04) [S05](#s05)

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date | Evidence and interpretation |
|---|---|
| August 2024 | Earliest campaign activity Microsoft reported. This is a lower bound on its observations. [S01](#s01) |
| 13 February 2025 | Microsoft published its findings. It initially assessed Russian alignment with moderate confidence. Targets included governments and NGOs across multiple regions, as well as commercial and academic organizations. [S01](#s01) |
| 14 February 2025 | Microsoft updated the report with broker-associated sign-ins and registration of actor-controlled devices. [S01](#s01) |
| 31 July 2026 | Microsoft updated its attribution to an initial-access operations subcluster of Midnight Blizzard, citing technical and operational overlap. This is Microsoft's assessment. [S01](#s01) |

> [!NOTE]
> Microsoft’s attribution applies to the activity it investigated. A local case needs independent attribution evidence.

**Attribution boundary.** CERT-EU also summarized device-code campaigns involving multiple actors. A matching authentication flow cannot identify the operator in a new incident. Preserve any separate vendor notification or case-specific infrastructure evidence supporting attribution. [S02](#s02)

**Evidence vocabulary.** *Observed* denotes an event documented by the cited investigator. *Suspected* denotes a local lead awaiting corroboration. *Assessment* denotes an inference about risk or attribution. *Unknown* denotes a question the available evidence cannot resolve. The dated observations above establish neither a December 2026 intrusion nor a campaign end date.


```mermaid
flowchart TD
    node_first["Aug 2024 · observed activity"]
    node_disclose["Feb 13 2025 · disclosure"]
    node_update["Feb 14 2025 · device evidence"]
    node_assess["Jul 31 2026 · attribution update"]
    node_first --> node_disclose
    node_disclose --> node_update
    node_update --> node_assess
```

*Figure 1. Dates of observed activity, publication, and attribution revision.*


<a name="sec-03"></a>

## 3. Technical Architecture

Device authorization lets a user approve access on a separate device. The security failure in this campaign was the user's mistaken association of an approval with a meeting invitation. A successful sign-in can accurately identify the employee while the requesting client is outside the employee's control. The investigation therefore needs evidence from both sides of that trust boundary. [S01](#s01) [S06](#s06)

| Component | Exposure boundary | Version or configuration question |
|---|---|---|
| Microsoft Entra ID | User authentication, token issuance and policy evaluation | Cloud service. Check effective authentication-flow policies, exclusions and sign-in results. |
| Entra device registration | Directory identity of a device and its owner | Check permitted registration, join and enrollment populations separately. Registration alone does not imply device management or compliance. [S05](#s05) |
| Microsoft Graph and Exchange Online | Delegated access to user or shared mailbox data | Determine actual scopes, mailbox delegation and request outcomes. [S07](#s07) [S08](#s08) |
| Mail and collaboration clients | Lure delivery and possible onward targeting | Inspect the original message and delivery path. External chats may never enter enterprise mail logs. |

**Vulnerability classification.** Microsoft identified abuse of an authorization workflow and reported no enabling code vulnerability. There is no campaign CVE, affected build range, or patch threshold in its advisory. Tenant settings and entitlements determine exposure. [S01](#s01)


```mermaid
flowchart TD
    subgraph sg_user["Employee environment"]
        node_msg["Meeting invitation"]
        node_browser["User sign-in browser"]
        node_msg --> node_browser
    end
    subgraph sg_identity["Tenant identity boundary"]
        node_idp["Entra sign-in and policy"]
        node_directory["Device directory"]
    end
    subgraph sg_data["Microsoft 365 resource boundary"]
        node_graph["Graph activity"]
        node_mail["Exchange mailbox"]
        node_graph --> node_mail
    end
    node_client["Requesting client"]
    node_browser --> node_idp
    node_client --> node_idp
    node_idp --> node_directory
    node_client --> node_graph
```

*Figure 2. Trust boundaries and the records each side can supply.*


<a name="sec-04"></a>

## 4. Exposure Assessment

| Exposure test | Evidence to obtain | Decision |
|---|---|---|
| Is this flow permitted for the person and target resource? | Policy export, report-only results, exception membership and successful direct sign-ins | Classify as allowed, blocked in tested scope, or unknown. Separate policy state now from state at incident time. |
| Did this person intend the authorization? | Original invitation, user interview through a trusted channel, time, client, session and known device | Escalate an explicit denial with corroborating logs. Document approved setup with its ticket. |
| Could an unfamiliar device persist? | Registration event, owner, device object ID, asset record and management status | Treat a new unowned directory object as suspected until reconciled with IT. |
| What could the identity reach? | Delegated mailboxes, user permissions, role activation and actual resource logs | Separate permissions available, access attempted, access observed and disclosure substantiated. |

Review resource accounts used by Teams hardware before applying a blanket policy. Test affected registration workflows under report-only settings and scope exceptions to identified business needs. [S03](#s03) [S09](#s09)


```mermaid
flowchart TD
    node_scope["Check effective policy and event time"]
    node_permit["Flow permitted for this scope"]
    node_block["Enforced block in tested scope"]
    node_history["Review earlier access and exclusions"]
    node_owner["Match user intent and asset owner"]
    node_case["Investigate unexplained approval"]
    node_scope -->|Allowed| node_permit
    node_scope -->|Blocked| node_block
    node_block --> node_history
    node_permit --> node_owner
    node_owner -->|Unrecognized| node_case
```

*Figure 3. Exposure decisions for a user whose device-code activity needs review.*


<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

| Path | Evidence status | How to bound impact |
|---|---|---|
| Invitation → user authorization → delegated session | Observed by Microsoft | Link invitation and user confirmation to tenant sign-in. An MFA success can accompany the unwanted approval. [S01](#s01) |
| Session → mailbox collection or internal messages | Both observed by Microsoft | Resolve mailbox owner, message identifiers, response outcome and recipient list. Open a linked case for each recipient with an unexplained sign-in. [S01](#s01) |
| Session → new device identity → continued access | Broker variant observed by Microsoft, including primary refresh token (PRT) use | Export the device object, owner and activity. A registration event alone cannot prove PRT issuance. [S01](#s01) |
| Identity → files, subscriptions or elevated roles | Conditional analyst hypothesis | Require both appropriate prior permission and workload evidence. Verify changes against change control. |
| Mailbox → credentials mentioned in correspondence | Conditional analyst hypothesis | Identify which messages were accessible, when secrets were valid and who owns them. Limit investigation access to sensitive content. |

> [!CAUTION]
> Blocking shared Microsoft sign-in infrastructure can disrupt legitimate authentication. Scope containment to verified messages, sessions, identities and devices.

**IOCs and IOAs.** The Microsoft campaign advisory supplies no verified actor-exclusive IP, domain or file hash for this report. Its device-login URLs and Microsoft Authentication Broker are legitimate infrastructure. Treat the following sequences as indicators of attack. Promote a value to a case IOC only after recording its provenance, first/last seen time, confidence, tenant scope and expiration.

| Observable | Meaning | What raises confidence |
|---|---|---|
| Meeting lure near a device-code authorization | Suspected social engineering | User denies initiating device setup and can supply the original invitation. |
| New principal/IP pair or token-derived activity | Behavioral lead | Same session or user has unexplained mailbox reads or unfamiliar device registration. |
| Internal messages from a suspect sender | Possible lateral phishing | Preserved lure content, recipient delivery, followed by a second recipient's unauthorized approval. |
| Successful Graph calls to mailbox resources | Resource access | Correlated request identifiers, response evidence, and workload audit establish which data was exposed. |


```mermaid
flowchart TD
    node_session["Delegated session"]
    node_token["Refresh capability"]
    node_device["Unrecognized device identity"]
    node_prt["Suspected device-bound session"]
    node_mailbox["Mail available to identity"]
    node_peers["Internal recipients"]
    node_secrets["Secrets referenced in mail"]
    node_session --> node_mailbox
    node_session --> node_token
    node_token --> node_prt
    node_device --> node_prt
    node_prt --> node_mailbox
    node_mailbox --> node_peers
    node_mailbox -.-> node_secrets
```

*Figure 4. Credential dependencies and impact paths. Dashed edges mark conditional extensions.*



<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] **SOC lead** records UTC times, user object ID, session IDs and scope. Export original invitation and headers, sign-in detail, device audit, current policy and relevant workload records. Preserve originals with access controls and record collector, timestamp and integrity hash.
- [ ] **Identity responder** blocks sign-in for confirmed or high-risk compromise, revokes sessions, and records the effective action time. Review independently managed application sessions. Previously issued access can persist until application enforcement or expiry. [S04](#s04)
- [ ] **Device administrator** verifies each new object's owner outside the suspect mailbox. Disable an unauthorized device, preserve its evidence, then remove it under the incident process. Check related registrations and management enrollment. [S05](#s05)
- [ ] **Messaging responder** scopes the sent lure and recipients, preserves samples, removes matching malicious messages through approved controls, and contacts affected users through a trusted channel. Inspect delegation, forwarding and inbox rules.
- [ ] **Credential owners** invalidate verified exposed secrets and unauthorized authentication methods. Reset passwords where password exposure is plausible. Deploy replacements through the normal secret store, test dependent services, and verify that old credentials fail.
- [ ] **Identity owner** restores access from a trusted device after verifying recovery methods and policy. Record who authorized reinstatement. Use Q10 and resource logs to test for recurrence.


```mermaid
flowchart TD
    node_preserve["Preserve case evidence"]
    node_revoke["Block user and revoke sessions"]
    node_disable["Disable unauthorized device"]
    node_rotate["Rotate exposed downstream secrets"]
    node_test["Validate old access and replacements"]
    node_restore["Restore approved access"]
    node_preserve --> node_revoke
    node_revoke --> node_disable
    node_revoke --> node_rotate
    node_disable --> node_test
    node_rotate --> node_test
    node_test --> node_restore
```

*Figure 5. Containment and recovery of independent credential dependencies.*


<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

| Source | Minimum evidence | If unavailable |
|---|---|---|
| Entra interactive and non-interactive sign-ins → Sentinel | User and session IDs, protocol, original transfer method, IP, resource, result | Export retained Entra records. Document the first covered timestamp and missing account types. [S10](#s10) [S11](#s11) |
| Entra directory audit → Sentinel | Actor, service, device targets, result, correlation ID | Compare device inventory and change tickets. Record uncertainty about creation time and operator. [S12](#s12) [S13](#s13) |
| Microsoft Graph activity → Log Analytics | Delegated user, app, session when populated, URI, response size and status | Enable diagnostic export for future events. Check Exchange and file-service audits for the historical interval. Confirm licensing and destination. [S07](#s07) [S14](#s14) |
| Defender for Office 365 → Defender XDR | Email delivery or Safe Links click with message ID | Preserve mailbox copy, headers and message trace. A manually entered URL or third-party chat can be invisible here. [S15](#s15) [S16](#s16) |
| Azure subscription Activity Log → Sentinel | Caller, operation, status, subscription and scope | Obtain subscription-native Activity Log and role-assignment history. This is control-plane telemetry. [S17](#s17) [S18](#s18) |

> [!WARNING]
> Turning on Graph activity logging during response leaves the earlier interval uncovered by that export. Record its start time before drawing conclusions about mailbox access.

Before interpreting an empty result, check each source's earliest and latest available event, retention, export filters and ingestion delay. Compare a known benign event to its native service log. Record gaps by tenant, subscription or workload, including the exact missing UTC interval.


```mermaid
flowchart TD
    node_delivery["Mail delivery"]
    node_click["Safe Links click"]
    node_signin["Entra sign-in"]
    node_audit["Directory audit"]
    node_graph["Graph request"]
    node_case["Case evidence"]
    node_delivery -->|Message ID| node_click
    node_click -->|User and time| node_signin
    node_signin -->|Actor and time| node_audit
    node_signin -->|Session if present| node_graph
    node_audit --> node_case
    node_graph --> node_case
```

*Figure 6. Correlation across identity and resource logs. Mail delivery and clicks can share a message identifier.*


<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Execution scope.** Run each Sentinel query in a workspace scoped to one Entra tenant. Run Defender XDR queries in Advanced Hunting. Times are UTC. Replace example identity values with case pivots. Use a fixed investigation interval for historical cases. Thresholds below are starting points for a local pilot. The rolling hunts assume continuous ingestion throughout their baseline.
### Q01 · Inventory direct device-code usage

Identify active user–client–resource combinations and assign exception owners.

**Data** · Sentinel · Entra interactive sign-ins · `SigninLogs` [S10](#s10)

<details>
<summary>Show KQL</summary>

```kusto
SigninLogs
| where TimeGenerated >= ago(30d) and AuthenticationProtocol =~ "deviceCode"
| summarize Attempts=count(), Successes=countif(ResultType == "0"),
    Users=dcount(UserId), FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated)
    by AppId, AppDisplayName, ResourceDisplayName
| order by Successes desc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Any attempt establishes observed use. Success demonstrates that the flow worked for at least one sign-in in that group. |
| Triage | Drill into successful rows for user IDs. Reconcile with device assets, support tickets, policy scope and owners. |
| Expected activity and starting threshold | Retain groups with one or more attempts. Reconcile shared-room devices and approved CLI use over at least one provisioning cycle. |
| Blind spots | Silent assets, short retention, non-interactive refreshes and untested policy exclusions are outside this inventory. |
| ATT&CK | T1528 exposure context only. |


<a name="sec-09"></a>

## 9. Detection Engineering

> [!TIP]
> Keep the network message ID from the original email. It lets the messaging analyst identify which recipients clicked even when subjects are reused.

**Rule design.** Use Q02 and Q03 as leads. Raise severity when the same user has an unexplained registration or successful resource access. Prefer an exact session identifier when both sources supply it. Group repeated alerts by tenant, user and session. During a pilot, compare sampled results with independently verified legitimate enrollments. Record true positives, false positives, source latency and uncovered cases before choosing a production threshold.
### Q02 · Find clicks to device sign-in pages

Recover potential lure messages and interview the people who opened them.

**Data** · Defender XDR · Defender for Office 365 Safe Links · `UrlClickEvents` [S16](#s16)

<details>
<summary>Show KQL</summary>

```kusto
UrlClickEvents
| where Timestamp >= ago(7d)
| extend Parts=parse_url(Url)
| extend Host=tolower(tostring(Parts.Host)), Path=tolower(tostring(Parts.Path))
| where (Host in ("microsoft.com", "www.microsoft.com") and Path in ("/devicelogin", "/devicelogin/"))
    or (Host == "login.microsoftonline.com" and Path in ("/common/oauth2/deviceauth", "/common/oauth2/deviceauth/"))
| project Timestamp, AccountUpn, NetworkMessageId, Url, ActionType, IsClickedThrough, Workload
| order by Timestamp desc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | An exact destination and path match is a navigation lead. Inspect action and click-through status for blocks. |
| Triage | Retrieve mail by network message ID if present. Ask what the user believed they were authorizing. Check sign-ins around the click, initially ±15 minutes. |
| Expected activity and starting threshold | Review one unexplained click. Help-desk instructions and legitimate provisioning commonly link to Microsoft. |
| Blind spots | Matches direct URLs only. Redirect chains, manual entry and uncaptured clients can be missed. A click does not establish authorization. |
| ATT&CK | T1566.002, candidate lure. |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

### Q03 · Find first-seen users and source IPs

Prioritize successful device-code use by identities or address pairs absent from their recent history.

**Data** · Sentinel · interactive sign-ins · `SigninLogs` [S10](#s10)

<details>
<summary>Show KQL</summary>

```kusto
let direct = SigninLogs
    | where TimeGenerated >= ago(30d) and AuthenticationProtocol =~ "deviceCode"
    | where ResultType == "0" and isnotempty(UserId) and isnotempty(IPAddress)
    | project TimeGenerated, UserId, UserPrincipalName, IPAddress, AppId, SessionId;
let baseline = direct | where TimeGenerated < ago(1d);
let knownUsers = baseline | distinct UserId | extend KnownUser=1;
direct
| where TimeGenerated >= ago(1d)
| join kind=leftanti (baseline | distinct UserId, IPAddress) on UserId, IPAddress
| join kind=leftouter knownUsers on UserId
| extend Novelty=iff(isnull(KnownUser), "First observed user for this flow", "New IP for known user")
| project TimeGenerated, UserPrincipalName, UserId, IPAddress, AppId, SessionId, Novelty
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Separates a new user for this flow from a known user at a previously unseen IP. Prior days and current day are disjoint. |
| Triage | Check ASN, proxy ownership, risk signals and independently recorded device setup. Pivot on SessionId before widening to IP. |
| Expected activity and starting threshold | Start at one occurrence against 29 previous days. Expect home networks, privacy services and new hires. Account for short retention. |
| Blind spots | Familiar proxies evade novelty-based detection. Dynamic IPs inflate results. First seen means first in retained history. |
| ATT&CK | T1528, behavioral lead only. |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

### Q04 · Trace device-code-derived non-interactive access

Determine which resources a suspect user continued to authenticate to after device-code use.

**Data** · Sentinel · Entra non-interactive sign-ins · `AADNonInteractiveUserSignInLogs` [S03](#s03) [S11](#s11) [S19](#s19)

<details>
<summary>Show KQL</summary>

```kusto
let caseUser = "REPLACE_WITH_ENTRA_USER_OBJECT_ID";
AADNonInteractiveUserSignInLogs
| where TimeGenerated >= ago(7d) and UserId =~ caseUser
| where OriginalTransferMethod =~ "deviceCodeFlow" or AuthenticationProtocol =~ "deviceCode"
| project TimeGenerated, UserId, SessionId, AppId, ResourceDisplayName, IPAddress,
    OriginalTransferMethod, AuthenticationProtocol, IncomingTokenType, ResultType
| order by TimeGenerated asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Protocol tracking can connect later authentication with its originating flow. Inspect result codes to separate attempted and successful access. |
| Triage | Compare session, app, device evidence and initial authorization time. Check Graph or workload logs for resource actions. |
| Expected activity and starting threshold | Review any success outside the known setup interval. Background refresh from an approved client is expected. |
| Blind spots | Missing transfer method or session ID weakens linkage. A successful refresh alone cannot identify the token holder or prove a mailbox read. |
| ATT&CK | T1550.001, conditional on unauthorized token use. |

### Q05 · Correlate a direct sign-in with a directory device change

Find users who registered or added a device within two hours after device-code sign-in.

**Data** · Sentinel · Entra sign-ins and directory audit · `SigninLogs`, `AuditLogs` [S10](#s10) [S12](#s12) [S13](#s13)

<details>
<summary>Show KQL</summary>

```kusto
let direct = SigninLogs
    | where TimeGenerated >= ago(7d) and AuthenticationProtocol =~ "deviceCode" and ResultType == "0"
    | where isnotempty(UserId)
    | project SignTime=TimeGenerated, UserId=tolower(UserId), SessionId, SignIP=IPAddress;
AuditLogs
| where TimeGenerated >= ago(7d) and ActivityDisplayName in~ ("Register device", "Add device")
| where Result =~ "success"
| extend UserId=tolower(tostring(InitiatedBy.user.id))
| where isnotempty(UserId)
| project DeviceTime=ActivityDateTime, UserId, ActivityDisplayName, TargetResources, CorrelationId
| join kind=inner direct on UserId
| where DeviceTime between (SignTime .. (SignTime + 2h))
| project SignTime, DeviceTime, UserId, SessionId, SignIP, ActivityDisplayName, TargetResources, CorrelationId
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | A time-ordered actor match identifies a device to verify. These two events can have independent legitimate causes. |
| Triage | Resolve the device target and registered owner. Compare serial/asset record and actual join or management status with inventory and the employee. |
| Expected activity and starting threshold | Review one correlation. Start with two hours, then compare timing with an approved enrollment cohort. |
| Blind spots | Service-initiated events without a user actor are excluded. Review unmatched registration events by owner and target during the case interval. |
| ATT&CK | T1098.005. |

### Q06 · Check privileged Azure role-assignment changes

Scope administrative impact when the affected user can manage access to an Azure subscription.

**Data** · Sentinel · Azure subscription Activity Log · `AzureActivity` [S17](#s17) [S18](#s18)

<details>
<summary>Show KQL</summary>

```kusto
let caseUpn = "replace@example.invalid";
let caseObjectId = "REPLACE_WITH_ENTRA_USER_OBJECT_ID";
AzureActivity
| where TimeGenerated >= ago(7d)
| where OperationNameValue =~ "Microsoft.Authorization/roleAssignments/write"
| where Caller =~ caseUpn or Caller =~ caseObjectId
| project TimeGenerated, Caller, CallerIpAddress, SubscriptionId, ResourceId,
    ActivityStatusValue, CorrelationId, Properties_d
| order by TimeGenerated asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Returns lifecycle records for a role-assignment write by the named caller. A start or failure does not establish a grant. |
| Triage | Group by correlation ID. Inspect final status, effective assignment, grantee, role, scope and approval. Check related changes at parent scopes. |
| Expected activity and starting threshold | Review one unapproved successful change. PIM processes and infrastructure deployments can be legitimate. |
| Blind spots | Caller can be a service identity. This filter misses indirect automation, directory roles and subscriptions lacking export. Check Entra role audit separately. |
| ATT&CK | T1098.003, hypothetical follow-on. |



<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

### Q07 · Measure delegated Graph mailbox reads

Identify successful message requests by the case identity and estimate the size of API responses during collection.

**Data** · Sentinel · Graph diagnostic export · `MicrosoftGraphActivityLogs` [S07](#s07) [S08](#s08) [S14](#s14)

<details>
<summary>Show KQL</summary>

```kusto
let caseUser = "REPLACE_WITH_ENTRA_USER_OBJECT_ID";
MicrosoftGraphActivityLogs
| where TimeGenerated >= ago(7d) and UserId =~ caseUser
| where RequestMethod =~ "GET" and ResponseStatusCode between (200 .. 299)
| extend Path=tolower(tostring(parse_url(RequestUri).Path))
| where Path matches regex @"/messages(/|$)"
| summarize Requests=count(), ApiResponseBytes=sum(ResponseSizeBytes),
    SampleRequests=make_set(RequestId, 10), FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated)
    by bin(TimeGenerated, 30m), AppId, IPAddress, SessionId
| order by ApiResponseBytes desc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Counts successful message-family requests, including listings and subresources. API bytes are a response-volume measure. |
| Triage | Use sample request IDs to inspect URI, selected fields, folder and delegated mailbox. Cross-check Exchange audit and content classification. Record what the evidence supports about disclosure. |
| Expected activity and starting threshold | Review all reads during a confirmed suspect session. For volume alerting, pilot above the user/app 95th percentile by half-hour over comparable weeks. Normal sync can dominate. |
| Blind spots | Counts and bytes cannot establish unique messages, actual message-body contents or a final external destination. Batches, other APIs and absent logs can undercount. |
| ATT&CK | T1114.002; do not infer an exfiltration technique from response size. |

### Q08 · Identify recipients of possible internal follow-on lures

Build the recipient list for internal messages from a suspected compromised mailbox.

**Data** · Defender XDR · Defender for Office 365 · `EmailEvents` [S15](#s15)

<details>
<summary>Show KQL</summary>

```kusto
let caseSender = "replace@example.invalid";
EmailEvents
| where Timestamp >= ago(7d) and EmailDirection =~ "Intra-org"
| where SenderFromAddress =~ caseSender
| project Timestamp, NetworkMessageId, InternetMessageId, SenderObjectId,
    SenderFromAddress, RecipientEmailAddress, Subject, DeliveryAction, DeliveryLocation, UrlCount
| order by Timestamp asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | One row links a message to a recipient and delivery outcome. Confirm the content of a sample before grouping recipients into a campaign. |
| Triage | Compare original headers, sender identity, thread and body with user testimony. Pivot from message ID to click events and recipient sign-ins. |
| Expected activity and starting threshold | One confirmed lure merits tracing every recipient. Expected meeting invitations and delegation generate similar rows. Scope to the known suspect period. |
| Blind spots | A From address can be spoofed. Sender access must be verified separately. Personal chats and external recipients fall outside this hunt. |
| ATT&CK | T1534. |

### Q09 · Scope potential file-content access

Check whether the same identity requested files from Graph-accessible drives, including SharePoint-backed libraries.

**Data** · Sentinel · Graph diagnostic export · `MicrosoftGraphActivityLogs` [S07](#s07) [S20](#s20)

<details>
<summary>Show KQL</summary>

```kusto
let caseUser = "REPLACE_WITH_ENTRA_USER_OBJECT_ID";
MicrosoftGraphActivityLogs
| where TimeGenerated >= ago(7d) and UserId =~ caseUser and RequestMethod =~ "GET"
| extend Path=tolower(tostring(parse_url(RequestUri).Path))
| where Path matches regex @"/(drive|drives)/" and Path matches regex @"/content/?$"
| where ResponseStatusCode between (200 .. 299) or ResponseStatusCode == 302
| project TimeGenerated, RequestId, SessionId, AppId, IPAddress, RequestUri, ResponseStatusCode, ResponseSizeBytes
| order by TimeGenerated asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Separates successful API calls and download redirects from denied requests. A 302 points to a possible transfer requiring workload corroboration. |
| Triage | Resolve drive and item ownership, entitlement and sensitivity. Check file-service audit for completed access and compare with the suspect session. Restrict access to recorded URIs. |
| Expected activity and starting threshold | Review one sensitive-file request from a suspect session. File preview, sync and routine collaboration can trigger the same route. |
| Blind spots | Direct download URLs, alternate addressing, batches and non-Graph clients can escape this filter. A redirect response size is not the file size. |
| ATT&CK | T1213.002 only when the item resolves to a SharePoint repository; conditional impact. |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Evidence and hunt |
|---|---|---|
| Initial Access | [T1566.002 · Spearphishing Link](#s21) | Campaign meeting lure. Q02 establishes a possible click. |
| Credential Access | [T1528 · Steal Application Access Token](#s22) | Campaign token acquisition. Q01 and Q03 identify flow use and novelty as indirect leads. |
| Lateral Movement | [T1550.001 · Application Access Token](#s23) | Delegated token use. Q04 and Q10 supply authentication context. |
| Persistence, Privilege Escalation | [T1098.005 · Device Registration](#s24) | Registration variant. Q05 offers a device to verify. Local privilege elevation requires its own evidence. |
| Collection | [T1114.002 · Remote Email Collection](#s25) | Microsoft reported mail collection. Q07 investigates resource access. |
| Lateral Movement | [T1534 · Internal Spearphishing](#s26) | Observed onward phishing. Q08 scopes possible recipients. |
| Persistence, Privilege Escalation | [T1098.003 · Additional Cloud Roles](#s27) | Q06 tests a local hypothesis. No campaign-specific role grant is asserted. |
| Collection | [T1213.002 · Sharepoint](#s28) | Q09 applies only with SharePoint item attribution. No campaign-specific file collection is asserted. |

Microsoft reported email exfiltration, but tenant-side API volume alone cannot establish a destination, transfer channel, or the contents transferred. Leave the exfiltration subtechnique unresolved unless evidence identifies the mechanism. [S01](#s01)

<a name="sec-14"></a>

## 14. SOC Investigation and Response

**First handoff.** The SOC analyst gives the identity responder a tenant and user object ID, a UTC interval, original lure evidence, and the sign-in record. The identity responder returns the revocation timestamp, device disposition, and remaining application-session risks. The workload owner accounts for mailbox and file access in that interval.

| Decision point | Evidence standard | Response |
|---|---|---|
| Reported lure only | Original message or click; authorization unknown | Preserve and scope delivery. Interview the recipient and check Q01–Q03 before declaring compromise. |
| Suspected unauthorized session | Unexplained authorization plus a temporal or identity-linked anomaly | Escalate to identity on-call. Apply proportionate temporary restrictions while verifying user intent. |
| Confirmed account compromise | Corroborated unauthorized session or resource action tied to the identity | Contain, investigate recipients and devices, and initiate a data-impact review with workload owners. |
| Access after containment | Successful event after the recorded control time | Verify event time vs ingestion time and authorized recovery. Reopen if the access remains unexplained. |


```mermaid
flowchart TD
    node_lure["Preserve lure and sign-in evidence"]
    node_intent["Verify user intent and session"]
    node_scope["Scope recipients and monitor"]
    node_contain["Contain suspicious identity"]
    node_review["Review device and resource evidence"]
    node_reopen["Reopen investigation"]
    node_close["Record scope and closure evidence"]
    node_lure --> node_intent
    node_intent -->|Authorized or no sign-in| node_scope
    node_intent -->|Unauthorized or high risk| node_contain
    node_contain --> node_review
    node_review -->|Unexplained access persists| node_reopen
    node_review -->|Controls verified| node_close
```

*Figure 7. SOC decision tree from a reported lure to verified recovery.*

### Q10 · Monitor sign-ins after revocation and recovery

Detect recurrence across interactive and non-interactive sign-ins after an explicit case control time.

**Data** · Sentinel · Entra interactive and non-interactive sign-ins · `SigninLogs`, `AADNonInteractiveUserSignInLogs` [S10](#s10) [S11](#s11)

<details>
<summary>Show KQL</summary>

```kusto
let caseUser = "REPLACE_WITH_ENTRA_USER_OBJECT_ID";
let controlTime = datetime(null); // Replace null with the actual UTC revocation timestamp.
union (SigninLogs | extend SignInStream="Interactive log"),
      (AADNonInteractiveUserSignInLogs | extend SignInStream="Non-interactive log")
| where UserId =~ caseUser and isnotnull(controlTime)
| where CreatedDateTime between (controlTime .. (controlTime + 72h))
| project EventTime=CreatedDateTime, TimeGenerated, SignInStream, ResultType, AppId,
    ResourceDisplayName, IPAddress, SessionId, AuthenticationProtocol, OriginalTransferMethod
| order by EventTime asc
```

</details>

| Analyst decision | Guidance |
|---|---|
| What a result means | Shows every recorded attempt in the first 72 hours after the chosen control. The unconfigured query deliberately returns no rows. |
| Triage | Compare every success with user reinstatement time, approved device and expected app. For failures, check policy outcomes. Re-run Q07 and Q09 for resource access with already-issued credentials. |
| Expected activity and starting threshold | Review one unexplained success immediately. Failed background retries and approved recovery sign-ins are common. Choose a longer window for delayed ingestion or exceptional token/session lifetimes. |
| Blind spots | A sign-in-only query misses access using an existing application session. Exact control time, user ID, UTC time picker and both exports are required. |
| ATT&CK | T1550.001, conditional recurrence. |


<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] **Identity owner** records the effective block/revocation times, trusted recovery, unauthorized device disposition, and tested policy behavior for exception and non-exception users.
- [ ] **Messaging owner** accounts for each confirmed lure recipient and records mailbox audit results, message exposure and any remaining retention gaps.
- [ ] **Cloud or data owner** reconciles unexpected roles, shared mailbox permissions, files and credential dependencies. Classify the data impact as confirmed, potential, or indeterminate with a reason.
- [ ] **SOC** reviews at least the first 72 hours after containment as a starting window, extends it for ingestion gaps or application session lifetimes, and checks both identity and resource activity. Record successful recovery separately from unexplained reuse.
- [ ] **Incident lead** records evidence locations, residual risk owner, reporting decisions and reopen conditions. Unexplained successful reuse, a newly identified recipient, or late evidence of resource collection reopens the case.

**Outstanding intelligence.** Actor identity in any customer case, current campaign activity, affected tenant count, and item-level losses are unknown here. The campaign attribution update does not supply that evidence. Missing Graph export, externally hosted messaging, and ambiguous device actors can leave parts of a real investigation indeterminate.

**Validation record.** Source URLs and the documented fields, activity names and protocol values used in these hunts were checked. The queries received static review only. No live Sentinel workspace or Defender XDR tenant was queried, and the thresholds have not been tuned against production data. All seven Mermaid blocks passed the flowchart grammar parser and node-reference checks. Visual rendering in GitHub light and dark modes was not verified. Section links, source anchors, code fences and collapsible blocks were checked before publication.

### References

<a name="s01"></a>

**S01** · [Storm-2372 conducts device code phishing campaign](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign/)

<a name="s02"></a>

**S02** · [CERT-EU - Cyber Brief 25-03 - February 2025](https://cert.europa.eu/publications/threat-intelligence/cb25-03)

<a name="s03"></a>

**S03** · [Authentication flows as a condition in Conditional Access policy - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)

<a name="s04"></a>

**S04** · [Revoke user access in an emergency in Microsoft Entra ID - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access)

<a name="s05"></a>

**S05** · [Manage devices in Microsoft Entra ID using the Microsoft Entra admin center - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/devices/manage-device-identities)

<a name="s06"></a>

**S06** · [OAuth 2.0 device authorization grant - Microsoft identity platform](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code)

<a name="s07"></a>

**S07** · [Azure Monitor table · MicrosoftGraphActivityLogs - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/microsoftgraphactivitylogs)

<a name="s08"></a>

**S08** · [List messages - Microsoft Graph v1.0](https://learn.microsoft.com/en-us/graph/api/user-list-messages?view=graph-rest-1.0)

<a name="s09"></a>

**S09** · [Restrict device code flow for Microsoft Teams devices with Conditional Access - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-teams-devices-device-code-flow)

<a name="s10"></a>

**S10** · [Azure Monitor table · SigninLogs - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s11"></a>

**S11** · [Azure Monitor table · AADNonInteractiveUserSignInLogs - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadnoninteractiveusersigninlogs)

<a name="s12"></a>

**S12** · [Azure Monitor table · AuditLogs - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/auditlogs)

<a name="s13"></a>

**S13** · [Microsoft Entra audit log activity reference - Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-audit-activities)

<a name="s14"></a>

**S14** · [Access Microsoft Graph activity logs for tenant monitoring - Microsoft Graph](https://learn.microsoft.com/en-us/graph/microsoft-graph-activity-logs-overview)

<a name="s15"></a>

**S15** · [EmailEvents table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailevents-table)

<a name="s16"></a>

**S16** · [UrlClickEvents table in the advanced hunting schema - Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-urlclickevents-table)

<a name="s17"></a>

**S17** · [Azure Monitor table · AzureActivity - Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/azureactivity)

<a name="s18"></a>

**S18** · [View activity logs for Azure RBAC changes](https://learn.microsoft.com/en-us/azure/role-based-access-control/change-history-report)

<a name="s19"></a>

**S19** · [signIn resource type - Microsoft Graph beta](https://learn.microsoft.com/en-us/graph/api/resources/signin?view=graph-rest-beta)

<a name="s20"></a>

**S20** · [Download driveItem content - Microsoft Graph v1.0](https://learn.microsoft.com/en-us/graph/api/driveitem-get-content?view=graph-rest-1.0)

<a name="s21"></a>

**S21** · [Phishing: Spearphishing Link, Sub-technique T1566.002](https://attack.mitre.org/techniques/T1566/002/)

<a name="s22"></a>

**S22** · [Steal Application Access Token, Technique T1528](https://attack.mitre.org/techniques/T1528/)

<a name="s23"></a>

**S23** · [Use Alternate Authentication Material: Application Access Token, Sub-technique T1550.001](https://attack.mitre.org/techniques/T1550/001/)

<a name="s24"></a>

**S24** · [Account Manipulation: Device Registration, Sub-technique T1098.005](https://attack.mitre.org/techniques/T1098/005/)

<a name="s25"></a>

**S25** · [Email Collection: Remote Email Collection, Sub-technique T1114.002](https://attack.mitre.org/techniques/T1114/002/)

<a name="s26"></a>

**S26** · [Internal Spearphishing, Technique T1534](https://attack.mitre.org/techniques/T1534/)

<a name="s27"></a>

**S27** · [Account Manipulation: Additional Cloud Roles, Sub-technique T1098.003](https://attack.mitre.org/techniques/T1098/003/)

<a name="s28"></a>

**S28** · [Data from Information Repositories: Sharepoint, Sub-technique T1213.002](https://attack.mitre.org/techniques/T1213/002/)
