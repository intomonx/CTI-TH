# 1Password backend and source-control security incident — November 2026

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [11. Credential and Identity Threat Hunting](#sec-11) · [12. Downstream and Resource-Level Hunting](#sec-12) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

1Password reported that an intruder copied some customer account metadata after gaining access to backend services. The operator said vault contents and their protecting keys were unaffected.

**First decision.** Review unexpected invitation, provisioning or recovery messages with the account owner. Correlate a suspicious message with sign-in and account-audit events before declaring account compromise.

<a name="sec-02"></a>

## 2. Incident Intelligence

- 19 Nov 2026: vendor began investigating indications of compromised corporate GitHub access [E01](https://1password.com/blog/update-on-nov-2026-security-incident).
- 25 Nov: public incident disclosure [E01](https://1password.com/blog/update-on-nov-2026-security-incident).
- 28 Nov: scoped source review for this report; RCA still pending in the retrieved disclosure.

Evidence: [E01](https://1password.com/blog/update-on-nov-2026-security-incident) [E02](https://support.1password.com/events-reporting/) [E03](https://support.1password.com/1password-sentinel-integration/) [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_tables.json) [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization). Independent forensic confirmation and precise exposure interval remain open.

No actor identity, motive, geography or targeting attribution established from retrieved vendor evidence [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Account-recovery phishing and downstream identity misuse are defensive hypotheses, not a confirmed campaign. No third-party attribution asserted.

**Source update · 30 November 2026.** 1Password reported that a small number of people had provisioning or recovery invitations outstanding and were notified. The company also described CI/CD access and rotation of potentially exposed infrastructure credentials. Prioritize verification of unexpected recovery messages and preserve the recipient and timing. [Source](https://1password.com/blog/update-on-nov-2026-security-incident)

> [!NOTE]
> The cited incident reporting establishes the public event. Evidence of impact on a particular tenant or customer requires local records.

<a name="sec-03"></a>

## 3. Technical Architecture

```mermaid
flowchart TD
  node_a["Corporate source control"] --> node_b["Build and release"]
  node_b --> node_c["Service backend"]
  node_c --> node_d["Account metadata"]
  node_e["Customer device"] --> node_f["Encrypted vault"]
  node_e --> node_g["Customer identity and audit"]
  node_g --> node_h["Authorized SIEM"]
```

*Figure 1. Architecture and trust boundaries for 1Password backend and source-control security incident.*

<a name="sec-04"></a>

## 4. Exposure Assessment

This is an incident report, not an established product CVE. CVE, CWE, CVSS, EPSS, KEV and patch version: not assigned or not established in retrieved evidence; no invented score. Ransomware association unknown. The vendor reports containment and clean service restoration [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Assess local account exposure only via verified vendor notices and owned audit evidence; no generic vulnerable client version asserted.

List owned Business accounts, admins, recovery owners, provisioning integrations, identity provider, approved CI/CD, and audit retention. Verify vendor notices using known channels; only owners can assess account scope. Use customer Events Reporting when configured [E02](https://support.1password.com/events-reporting/). Do not access vendor systems, collect vault contents or infer customer exposure from service usage.

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

The vendor describes affected account information as including contact and account metadata, and some invitation/recovery link data; it says vaults were not affected [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Assess privacy and social-engineering risk separately from encrypted secret exposure. Local owners map recovery dependencies, privileged groups, provisioning and business continuity; document RTO/RPO and escalation paths without storing personal data here.

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] Use trusted 1Password channels to verify account requests. The operator did not require a blanket vault reset. Handle evidence of an individual account takeover through the usual identity-response process.

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

| Evidence | Source | Gap |
|---|---|---|
| Sign-in, audit, item usage | Owned 1Password Events Reporting [E02](https://support.1password.com/events-reporting/) | Confirm retention and event availability |
| Sentinel | OnePasswordEventLogs_CL; TimeGenerated, log_source [E04](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_tables.json) | Confirm installed schema, scope and ingest delay |
| Mail and IdP | Authorized local logs | Exact connector and fields unknown |
| Source-control audit | Owned GitHub organization [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) | Confirm audit scope and CI coverage |

Document UTC time, collector, source, SHA-256, scope and custody transfers in restricted case storage. Never place user identifiers, raw events or secrets in this repository.

[Open the 3 indicator records](../indicators/1password-backend-incident-nov-2026.json). Classifications in the original register include 3 behavioral ioa.

<details>
<summary>Indicator values and handling</summary>

| Type | Observable | Classification | Handling | Limitations |
|---|---|---|---|---|
| behavior | Unsolicited 1Password recovery or invitation request with unexplained identity activity | behavioral_ioa | hunt | Analyst defensive hypothesis; not published actor infrastructure or observed customer compromise; do not block automatically. |
| behavior | Unexpected 1Password administrative or privileged access change | behavioral_ioa | hunt | Analyst defensive hypothesis; not published actor infrastructure or observed customer compromise; do not block automatically. |
| behavior | Unapproved source-control or CI release provenance change in an owned environment | behavioral_ioa | hunt | Analyst defensive hypothesis; not published actor infrastructure or observed customer compromise; do not block automatically. |

</details>

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

### Scenario-to-platform coverage

**S01** · Unexpected recovery or invitation requests. H01 checks the recipient's account history. Q02 checks mail delivery in Defender XDR when Defender for Office 365 covers the mailbox.

**S02** · Account and privileged access changes. H02 checks 1Password audit records. Q03 adds the Entra sign-in history for a confirmed recipient in Sentinel where the relevant account is federated.

**S03** · Source-control and release provenance review

- **Sentinel** · Native investigation or visibility gap. Provider-side incident. Customer Sentinel data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Source-control and release provenance review. Hunts: H03.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Source-control and release provenance review. Hunts: H03.

**S04** · Sentinel event coverage for investigation

- **Sentinel** · Query available. Existing Sentinel query mapped to this scenario on documented tables OnePasswordEventLogs_CL. Evidence: OnePasswordEventLogs_CL. Hunts: Q01.
- **Defender XDR** · Native investigation or visibility gap. Provider-side incident. Customer Defender XDR data covers only the organisation's own identities, endpoints and API use, not the provider's systems; the native investigations define what to review. Evidence: Sentinel event coverage for investigation. Hunts: H03.

<details>
<summary>Q01 · Sentinel event coverage for investigation</summary>

- **Objective** · Establish whether the expected account event categories are present across the incident window
- **Data** · OnePasswordEventLogs_CL; TimeGenerated and log_source from connector definition
- **Lookback** · 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only)
- **Procedure** · Run only with approval in dedicated workspace after setting ApprovedDedicatedWorkspace true; inspect daily event counts. Compare each expected event category to connector health and retention; missing rows mean unknown, not zero activity. Query is a visibility check, not an alert.
- **Decision** · Review counts by category and day; do not interpret as attack signal. Missing categories require ingestion/retention review.
- **False positives** · Legitimate low usage, disabled event categories, ingest delay
- **Blind spots** · Missing table, partial ingestion, shared workspace
- **Follow-up** · Day, category, count and connector status
- **Hypothesis** · Missing or inconsistent telemetry limits investigation; counts alone do not establish compromise
- **Evidence** · E02 E03 E04
- **Scenario** · S04
- **IOC/IOA** · No indicator; visibility only
- **Platform** · Microsoft Sentinel
- **Fields or native evidence** · TimeGenerated, log_source (public connector definition); local schema not tested
- **Scope and parameters** · A dedicated authorized workspace containing only in-scope account data; default disabled
- **Tuning** · Keep default false until scope confirmed; adjust dates and confirm expected data types
- **Positive fixture** · Synthetic authorized records within window
- **Negative fixture** · Synthetic records outside window or disabled scope
- **Edge fixture** · Synthetic missing event category or empty dataset
- **Prerequisites** · Authorized read-only dedicated workspace, connector confirmed, scope enabled by owner
- **Frequency** · Once per investigation and daily if needed
- **Severity / entities** · Informational visibility; workspace and category
- **SOC response** · Route coverage gaps to monitoring owner before concluding no compromise

**Microsoft Sentinel** · [Query file](../detections/Microsoft-Sentinel/1password-backend-incident-nov-2026/Q01.kql) · [OnePasswordEventLogs_CL](https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/1Password/Data%20Connectors/1Password_ccpv2/1Password_tables.json)

```kusto
let ApprovedDedicatedWorkspace = false; // Set true only after owner confirms the workspace contains only in-scope account data.
let Start = datetime(2026-11-19T00:00:00Z);
let End = datetime(2026-11-29T00:00:00Z);
OnePasswordEventLogs_CL
| where ApprovedDedicatedWorkspace and TimeGenerated >= Start and TimeGenerated < End
| where log_source in ('signinattempts', 'auditevents', 'itemusages')
| summarize EventCount=count() by log_source, bin(TimeGenerated, 1d)
| order by TimeGenerated asc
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
| All hunts | ATT&CK (status) | No observed ATT&CK mapping asserted |
| H01, H02, H03 | Platform | Native read-only investigation |
| H01, H02, H03 | Fields or native evidence | Use actual local event fields, action, actor, outcome and time; verify coverage |
| All hunts | Expected result and interpretation | Correlated lead or visibility gap; absence is not proof of safety |
| All hunts | Validation at time of drafting | V0 conceptual, execution NOT EXECUTED |
| H01, H02, H03 | Prerequisites | Owner authorization, read-only evidence, UTC normalization and retention |

</details>

**Hunting queries**  [Q01](../detections/Microsoft-Sentinel/1password-backend-incident-nov-2026/Q01.kql) (Sentinel)

<details>
<summary>H01 · Unexpected recovery or invitation requests</summary>

- **Objective** · Identify account-related social engineering and possible recovery abuse
- **Data** · User reports, message metadata, sign-in attempts and account audit records
- **Lookback** · 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only)
- **Procedure** · Compare unsolicited provisioning/recovery requests to owner-confirmed tickets and trusted vendor notifications; correlate with account activity in authorized logs. Do not open unexpected links.
- **Decision** · Unapproved recovery plus corroborating identity activity merits escalation; message alone is not account takeover.
- **False positives** · Legitimate invitation or help-desk recovery
- **Blind spots** · Off-platform phishing, unavailable logs
- **Follow-up** · Restricted message ID, pseudonymous account, event time, approved ticket
- **Hypothesis** · Exposed contact metadata may enable convincing phishing; no customer campaign asserted
- **Evidence** · E01 E02
- **Scenario** · S01
- **IOC/IOA** · I01 (analyst-derived behavior, not malicious IOC)
- **Scope and parameters** · Owned 1Password Business accounts and approved mail/identity records
- **Tuning** · Use trusted channel and owner confirmation, not display name
- **Positive fixture** · Synthetic unexpected request plus unexplained account change
- **Negative fixture** · Synthetic approved recovery
- **Edge fixture** · Synthetic missing mail headers
- **Frequency** · Daily during 14-day watch
- **Severity / entities** · Medium, high when corroborated; account and message
- **SOC response** · Preserve evidence and escalate through identity IR

</details>



<details>
<summary>H03 · Source-control and release provenance review</summary>

- **Objective** · Assess analogous compromise risk in the organization's own delivery systems
- **Data** · Organization audit, repository history, reviewed changes, CI run and artifact provenance
- **Lookback** · 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only)
- **Procedure** · Compare release commits and build provenance to approved changes; inspect unexplained repository access, workflow/permission changes and artifacts. Reconcile with change owner and IdP events. Do not access vendor systems or secret values.
- **Decision** · An unapproved release or permissions change with independent evidence is a lead; ordinary code changes are not evidence of compromise.
- **False positives** · Approved automation and releases
- **Blind spots** · Incomplete Git audit and CI retention
- **Follow-up** · Repository, commit, build ID, change owner, timestamp
- **Hypothesis** · Unexpected source-control access or release provenance may expose an owned build; hypothetical, not a claim about customer compromise
- **Evidence** · E01 E05
- **Scenario** · S03
- **IOC/IOA** · I03 (analyst-derived behavior, not malicious IOC)
- **Scope and parameters** · Authorized GitHub organization and its own CI/CD pipelines
- **Tuning** · Use owner-maintained scope and verified release reference
- **Positive fixture** · Synthetic release with unapproved workflow change
- **Negative fixture** · Synthetic approved signed release
- **Edge fixture** · Synthetic missing CI audit history
- **Frequency** · Per release plus daily review
- **Severity / entities** · High for confirmed provenance discrepancy; repo and build
- **SOC response** · Escalate to engineering security owner; preserve artifacts, no live modification

</details>

<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

Monitor for at least 14 days following local disposition: unexpected recovery requests, administrative changes, unusual account activity and owner-confirmed release discrepancies. Record coverage and exceptions daily; extend where evidence gaps persist. Validate integration health and normal workflows after any authorized change.

<a name="sec-11"></a>

## 11. Credential and Identity Threat Hunting

<details>
<summary>H02 · Account and privileged access changes</summary>

- **Objective** · Identify unusual sign-in, group or vault access activity
- **Data** · Events Reporting sign-in attempts, audit and item usage; approved IdP records
- **Lookback** · 19–28 Nov 2026 UTC; compare 20 Oct–18 Nov UTC when retained (Q01 counts current window only)
- **Procedure** · Review account and group changes and item-usage deviations against prior authorized activity and change records. Validate actor, timestamp, action, outcome in actual event fields; never collect vault contents.
- **Decision** · Unexplained privileged change or unusual access with corroboration triggers investigation. Missing data means unknown.
- **False positives** · Approved administrative changes and onboarding
- **Blind spots** · Retention gaps or uncollected activity
- **Follow-up** · Account, group, vault identifier held privately, timestamp, change ticket
- **Hypothesis** · Potential identity abuse may cause unexplained privileged changes; not observed locally
- **Evidence** · E01 E02 E03
- **Scenario** · S02
- **IOC/IOA** · I02 (analyst-derived behavior, not malicious IOC)
- **Scope and parameters** · Owned 1Password Business tenant
- **Tuning** · Disjoint baseline; exclude only approved changes
- **Positive fixture** · Synthetic unapproved privilege change with sign-in anomaly
- **Negative fixture** · Synthetic approved group update
- **Edge fixture** · Synthetic missing actor ID
- **Frequency** · Daily and after owner recovery
- **Severity / entities** · High for corroborated privilege abuse; account and group
- **SOC response** · Escalate to account owner and IR; preserve relevant event IDs

</details>

<a name="sec-12"></a>

## 12. Downstream and Resource-Level Hunting

The vendor reports that invitation or recovery tokens required an additional SSO sign-in or emailed code. For a notified user, establish who controlled the mailbox or SSO session at completion. A delivered message, a successful sign-in and a completed recovery are three distinct observations. [Vendor disclosure](https://1password.com/blog/update-on-nov-2026-security-incident)

<details>
<summary>Q02 · Defender XDR · Find recovery-themed messages delivered to a notified recipient</summary>

Use the verified recipient address and the case window. The result preserves the message ID for mail tracing. Start with one matching delivery and compare sender history and ticketed provisioning with the preceding 30 days. Legitimate onboarding can match. Ask the recipient through a known channel, inspect message authentication, and verify completion in the 1Password audit trail. Subject filtering misses translated or generic lures, and delivery does not establish a click. Conditional mapping for a confirmed lure is [T1566, Phishing](https://attack.mitre.org/techniques/T1566/). [EmailEvents schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailevents-table)

```kusto
let Recipient = "replace-with-notified-recipient@example.invalid";
EmailEvents
| where Timestamp >= ago(14d) and RecipientEmailAddress =~ Recipient
| where Subject contains "1Password" and (Subject contains "recover" or Subject contains "invit" or Subject contains "provision")
| where DeliveryAction =~ "Delivered"
| project Timestamp, NetworkMessageId, SenderFromAddress, RecipientEmailAddress, Subject, DeliveryLocation
| order by Timestamp asc
```

</details>

<details>
<summary>Q03 · Sentinel · Identify an unfamiliar source IP following a recovery notice</summary>

Set the recipient's Entra object ID and the UTC time of the verified notice. Compare successful interactive sign-ins in the following 24 hours with the preceding 14 days. Review each new IP against device, MFA and travel records. Prioritize a new source corroborated by an unrequested account change. Mobile networks, VPNs and a new employee can all produce matches. Incomplete history, an established attacker IP and non-federated recovery limit coverage. Conditional mapping for corroborated account use is [T1078, Valid Accounts](https://attack.mitre.org/techniques/T1078/). [SigninLogs schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs)

```kusto
let RecipientObjectId = "replace-with-entra-object-id";
let Notice = datetime(2026-11-25T00:00:00Z); // Replace with the verified UTC notice time.
let Successes = SigninLogs
| where UserId =~ RecipientObjectId and ResultType == "0" and IsInteractive == true and isnotempty(IPAddress)
| project TimeGenerated, IPAddress, AppDisplayName, CorrelationId;
let Prior = Successes | where TimeGenerated >= Notice - 14d and TimeGenerated < Notice | distinct IPAddress;
Successes
| where TimeGenerated >= Notice and TimeGenerated < Notice + 1d
| join kind=leftanti Prior on IPAddress
| order by TimeGenerated asc
```

</details>

> [!TIP]
> Check item usage only for the verified account and time interval. A vault item event can narrow the investigation to a relying service. Ask its owner for authentication and resource-access records before declaring that a stored credential was used.

<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

**Analyst assessment.** Use the disclosed employee account compromise as the vendor-side context. For a customer case, require identity or account-audit evidence of unauthorized use. The mapping is conditional on that observation.

The mappings below describe investigation hypotheses or coverage. A matching event needs corroboration before attributing an adversary technique.

| Technique | Name | Tactic | Related hunt |
|---|---|---|---|
| [T1078](https://attack.mitre.org/techniques/T1078/) | Valid Accounts | Stealth, Persistence, Privilege Escalation, Initial Access | Native investigation; see evidence condition above |

<a name="sec-14"></a>

## 14. SOC Investigation and Response

1. Verify vendor notice through known channel and identify impacted account owners.
2. Preserve authorized mail, audit, identity and change evidence.
3. Confirm event coverage with Q01 when authorized; run H01–H03 against scoped records.
4. Escalate corroborated unexplained recovery, privilege or release changes to IR.
5. Record per-account and service disposition; maintain privacy and access controls.

Vendor advises vigilance for unexpected 1Password-related contact and states routine customer account changes are not required on the disclosed facts [E01](https://1password.com/blog/update-on-nov-2026-security-incident). Follow current official guidance, confirm suspicious notices independently, and have the account owner determine any targeted recovery or credential actions based on evidence. Preserve records before owner-approved changes; plan rollback and continuity for any affected owned integration. No remediation executed.

```mermaid
flowchart TD
    node_history["Build and release: historical inventory"] --> node_exposed{"Affected during the review window?"}
    node_exposed -->|Confirmed| node_logs["Correlate service and downstream audit records"]
    node_exposed -->|Uncertain| node_gap["Recover build, routing and retention evidence"]
    node_logs --> node_change{"Unexplained activity corroborated?"}
    node_change -->|Yes| node_ir["Preserve evidence and scope incident response"]
    node_change -->|No| node_verify["Record coverage and verify remediation"]
```

*Figure 2. Evidence and escalation decisions for 1Password backend and source-control security incident.*

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Close only after notification status, owners and scoped accounts are dispositioned; relevant logs are reviewed or gaps documented; unexplained findings are resolved or formally accepted; recovery workflow and business continuity checked; post-remediation monitoring completed. No local closure asserted.

<details>
<summary>Previous publication checks · 29 November 2026</summary>

1Password reported that an attacker copied some customer account metadata. The operator reported that customers’ vault contents and the keys protecting them remained secure. [Primary source](https://1password.com/blog/update-on-nov-2026-security-incident)

The KQL block passed syntax parsing. Offline semantic analysis returned no diagnostics for 1 of 1 exports.

</details>

### References and evidence registers

[1password.com](https://1password.com/blog/update-on-nov-2026-security-incident)

<details>
<summary>Source register</summary>

- [E01](https://1password.com/blog/update-on-nov-2026-security-incident) — 1Password incident disclosure; publication 2026-11-25; accessed 28 Nov 2026 UTC. First-party account, not independent customer or vendor forensic evidence.

- [E02](https://support.1password.com/events-reporting/) — 1Password Events Reporting; publication not stated; accessed 28 Nov 2026 UTC. Customer telemetry only; does not provide vendor backend evidence.

- [E03](https://support.1password.com/1password-sentinel-integration/) — 1Password Sentinel integration; publication not stated; accessed 28 Nov 2026 UTC. Confirm deployed connector/version and permissions locally.

- [E05](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) — GitHub organization audit documentation; publication not stated; accessed 28 Nov 2026 UTC. Only authorized organization records; not access to vendor's corporate account.

</details>

<details>
<summary>Evidence register</summary>

| ID | Finding and limitations | Source date | Reference |
|---|---|---|---|
| E01 | Vendor reports investigation starting Nov 19 after corporate GitHub account compromise, unauthorized backend code and copying of account metadata; CI/CD was accessed. Vendor says vault data and protecting keys were unaffected and remediation undertaken; RCA pending. First-party account, not independent customer or vendor forensic evidence. | 2026-11-25 | [Source](https://1password.com/blog/update-on-nov-2026-security-incident) |
| E02 | Business Events Reporting supplies sign-in attempts, item usage and audit activity to supported SIEM systems. Customer telemetry only; does not provide vendor backend evidence. | Unknown; observed 2026-11-28 | [Source](https://support.1password.com/events-reporting/) |
| E03 | Vendor documents a Sentinel integration for Business account activity. Confirm deployed connector/version and permissions locally. | Unknown; observed 2026-11-28 | [Source](https://support.1password.com/1password-sentinel-integration/) |
| E05 | Organization audit records can expose actor, action, repository and time, subject to event availability. Only authorized organization records; not access to vendor's corporate account. | Unknown; observed 2026-11-28 | [Source](https://docs.github.com/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization) |

</details>

[Publication record and source revision](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/publications/2026-11-29/reports/1password-backend-incident-nov-2026.md) · [Detailed platform assessment](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/1password-backend-incident-nov-2026/coverage-assessment.json) · [Source evidence](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/1password-backend-incident-nov-2026/source-evidence.csv) · [Recorded hunt checks](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/1password-backend-incident-nov-2026/hunt-validation.json)

### Validation and remaining gaps · 1 December 2026

The vendor disclosure, Events Reporting guide, connector table definition and Microsoft schemas support this review. The report's Mermaid flowcharts passed grammar checks. KQL received offline review only. Local mail routing, sign-in retention, invitation completion and downstream credential use require tenant evidence. The vendor's full root-cause analysis was pending in the cited disclosure.
