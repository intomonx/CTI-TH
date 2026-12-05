# Storm-0558 · Exchange Online signing-key incident

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**SOC decision.** Review mailbox access independently of identity-provider sign-ins. In this incident a provider signing key and token-validation failure allowed unauthorized access to hosted email. The CSRB documented 22 affected organizations and more than 500 individuals. [S01](#s01)

**Priority.** Escalate an unexplained mailbox read on a sensitive account when resource audit, a vendor notification, or independent evidence supports unauthorized access.


> [!IMPORTANT]
> Preserve Exchange resource audit even when the identity timeline looks normal. Tenant logs alone generally cannot prove token forgery.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date or interval | What the evidence establishes |
|---|---|
| May 2023 | The CSRB places the intrusion in May. Limited historical retention constrained the earliest bound. [S01](#s01) |
| 15–16 June 2023 | The US State Department detected anomalous activity and notified Microsoft. [S01](#s01) |
| 27 June–3 July 2023 | Microsoft describes blocking affected enterprise and then consumer token use. [S02](#s02) |
| April 2024 | The review board reported that acquisition of the key remained unresolved. [S01](#s01) |

**Attribution.** Microsoft tracked Storm-0558; the CSRB assessed PRC affiliation and an espionage objective. Technical findings in another tenant require corroboration. [S01](#s01) [S03](#s03)

**Evidence boundaries.** *Observed* refers to the source investigation. *Suspected* describes a local lead. *Assessment* marks an inference. *Unknown* identifies evidence still needed. A publication date dates the disclosure; it does not date a local incident.

```mermaid
flowchart TD
    node_1["May 2023 · Mailbox access"]
    node_2["15–16 June 2023 · Discovery"]
    node_3["27 June–3 July 2023 · Provider controls"]
    node_4["April 2024 · Independent review"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
```

*Figure 1. Observed milestones and subsequent disclosure.*

<a name="sec-03"></a>

## 3. Technical Architecture

An old consumer-account signing key crossed a consumer-to-enterprise validation boundary. Exchange accepted unauthorized credentials for enterprise identities. Key custody and service-side validation belonged to the provider; mailbox evidence and customer response belonged to the tenant. [S01](#s01) [S02](#s02)

| Component or authority | Trust decision and evidence |
|---|---|
| Exchange Online mailbox | Inventory targeted principals, shared mailboxes and delegates. |
| Outlook.com account | Consumer records and support channels differ from tenant Purview audit. |
| Provider signing authority | Record provider notification and mitigation dates; customers cannot rotate the provider key. |

```mermaid
flowchart TD
    node_1["Provider signing authority"]
    node_2["Token validation boundary"]
    node_3["Hosted mail service"]
    node_4["Enterprise mailboxes"]
    node_5["Consumer mailboxes"]
    node_1 --> node_2
    node_2 --> node_3
    node_3 --> node_4
    node_3 --> node_5
```

*Figure 2. Trust boundaries and the points where a responder can observe impact.*

<a name="sec-04"></a>

## 4. Exposure Assessment

**Affected scope and versions.** Hosted Exchange Online and Outlook.com were affected. The response was provider-side. The cited sources do not define an on-premises Exchange build or customer patch for this incident. [S02](#s02) [S03](#s03)

**Exposure decision.** First separate a notified tenant or mailbox from a merely eligible hosted account. Compare audit retention at the event date with the earliest reliable resource-level records.

```mermaid
flowchart TD
    node_1["Exchange Online mailbox"]
    node_2["Is the prerequisite present?"]
    node_3["Record exclusion and date"]
    node_4["Check observed evidence"]
    node_5["Unexplained mailbox read"]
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
| Provider key → accepted identity | Observed | Customers need provider evidence to establish forgery. [S01](#s01) |
| Accepted identity → email collection | Observed | Distinguish mailbox, folder sync and item bind. [S02](#s02) [S04](#s04) |
| Mail content → additional systems | Hypothesis | Investigate only when correspondence or credentials create a specific dependency. |

**Indicators of compromise.** Microsoft lists the acquired key thumbprint `d4b4cccda9228624656bff33d8110955779632aa`. A dated proxy example is `51.89.156[.]153` (9 March–10 July 2023). These are historical pivots; endpoint file hashes and tenant app certificate IDs are different artifacts. [S02](#s02)

**Indicators of attack.** An unusual mail client, an unfamiliar mailbox/IP pair and cross-mailbox reads warrant review. A missing matching Entra record is a logging question until independently corroborated.

**Credential dependency.** Provider signing keys, user credentials, application sessions and secrets in mail have different owners. Revoke local access or rotate downstream secrets only where relevant; obtain provider validation for the signing-key issue.

```mermaid
flowchart TD
    node_1["Unexplained mailbox read"]
    node_2["Enterprise mailboxes"]
    node_3["Consumer mailboxes"]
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

- [ ] Preserve raw mailbox audit, mailbox list and the vendor notification, including the earliest covered UTC time.
- [ ] Escalate suspected token acceptance to the provider with exact times, client identifiers and audit record IDs.
- [ ] Triage accessed correspondence with mailbox owners and rotate exposed downstream credentials.
- [ ] Check for subsequent mailbox changes and new access attempts; document provider-side versus tenant-side recovery.

> [!CAUTION]
> A tenant-wide password reset cannot invalidate a provider signing key. Preserve scarce resource evidence while assigning the correct remediation owner.

```mermaid
flowchart TD
    node_1["Escalate token evidence"]
    node_2["Rotate mail-exposed secrets"]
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
| Who accessed the mailbox? | Exchange audit, client/IP and mailbox owner | Mailbox owner can differ from authenticated actor. |
| Was there an interactive sign-in? | Entra and native service audit | A missing sign-in cannot prove a forged token. |
| Which records were disclosed? | Bind and sync metadata, notification scope | Sync and unavailable historical audit can prevent item enumeration. |

> [!WARNING]
> A rolling Microsoft 365 hunt cannot recover expired 2023 events. Use retained archives for the historical IP hunt.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

**Scope the denominator.** Compare retained audit by mailbox to the known mailbox directory and time of enablement. Keep shared mailboxes in scope. Record earliest and latest retained UTC events for each source and save the inventory snapshot with the case. Resolve aliases to immutable identifiers before correlating tenants or devices.


> [!NOTE]
> Queries use rolling windows for current hunting. For historical investigation, set each query and the portal time picker to the incident’s UTC interval. Replace case values before running scoped hunts. Sample thresholds require local calibration.

### H01 · Inventory mailbox audit coverage

Measure observed audit coverage by owner.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
OfficeActivity
| where TimeGenerated >= ago(7d) and OfficeWorkload =~ "Exchange"
| where Operation =~ "MailItemsAccessed"
| summarize First=min(TimeGenerated), Last=max(TimeGenerated), Records=count() by MailboxOwnerUPN
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Enumerates active owners with read telemetry. |
| Triage and pivots | Compare with admin directory and current audit settings. |
| False positives and baseline | Include a single record. Quiet or newly created mailboxes are common. |
| Limitations | Inventory excludes mailboxes without records. |
| ATT&CK | Coverage measurement; no technique inferred. |


<a name="sec-09"></a>

## 9. Detection Engineering

Start from resource records. Give a historical IOC hit additional weight only when the time, source role and mailbox behavior agree.

### H02 · Look back for a documented proxy

Search a retained 2023 audit archive for a source and its reported activity window.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
OfficeActivity
| where TimeGenerated between (datetime(2023-03-09) .. datetime(2023-07-11))
| where OfficeWorkload =~ "Exchange"
| where ClientIP == "51.89.156.153" or ClientIP startswith "51.89.156.153:"
| project TimeGenerated, MailboxOwnerUPN, UserId, ClientIP, ClientInfoString, Operation, OfficeId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Exact IP and port-prefixed forms are time bounded. |
| Triage and pivots | Check mailbox, client, operation and secondary identifiers. |
| False positives and baseline | One historic hit merits enrichment. Shared infrastructure prevents attribution by IP. |
| Limitations | Archive must be queryable in this table; proxy addresses age. |
| ATT&CK | T1114.002 · Remote Email Collection |

### H03 · Find mailbox rule or delegation changes

Investigate persistence hypotheses for a confirmed mailbox.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let box = "analyst-replace@example.invalid";
OfficeActivity
| where TimeGenerated >= ago(7d) and OfficeWorkload =~ "Exchange"
| where MailboxOwnerUPN =~ box
| where Operation in~ ("New-InboxRule", "Set-InboxRule", "Add-MailboxPermission")
| project TimeGenerated, MailboxOwnerUPN, UserId, ClientIP, ClientInfoString, Operation, OfficeId, Parameters
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns named Exchange operations for the mailbox owner when populated. |
| Triage and pivots | Check forwarding destinations, granted rights, and actual actor. |
| False positives and baseline | Review one unapproved change. Delegation and legitimate rules are common. |
| Limitations | Administrative audit may omit owner UPN; repeat by target object and parameters. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare against the same identity, asset class or approved client. Retain the previous baseline when provisioning or source coverage changes.

### H04 · Find new mailbox and IP pairs

Identify mail read sources absent from the preceding 29 days.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let r = OfficeActivity | where TimeGenerated >= ago(30d) and OfficeWorkload =~ "Exchange" and Operation =~ "MailItemsAccessed" | where isnotempty(ClientIP) and isnotempty(MailboxOwnerUPN);
r | where TimeGenerated >= ago(1d)
| join kind=leftanti (r | where TimeGenerated < ago(1d) | distinct MailboxOwnerUPN, ClientIP) on MailboxOwnerUPN, ClientIP
| project TimeGenerated, MailboxOwnerUPN, UserId, ClientIP, ClientInfoString, Operation, OfficeId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Selects new pairs from disjoint time windows. |
| Triage and pivots | Resolve proxy, client and user travel. |
| False positives and baseline | One new source on a sensitive mailbox; compare 29 days and normalize ports in production. |
| Limitations | NAT and changing ports increase noise. |
| ATT&CK | T1114.002 · Remote Email Collection |

### H05 · Scope multi-mailbox reads from one client

Find concentrated access across distinct mailbox owners.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
OfficeActivity
| where TimeGenerated >= ago(7d) and OfficeWorkload =~ "Exchange"
| where Operation =~ "MailItemsAccessed"
| where isnotempty(ClientIP) and isnotempty(MailboxOwnerUPN)
| summarize Owners=dcount(MailboxOwnerUPN), Boxes=make_set(MailboxOwnerUPN, 12) by ClientIP, ClientInfoString, bin(TimeGenerated, 1h)
| where Owners >= 3
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns hourly client/IP groups spanning at least three owners. |
| Triage and pivots | Check approved shared services and delegate relationships. |
| False positives and baseline | Three owners is a starting point. Compare against backup, e-discovery and executive support clients. |
| Limitations | Multiple proxies can mask a small target set. |
| ATT&CK | T1114.002 · Remote Email Collection |


<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Separate the impersonated mailbox, actual audit actor and provider signing authority. Tenants cannot infer the issuer key from an IP match.

### H06 · Compare interactive sign-in evidence

Build the provider-side comparison timeline for a suspect mailbox principal.

**Platform and sources** · Microsoft Sentinel · `SigninLogs` [S07](#s07)

<details>
<summary>Show hunting query</summary>

```kusto
let who = "analyst-replace@example.invalid";
SigninLogs | where TimeGenerated >= ago(7d) and UserPrincipalName =~ who
| project TimeGenerated, UserId, AppDisplayName, IPAddress, ResultType, SessionId, CorrelationId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Shows interactive tenant sign-ins available for reconciliation. |
| Triage and pivots | Match identities and times cautiously; retrieve noninteractive records and resource audit separately. |
| False positives and baseline | Review the entire suspect period. Background access may have no corresponding interactive event. |
| Limitations | Missing events do not diagnose forged credentials. |
| ATT&CK | T1606 · Forge Web Credentials |

### H07 · Inspect unusual cloud administration

Test the hypothesis that the impersonated identity also changed another connected cloud service.

**Platform and sources** · Microsoft Defender XDR · `CloudAppEvents` [S08](#s08)

<details>
<summary>Show hunting query</summary>

```kusto
let who = "REPLACE_WITH_USER_OBJECT_ID";
CloudAppEvents | where Timestamp >= ago(7d) and AccountObjectId =~ who and IsAdminOperation
| project Timestamp, Application, ActionType, IPAddress, ObjectName, ReportId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns admin-classified events for a verified user. |
| Triage and pivots | Confirm changes with service owner and approvals. |
| False positives and baseline | Review one unexplained change. Authorized administrators routinely appear. |
| Limitations | Connected apps only; this is an extension beyond documented mail theft. |
| ATT&CK | T1078.004 · Cloud Accounts |


<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Resolve delegated mailbox and sensitive correspondence access, then identify high-value secrets or privileged communications with their owners.

### H08 · Recover mailbox access detail

Determine if the audit record supports a bind or sync interpretation.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let box = "analyst-replace@example.invalid";
OfficeActivity
| where TimeGenerated >= ago(7d) and OfficeWorkload =~ "Exchange"
| where MailboxOwnerUPN =~ box
| where Operation =~ "MailItemsAccessed"
| project TimeGenerated, MailboxOwnerUPN, UserId, ClientIP, ClientInfoString, Operation, OfficeId, OperationProperties, Folders, AppAccessContext
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns native operation properties and folder metadata. |
| Triage and pivots | Inspect raw records, separate sync from bind, and preserve item identifiers where present. |
| False positives and baseline | Review every event in the suspect interval; ordinary sync dominates. |
| Limitations | A sync record may support folder-level exposure only. |
| ATT&CK | T1114.002 · Remote Email Collection |

### H09 · Trace other mailboxes for a verified actor

Check delegated and secondary mailbox access in the incident period.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let who = "analyst-replace@example.invalid";
OfficeActivity
| where TimeGenerated >= ago(7d) and OfficeWorkload =~ "Exchange"
| where Operation =~ "MailItemsAccessed"
| where UserId =~ who
| summarize Records=count(), First=min(TimeGenerated), Last=max(TimeGenerated) by MailboxOwnerUPN, ClientIP
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Scopes mailbox owners distinct from the initiating identity. |
| Triage and pivots | Validate delegation and independently confirm the session. |
| False positives and baseline | Review one unexpected owner. Assistants and shared mailboxes are expected. |
| Limitations | UserId may identify an application or vary across record types. |
| ATT&CK | T1114.002 · Remote Email Collection |

### H10 · Monitor after the control timestamp

Identify recurring mail activity from the investigated source after containment.

**Platform and sources** · Microsoft Sentinel · `OfficeActivity` [S06](#s06)

<details>
<summary>Show hunting query</summary>

```kusto
let t = datetime(null);
let box = "analyst-replace@example.invalid";
let source = "REPLACE_WITH_EXACT_CLIENTIP";
OfficeActivity | where isnotnull(t) and TimeGenerated between (t .. (t+72h))
| where MailboxOwnerUPN =~ box and ClientIP == source and Operation =~ "MailItemsAccessed"
| project TimeGenerated, MailboxOwnerUPN, UserId, ClientIP, ClientInfoString, Operation, OfficeId
```

</details>

| Interpretation | Analyst guidance |
|---|---|
| Detection logic | Returns post-control records for a verified owner/source pair. |
| Triage and pivots | Verify event time and expected client recovery; escalate corroborated unauthorized reads. |
| False positives and baseline | Any recurrence is reviewable; same-IP benign activity is possible. |
| Limitations | Source changes and late audit delivery require a broader mailbox review. |
| ATT&CK | T1114.002 · Remote Email Collection |


<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Tactic | Technique | Interpretation in this report |
|---|---|---|
| Collection | T1114.002 · Remote Email Collection [S09](#s09) | Look back for a documented proxy, Find new mailbox and IP pairs, Scope multi-mailbox reads from one client, Recover mailbox access detail, Trace other mailboxes for a verified actor, Monitor after the control timestamp |
| Initial Access / Persistence / Privilege Escalation | T1078.004 · Cloud Accounts [S10](#s10) | Find mailbox rule or delegation changes, Inspect unusual cloud administration |
| Credential Access | T1606 · Forge Web Credentials [S11](#s11) | Compare interactive sign-in evidence |

These mappings describe the behavior each hunt tests. Assign a technique to a local incident only after confirming the behavior in its source records.

<a name="sec-14"></a>

## 14. SOC Investigation and Response

| Disposition | Decision and handoff |
|---|---|
| Exposure only | Confirm hosted-mail scope and historical log availability. |
| Suspected compromise | Messaging and identity teams preserve mismatched client/session evidence and contact the provider. |
| Confirmed impact | Scope confirmed mail access, document affected owners, and assign follow-on credential review. |

```mermaid
flowchart TD
    node_1["Unexplained mailbox read"]
    node_2["Independent evidence?"]
    node_3["Resolve exposure or monitor"]
    node_4["Escalate token evidence"]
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
> Preserve both the unmodified ClientIP value and its normalized address; some records include a port.

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Record provider mitigation and case notification evidence.
- [ ] Reconcile mailbox owners, delegated access and implicated intervals.
- [ ] Assess downstream correspondence and rotate any usable secrets.
- [ ] Record data-loss uncertainty, archive coverage and recurrence monitoring owner.

**Outstanding intelligence and telemetry.** The CSRB could not establish how or when the signing key was acquired. A tenant-specific case needs provider confirmation and retained mail audit; missing historical data can prevent item-level conclusions.

**Validation.** Source URLs, documented table columns, hunt structure, cross-references, details blocks and fenced code were checked before publication. Each Mermaid block passed flowchart grammar and identifier checks. GitHub light and dark rendering was not visually tested. KQL received static review without a live tenant execution or production threshold calibration.

### References

<a name="s01"></a>

**S01** · [Cyber Safety Review Board · review of the summer 2023 intrusion](https://www.cisa.gov/sites/default/files/2024-04/CSRB_Review_of_the_Summer_2023_MEO_Intrusion_Final_508c.pdf#page=8)

<a name="s02"></a>

**S02** · [Microsoft · incident analysis, mitigation and historical IOCs](https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/)

<a name="s03"></a>

**S03** · [MSRC · incident notification and scope](https://www.microsoft.com/en-us/msrc/blog/2023/07/microsoft-mitigates-china-based-threat-actor-storm-0558-targeting-of-customer-email/)

<a name="s04"></a>

**S04** · [Microsoft Purview · MailItemsAccessed audit details](https://learn.microsoft.com/en-us/purview/audit-log-investigate-accounts)

<a name="s05"></a>

**S05** · [Microsoft Purview · audited workload activities](https://learn.microsoft.com/en-us/purview/audit-log-activities)

<a name="s06"></a>

**S06** · [Microsoft Learn · OfficeActivity](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/officeactivity)

<a name="s07"></a>

**S07** · [Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

<a name="s08"></a>

**S08** · [Microsoft Learn · CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table)

<a name="s09"></a>

**S09** · [MITRE ATT&CK · Remote Email Collection](https://attack.mitre.org/techniques/T1114/002/)

<a name="s10"></a>

**S10** · [MITRE ATT&CK · Cloud Accounts](https://attack.mitre.org/techniques/T1078/004/)

<a name="s11"></a>

**S11** · [MITRE ATT&CK · Forge Web Credentials](https://attack.mitre.org/techniques/T1606/)
