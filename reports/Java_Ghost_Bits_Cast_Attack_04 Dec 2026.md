# Ghost Bits in Java — Cast Attack

**Black Hat Asia 2026 · Technique assessment · 4 December 2026**

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

**Prioritize a route when untrusted input passes a security decision, a later conversion loses information, and the result controls a protected operation.** A Java service inventory gives the starting population. The decision turns on the code path that actually runs and the permissions of its destination.

Ghost Bits, presented as *Cast Attack* at Black Hat Asia 2026, describes representation changes that can invalidate an earlier security check. The research discusses access checks, file reads, mail handling and browser output. Imperva subsequently described changes to its WAFs. Neither source establishes a named intrusion in the reader’s environment. [1](#ref-1) [2](#ref-2) [3](#ref-3) [4](#ref-4)

> [!IMPORTANT]
> Start with identity recovery, administrative routes, file retrieval and mail composition. For each, identify who made the authorization decision, which value it covered and which operation the destination accepted.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Public milestone | What it establishes |
| --- | --- |
| 21 July 2025 | Eclipse published CVE-2025-7962 for a concrete mail-handling defect. The package and branch determine the correction. [6](#ref-6) [7](#ref-7) |
| 20 August 2025 | JetBrains published CVE-2025-57733 for TeamCity SMTP injection. Its fix register identifies build line 2025.07.1. [8](#ref-8) [9](#ref-9) |
| 21–24 April 2026 | Black Hat Asia ran in Singapore. The briefing abstract describes Ghost Bits and credits Xinyu Bai, Zhihui Chen and Zongzheng Zheng. This is the conference window. [1](#ref-1) [2](#ref-2) |
| 30 November 2026 | Imperva’s published guidance reported worldwide Cloud WAF normalization updates and an available patch for customer-operated WAF Gateway deployments. [4](#ref-4) [5](#ref-5) |

**Evidence assessment.** The language behavior, public research and vendor fixes are documented. The two mail CVEs are scoped examples with their own release histories. This report uses a descriptive identifier for the broader technique. The reviewed sources do not confirm a campaign, a first exploitation date, a victim set or an actor. The named presenters are researchers. An exposed local route, credential disclosure and downstream compromise each need local evidence.

<a name="sec-03"></a>

## 3. Technical Architecture

Java narrowing conversions can discard information when a value is represented in fewer bits. An application can therefore validate one representation and act on another. Ordinary charset encoding and a lossy primitive cast are distinct operations. Trace the component that performs each transformation and where the authorization decision occurs. [2](#ref-2) [3](#ref-3) [10](#ref-10)

```mermaid
flowchart TD
subgraph sg_edge["Ingress policy"]
node_received["Received request field"]
node_checked["Value approved by policy"]
end
subgraph sg_app["Application processing"]
node_converted["Value after conversion"]
node_action["Protected operation"]
end
node_audit["Destination audit"]
node_received --> node_checked
node_checked --> node_converted
node_converted --> node_action
node_action --> node_audit
node_checked -.-> node_audit
```

**Figure 1.** The application owner must establish what the protected operation consumed and which value the policy approved.

<a name="sec-04"></a>

## 4. Exposure Assessment

| Component or deployment | Evidence of applicability | Remediation evidence |
| --- | --- | --- |
| Custom Java service or bundled library | Owner confirms that externally influenced data can change meaning between validation and a sensitive use. A JDK version or a non-ASCII request alone is insufficient. | Correct the application or dependency, validate at the final trust boundary and verify the loaded artifact on every serving replica. [2](#ref-2) [3](#ref-3) [10](#ref-10) |
| Eclipse mail libraries · CVE-2025-7962 | Match the actual deployed artifact. GitHub lists `org.eclipse.angus:smtp` before 2.0.4, and `com.sun.mail:jakarta.mail` before 1.6.8 or from 2.0.0 to before 2.0.2. | Use the corresponding corrected or supported superseding version. Include shaded JARs, worker images and recovered snapshots. [6](#ref-6) [7](#ref-7) |
| TeamCity · CVE-2025-57733 | JetBrains reports modification of email content through SMTP injection in releases before 2025.07.1. Check the actual server build and use of affected mail functionality. | JetBrains lists 2025.07.1 as fixed. Verify the active build and a known-good notification through the real relay. [8](#ref-8) [9](#ref-9) |
| Imperva Cloud WAF | Identify the protected hostname, property, enforcement mode and alternate origin paths in the historical interval. | Imperva reports cloud-side deployment. Verify that the affected route actually traversed the enforced policy. [4](#ref-4) [5](#ref-5) |
| Imperva WAF Gateway | Establish installed release, patch status, cluster membership and active policy per gateway. | Obtain the matching patch from Imperva and record the installed build on each node. The public article supplies no universal fixed build. [4](#ref-4) [5](#ref-5) |

A product mentioned in conference research needs its own advisory or a verified application code path before it can be marked affected. There is no technique-wide CVSS score in the sources used here.

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

| Suspected path | Independent evidence needed | Scope if confirmed |
| --- | --- | --- |
| Access check and handler act on different targets | Successful handler audit, policy target, principal entitlement and a trusted request identifier | Actual objects or tenant actions reached under that identity |
| File-serving route returns a different resource | Resource ID or file audit, response disposition and caller | Specific data returned and recipient. File metadata alone cannot prove transfer. |
| Application-generated mail changes after submission | Approved notification record, relay envelope and delivered message or controlled digest | Actual mail contents or recipients, and any tokens or personal data in that message |
| Browser renders unexpected content | Preserved response, rendering context and corroborating client telemetry | Sessions or users demonstrably exposed to the affected output |

These are investigation hypotheses. A WAF event by itself cannot establish any of the four outcomes.

```mermaid
flowchart TD
node_request["Scoped application transaction"]
node_access["Authorization or file route"]
node_mail["Mail submission"]
node_data["Resource and transfer audit"]
node_delivery["Relay and delivery audit"]
node_scope["Recipient and effect established"]
node_request --> node_access
node_request --> node_mail
node_access --> node_data
node_mail --> node_delivery
node_delivery --> node_scope
node_data --> node_scope
```

**Figure 2.** Use an independent record at the affected destination to bound impact.

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] Preserve the active image digest, WAF enforcement configuration, deployment times and an independent destination log. Record clock offset and any emergency change.
- [ ] Restrict the implicated operation or route if ongoing unauthorized effects are credible. Keep a known-good service path available where feasible.
- [ ] Correct unsafe application handling. Prefer explicit, documented encoding, reject values outside the field contract before lossy conversion, and apply authorization to the resource used by the final handler. Test accepted international text as well as ordinary denied requests.
- [ ] Deploy applicable vendor fixes, restart affected workers and verify rollback images. Apply the Imperva Gateway patch where applicable and confirm protected traffic reaches the expected policy.
- [ ] For misdirected sensitive mail, preserve message IDs, contact the messaging and data owners, and invalidate affected recovery links. For confirmed unauthorized resource access, contain the implicated identity and identify the actual recipients.

> [!CAUTION]
> Keep raw identity-recovery links, credentials, message bodies and full request values out of routine hunt output. Use opaque incident identifiers, restricted evidence storage and an appropriate retention policy.

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

| Evidence source | Preserve | Blind spot |
| --- | --- | --- |
| Edge or WAF | UTC time, policy revision, enforcement result, property and trusted transaction ID | Different layers may normalize different fields. Edge acceptance alone says nothing about origin authorization. |
| Java application | Loaded artifact digest, route, authorization decision, opaque authorized target and actual resolved target | Standard access logs rarely store both targets. Tracing collected after the incident cannot reconstruct past decisions. |
| Destination service | Successful resource operation, principal, object owner and receiver-side correlation ID | Sampling, connection reuse and application retries can break one-to-one joins. |
| Mail relay and identity issuer | Envelope, delivery disposition, stable message ID, opaque token issuance/redemption references and revocation time | A sent-message copy does not establish what an external mailbox received or whether a token was used. |

**IOAs.** Prioritize a successful protected action where two comparable target IDs disagree, an unapproved relay recipient tied to a specific application notification, or use of an implicated account after a confirmed disclosure. **IOCs.** The primary sources reviewed supply no campaign-specific hash, address or domain suitable for a Ghost Bits blocklist.

> [!WARNING]
> Unicode is routine business data. A foreign-language name, an unusual character or an edge alert alone is a poor signal for this technique.

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

Give each route an owner, release digest, effective deployment window, edge policy, destination and retention interval. Track web workers and background mail workers separately. Reconcile the inventory with SBOMs, loaded artifacts and actual traffic. Mark standby or uninstrumented instances as unknown until their owners confirm disposition.

> [!TIP]
> Pick one ordinary transaction before hunting and verify how its identifier survives across the WAF, service and destination. Choose another from a different replica to catch uneven instrumentation.

### Q001 · Reconcile active Java service revisions with release inventory

**Microsoft Sentinel** · [AppRequests](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apprequests) · [Download KQL](../detections/Microsoft-Sentinel/java-ghost-bits-cast-attack/Q001.kql)

Populate the exact instrumented Java role names from the service catalog. Identify which releases served requests.

<details>
<summary>Show KQL</summary>

```kusto
let JavaRoles = dynamic([]);
AppRequests
| where TimeGenerated >= ago(14d) and AppRoleName in (JavaRoles)
| summarize FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated), Requests=sum(ItemCount)
    by AppRoleName, AppRoleInstance, AppVersion
| order by AppRoleName asc, LastSeen desc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Groups observed instances by the application-reported release. |
| Triage | Map each release to an immutable digest, runtime dependencies and the operations it serves. Resolve empty or reused version labels. |
| Threshold and false positives | Review every unmapped active revision. Blue/green deployments can legitimately overlap. |
| Visibility limits | AppVersion is application metadata. No traffic appears for uninstrumented services or idle background workers. |
| ATT&CK | Inventory only. |

<a name="sec-09"></a>

## 9. Detection Engineering

Q002 tests the central hypothesis. Configure the application-specific inputs from a documented audit schema and a known-good event. The query assumes one successful protected operation per audit record.

> [!NOTE]
> All queries received offline Kusto syntax and schema checks. No query was executed against a live tenant. Empty scope inputs must be populated. For retrospective cases set the query and portal time ranges to the same retained or restored interval.

### Q002 · Find successful operations where authorized and resolved target IDs differ

**Microsoft Sentinel** · [AppEvents](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/appevents) · [Download KQL](../detections/Microsoft-Sentinel/java-ghost-bits-cast-attack/Q002.kql)

Find target disagreements in a success-only application audit event. Enter the deployed event name and keys for two stable IDs in the same namespace.

<details>
<summary>Show KQL</summary>

```kusto
let Roles = dynamic([]);
let SuccessEvent = "";
let AuthorizedKey = "";
let ResolvedKey = "";
AppEvents
| where TimeGenerated >= ago(14d) and AppRoleName in (Roles)
| where isnotempty(SuccessEvent) and Name == SuccessEvent
| where isnotempty(AuthorizedKey) and isnotempty(ResolvedKey)
| extend Authorized=tostring(Properties[AuthorizedKey]), Resolved=tostring(Properties[ResolvedKey])
| where isnotempty(Authorized) and isnotempty(Resolved) and Authorized != Resolved
| project TimeGenerated, AppRoleName, AppRoleInstance, AppVersion, OperationId, Authorized, Resolved
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Compares the resource approved by policy with the resource actually used in the same completed operation. |
| Triage | Obtain a known-good sample for the same handler. Verify canonical identifiers, aliases, delegation and the destination audit before linking an event to Ghost Bits. |
| Threshold and false positives | Review one unexplained mismatch on a sensitive route. Expected parent/child delegation and identifier format changes can resemble a discrepancy. |
| Visibility limits | Requires pre-existing custom instrumentation. A mismatch is evidence of disagreement, with causation still to establish. Rows with missing target IDs are omitted. |
| ATT&CK | Conditional T1190 for confirmed exploitation of an exposed service. |

### Q003 · Correlate a lossy conversion with a successful protected operation

**Microsoft Sentinel** · [AppEvents](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/appevents) · [Download KQL](../detections/Microsoft-Sentinel/java-ghost-bits-cast-attack/Q003.kql)

Use this when the application emits a dedicated event for a verified lossy conversion and a distinct success-only event for the protected operation. Supply actual names and non-sensitive field labels from local instrumentation.

<details>
<summary>Show KQL</summary>

```kusto
let Roles = dynamic([]);
let LossAuditName = "";
let CompletedAuditName = "";
let FieldKey = "";
let ScopedFields = dynamic([]);
let Events = AppEvents
| where TimeGenerated >= ago(7d) and AppRoleName in (Roles) and isnotempty(OperationId)
| project TimeGenerated, AppRoleName, OperationId, Name, Properties;
let Loss = Events
| where isnotempty(LossAuditName) and Name == LossAuditName
| extend Field=tostring(Properties[FieldKey])
| where Field in (ScopedFields)
| summarize LossTime=min(TimeGenerated) by AppRoleName, OperationId, Field;
Events
| where isnotempty(CompletedAuditName) and Name == CompletedAuditName
| project AppRoleName, OperationId, CompletedTime=TimeGenerated
| join kind=inner Loss on AppRoleName, OperationId
| where CompletedTime between (LossTime .. (LossTime + 2m))
| project AppRoleName, OperationId, Field, LossTime, CompletedTime
| order by LossTime asc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Joins loss and completion events for the same trusted operation and role within two minutes. The query carries field labels only. |
| Triage | Validate that both events belong to the same request branch and compare the approved and effective resource IDs. Check successful writes or disclosures at the destination. |
| Threshold and false positives | Investigate one match on a field that must round-trip losslessly. Intentionally shortened display text or parallel work under a shared trace can otherwise create false positives. Tune the two-minute interval to measured request latency. |
| Visibility limits | No standard Java or Sentinel event provides this observation. Without pre-existing application instrumentation this retrospective hunt is unavailable. Independently establish whether a policy was bypassed. |
| ATT&CK | T1190 only if unauthorized exploitation of a public application is independently established. |

<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Compare results within the same role, release and business cycle. Legitimate alias resolution, delegated access, route rewrites and notifications to distribution lists need explicit treatment in the baseline.

### Q004 · Find newly observed callers of a sensitive application operation

**Microsoft Sentinel** · [AppRequests](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apprequests) · [Download KQL](../detections/Microsoft-Sentinel/java-ghost-bits-cast-attack/Q004.kql)

Enter the roles and names of protected routes implicated by code review or a discrepancy. Investigate newly observed application principals.

<details>
<summary>Show KQL</summary>

```kusto
let Roles = dynamic([]);
let SensitiveNames = dynamic([]);
let Calls = AppRequests
| where TimeGenerated >= ago(15d) and AppRoleName in (Roles) and Name in (SensitiveNames)
| where Success == true and isnotempty(UserAuthenticatedId)
| project TimeGenerated, AppRoleName, Name, UserAuthenticatedId, OperationId;
let Previously = Calls | where TimeGenerated < ago(1d)
| distinct AppRoleName, Name, UserAuthenticatedId;
Calls
| where TimeGenerated >= ago(1d)
| join kind=leftanti Previously on AppRoleName, Name, UserAuthenticatedId
| project TimeGenerated, AppRoleName, Name, UserAuthenticatedId, OperationId
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Compares one day of successful operations with the previous fourteen days per role, route and authenticated user. |
| Triage | Check roles, entitlement dates, actual object access and gateway correlation. Prioritize callers also linked to Q002. |
| Threshold and false positives | One new caller on a privileged route warrants review after checking baseline coverage. New employees, customers and delegated administrators are common legitimate cases. |
| Visibility limits | Anonymous requests and workloads lacking UserAuthenticatedId are excluded. A previously seen principal can still misuse the route. |
| ATT&CK | Behavioral lead only. |

<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

Prioritize identity investigation when a recovery message went to an unintended recipient or an unauthorized operation used a specific principal. Preserve issuance, redemption, session and revocation evidence separately. Where the sender is a workload identity, use its issuer and service audit. Interactive Entra sign-ins apply only to linked users.

### Q005 · Find unfamiliar successful sign-in sources for affected users

**Microsoft Sentinel** · [SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs) · [Download KQL](../detections/Microsoft-Sentinel/java-ghost-bits-cast-attack/Q005.kql)

Supply Entra user object IDs associated with a confirmed misdelivery or a disputed operation.

<details>
<summary>Show KQL</summary>

```kusto
let CaseUserIds = dynamic([]);
let SignIns = SigninLogs
| where TimeGenerated >= ago(15d) and ResultType == "0"
| where UserId in~ (CaseUserIds) and isnotempty(IPAddress)
| project TimeGenerated, UserId, IPAddress, AppDisplayName, CorrelationId;
let Prior = SignIns | where TimeGenerated < ago(1d) | distinct UserId, IPAddress;
SignIns
| where TimeGenerated >= ago(1d)
| join kind=leftanti Prior on UserId, IPAddress
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Identifies newly observed successful interactive source IPs for a scoped user relative to the preceding 14 days. |
| Triage | Review the issuer’s token redemption event, device, MFA, app and session timing. Verify unexpected activity via a trusted channel. |
| Threshold and false positives | Review one unexpected source for a privileged account. Account for VPN exits, carrier address changes and travel. |
| Visibility limits | No coverage of service principals, noninteractive refresh, local sessions or an attacker reusing a familiar IP. |
| ATT&CK | T1078 only for corroborated unauthorized account use. |

<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

Start from a particular application event and ask the destination owner which object was read, what changed or who received the message. For possible exfiltration, obtain the object, classification, actual return or transfer result and recipient. An outbound byte count cannot establish disclosure.

### Q006 · Trace recipients of case-linked application notifications

**Microsoft Defender XDR** · [EmailEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailevents-table) · [Download KQL](../detections/Microsoft-Defender-XDR/java-ghost-bits-cast-attack/Q006.kql)

Enter exact message IDs collected from the application or relay, including the formatting used by Defender for Office 365.

<details>
<summary>Show KQL</summary>

```kusto
let CaseMessageIds = dynamic([]);
EmailEvents
| where Timestamp >= ago(30d) and InternetMessageId in (CaseMessageIds)
| project Timestamp, InternetMessageId, NetworkMessageId, SenderFromAddress,
          RecipientEmailAddress, EmailDirection, DeliveryAction, DeliveryLocation
| order by Timestamp asc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Shows recipient and disposition records for the scoped notification as visible in the monitored mail flow. |
| Triage | Compare relay envelopes and approved recipient lists. For content integrity obtain a controlled copy at the recipient boundary. Verify actual redemption separately for recovery links. |
| Threshold and false positives | Review one unexpected delivered recipient or content discrepancy. BCC, forwarding, distribution-list expansion and transport rules can legitimately change the envelope. |
| Visibility limits | Requires mail traversing the monitored service. An ID may be absent, duplicated or rewritten. These records alone cannot prove content was modified or read. |
| ATT&CK | Downstream impact validation only. |

<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

| Technique | Tactic relevant here | Evidence threshold |
| --- | --- | --- |
| T1190 · Exploit Public-Facing Application | Initial Access | A reachable service and corroborated unauthorized operation attributable to exploitation. An ordinary policy mismatch remains a hunt lead. [15](#ref-15) |
| T1078 · Valid Accounts | Initial Access or subsequent account use in context | Evidence of unauthorized successful use of a linked account. An unfamiliar address alone is insufficient. [16](#ref-16) |
| T1005 · Data from Local System | Collection | Host or application records show a local file was actually collected. Access to a database or remote service needs its own assessment. [17](#ref-17) |

These mappings describe possible actor behavior. The representation error itself is a software weakness. [3](#ref-3) [10](#ref-10)

<a name="sec-14"></a>

## 14. SOC Investigation and Response

1. Record the active policy, loaded artifact, serving route and earliest supported exposure time.
2. Verify the edge and origin records represent the same transaction. Check client-supplied IDs, retries, proxy rewrites and sampling.
3. Obtain an independent destination result and compare it with the principal’s entitlement. Classify the case as confirmed unauthorized effect, explained discrepancy or inconclusive.
4. After remediation, compare the same affected and unaffected routes through one normal release and business cycle. Document gaps that still prevent a historical conclusion.

```mermaid
flowchart TD
node_lead["Observed target discrepancy"]
node_link["Validate correlation and entitlement"]
node_expected["Document approved translation"]
node_result["Check destination result"]
node_ir["Contain and scope confirmed effect"]
node_unknown["Record missing evidence and owner"]
node_lead --> node_link
node_link -->|Explained| node_expected
node_link -->|Unexplained| node_result
node_result -->|Unauthorized success| node_ir
node_result -->|Inconclusive| node_unknown
```

**Figure 3.** A mismatch calls for investigation. Independent evidence determines whether incident containment is warranted.

### Q007 · Measure target mismatches and instrumentation coverage around rollout

**Microsoft Sentinel** · [AppEvents](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/appevents) · [Download KQL](../detections/Microsoft-Sentinel/java-ghost-bits-cast-attack/Q007.kql)

Set the final verified rollout time, event name, roles and property keys used in Q002. Select both weeks in the portal.

<details>
<summary>Show KQL</summary>

```kusto
let Cutover = datetime(null);
let Roles = dynamic([]);
let SuccessEvent = "";
let AuthorizedKey = "";
let ResolvedKey = "";
AppEvents
| where isnotnull(Cutover) and TimeGenerated >= Cutover - 7d and TimeGenerated < Cutover + 7d
| where AppRoleName in (Roles) and isnotempty(SuccessEvent) and Name == SuccessEvent
| extend A=tostring(Properties[AuthorizedKey]), B=tostring(Properties[ResolvedKey])
| extend Complete=isnotempty(A) and isnotempty(B), Phase=iff(TimeGenerated < Cutover,"Before","After")
| summarize Observations=count(), Comparable=countif(Complete), Different=countif(Complete and A != B)
    by AppRoleName, AppVersion, Phase, bin(TimeGenerated, 1d)
| order by TimeGenerated asc
```

</details>

| Interpretation | Analyst guidance |
| --- | --- |
| Detection logic | Counts observed audit records, records with both target IDs and disagreements per release and period. |
| Triage | Check that corrected instances handled normal traffic, fields remained populated and downstream audit confirms the previous effect stopped. |
| Threshold and false positives | Review any new unexplained difference. If volume or the proportion of comparable records falls sharply, investigate instrumentation or sampling before closure. |
| Visibility limits | Days with no events produce no rows. Zero observed discrepancies with poor coverage cannot establish recovery. A rolling deployment requires node-specific cutovers for finer analysis. |
| ATT&CK | Post-remediation verification only. |

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Every scoped route and replica has a verified build and disposition. Exceptions have an owner and due date.
- [ ] Corrected authorization inputs and resolved targets agree on approved and denied control cases, including supported international text.
- [ ] Applicable cloud or gateway WAF controls, mail artifacts and application changes have independent verification.
- [ ] The incident record accounts for affected objects, recipients and identity actions. Token or session revocations are verified at the issuer.
- [ ] Post-change monitoring covers representative traffic. Record the final time window, query inputs, retention gaps and service-owner acceptance.

### References

1. <a name="ref-1"></a>[Black Hat Asia 2026 · conference dates and schedule](https://blackhat.com/archive/asia/2026/briefings/schedule/index.html)
2. <a name="ref-2"></a>[Thinkst · briefing abstract and presenters](https://citation.thinkst.com/talk/103106)
3. <a name="ref-3"></a>[Oracle · Java Language Specification §5.1.3](https://docs.oracle.com/javase/specs/jls/se8/html/jls-5.html#jls-5.1.3)
4. <a name="ref-4"></a>[Imperva · Ghost Bits protection and deployment guidance](https://www.imperva.com/blog/ghost-bits-imperva-customers-protected-against-unicode-encoding-bypass-attacks/)
5. <a name="ref-5"></a>[Security Boulevard · dated syndication of the Imperva article](https://securityboulevard.com/2026/11/ghost-bits-imperva-customers-protected-against-unicode-encoding-bypass-attacks/)
6. <a name="ref-6"></a>[Eclipse CNA · CVE-2025-7962](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2025/7xxx/CVE-2025-7962.json)
7. <a name="ref-7"></a>[GitHub Advisory Database · mail artifact version ranges](https://github.com/advisories/GHSA-9342-92gg-6v29)
8. <a name="ref-8"></a>[JetBrains · fixed security issues, TW-94836](https://www.jetbrains.com/privacy-security/issues-fixed/)
9. <a name="ref-9"></a>[JetBrains CNA · CVE-2025-57733](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2025/57xxx/CVE-2025-57733.json)
10. <a name="ref-10"></a>[MITRE CWE-180 · validation before canonicalization](https://cwe.mitre.org/data/definitions/180.html)
11. <a name="ref-11"></a>[Microsoft Learn · AppRequests](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apprequests)
12. <a name="ref-12"></a>[Microsoft Learn · AppEvents](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/appevents)
13. <a name="ref-13"></a>[Microsoft Learn · SigninLogs](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)
14. <a name="ref-14"></a>[Microsoft Learn · EmailEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailevents-table)
15. <a name="ref-15"></a>[MITRE ATT&CK · T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)
16. <a name="ref-16"></a>[MITRE ATT&CK · T1078 Valid Accounts](https://attack.mitre.org/techniques/T1078/)
17. <a name="ref-17"></a>[MITRE ATT&CK · T1005 Data from Local System](https://attack.mitre.org/techniques/T1005/)
