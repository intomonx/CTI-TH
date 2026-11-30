# Barracuda ESG and appliances — CVE-2026-116606 / CVE-2026-111560

[1. Executive Briefing](#sec-01) · [2. Incident Intelligence](#sec-02) · [3. Technical Architecture](#sec-03) · [4. Exposure Assessment](#sec-04) · [5. Attack Paths and Blast Radius](#sec-05) · [6. Incident Response and Containment](#sec-06) · [7. Forensic Visibility and Telemetry](#sec-07) · [8. Asset Inventory and Coverage](#sec-08) · [9. Detection Engineering](#sec-09) · [10. Anomaly-Based Threat Hunting](#sec-10) · [13. MITRE ATT&CK Mapping](#sec-13) · [14. SOC Investigation and Response](#sec-14) · [15. Closure Criteria and References](#sec-15)

<a name="sec-01"></a>

## 1. Executive Briefing

Barracuda reported exploitation affecting exposed appliance administration. One CVE concerns ESG configuration integrity. The second affects privileged execution on several Barracuda product families.

**First decision.** Compare appliance configuration restores, administrator sessions and timezone changes with authorized maintenance. Investigate each device according to its model and historical management exposure.

<a name="sec-02"></a>

## 2. Incident Intelligence

| Date (UTC unless stated) | Event | Source |
|---|---|---|
| 2026-10-15 | CVE-2026-111560 reported by Barracuda to CNA | [E4] |
| 2026-10-22 | CVE-2026-116606 reported by Barracuda to CNA | [E3] |
| 2026-11-02 | Advisory, CVE records and Mandiant disclosures published | [E1][E3][E4] |
| 2026-11-05 14:30 EST | Vendor changes CVE-2026-116606 'Authentication Required' to 'No (Administrative UI Access Required)' | [E1] |
| 2026-11-09 21:00 EST | Vendor reports exploitation affecting a small number of organizations | [E1] |
| 2026-11-09 to 11-11 | Third party reports 17 attempts against CVE-2026-116606 from 15 IPs (secondary, unverified) | [E10] |
| 2026-11-10 | CISA adds both CVEs to KEV; due 2026-11-13 | [E7][E2] |
| 2026-11-16 | CSA Singapore alert; states public PoC exists | [E9] |

Confidence: exploitation **high** (vendor, CISA KEV and two national CERTs agree). Scope, actor and victimology **low** (no source discloses them). Source chronology is not an observed attack timeline.

No source attributes the exploitation to an actor, campaign, sector or geography [E1][E2][E7][E9]. 2023 ESG exploitation by UNC4841 (CVE-2023-2868, CVE-2023-7102) is historical context only; no source links it to these CVEs, and none is asserted. KEV known ransomware campaign use: Unknown [E7]. Do not infer local targeting.

### Primary record check · 30 November 2026

| Identifier | Source | Published (UTC date) | Record updated | CNA CVSS |
|---|---|---|---|---|
| [CVE-2026-116606](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/116xxx/CVE-2026-116606.json) | Mandiant | 2026-11-02 | 2026-11-16 | v4.0 9.3 |
| [CVE-2026-111560](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/111xxx/CVE-2026-111560.json) | Mandiant | 2026-11-02 | 2026-11-11 | v4.0 8.6 |

> [!NOTE]
> The cited product record establishes the vulnerability. The incident scenarios below describe potential effects on an exposed deployment. Confirm build, reachability and observed activity separately.

<a name="sec-03"></a>

## 3. Technical Architecture

The CNA’s assessment for CVE-2026-116606 describes the conditions below. Check them against the deployed service and its trust boundaries. [CVE record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/116xxx/CVE-2026-116606.json)

| Condition | CNA assessment |
|---|---|
| Access vector | Network |
| Privileges required | None |
| User interaction | None |
| Attack complexity | Low |

```mermaid
flowchart TD
    node_a["Appliance inventory"] --> node_b["ESG configuration history"]
    node_a --> node_c["Administrative audit records"]
    node_b --> node_d["Compare changes with approved maintenance"]
    node_c --> node_d
    node_d --> node_e["Preserve unexplained changes for investigation"]
```

*Figure 1. Architecture and trust boundaries for Barracuda ESG and appliances.*

<a name="sec-04"></a>

## 4. Exposure Assessment

<details>
<summary>Product and version entries from the assigning authority</summary>

| Product and platform | Recorded status | Version or range |
|---|---|---|
| CVE-2026-116606 · Barracuda Email Security Gateway (ESG) | affected | `0` before `9.4.0.030` |
| CVE-2026-111560 · Barracuda Email Security Gateway (ESG) | affected | `0` through `9.4.0.27` |
| CVE-2026-111560 · Barracuda Load Balancer Application Delivery Controller (ADC) | affected | `0` through `6.4.0` |
| CVE-2026-111560 · Barracuda Web Application Firewall (WAF) | affected | `0` through `11.0.1` |
| CVE-2026-111560 · Barracuda Web Security Gateway (WSG) | affected | `0` through `16.1.100.100` |
| CVE-2026-111560 · Barracuda Message Archiver (BMA) | affected | `0` through `5.5.4.0` |
| CVE-2026-111560 · Barracuda WAF Control Center (WCC) | affected | `0` through `2.2.1` |

Apply each row to its product and release branch. Version labels, including vendor-defined ranges, retain the authority's meaning. For backported fixes, match the distributor's build or package release. [CVE-2026-116606](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/116xxx/CVE-2026-116606.json) · [CVE-2026-111560](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/111xxx/CVE-2026-111560.json)

</details>

| CVE | Type / CWE | CNA CVSS 4.0 [E3][E4] | NVD CVSS 3.1 [E5][E6] | Vendor | KEV [E7] | EPSS 2026-11-27 [E8] |
|---|---|---|---|---|---|---|
| CVE-2026-116606 | Authentication bypass, CWE-288 | 9.3 `AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N` | 9.8 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H` | High, 9.3 | 2026-11-10 / due 2026-11-13; ransomware Unknown | 0.13801 (p 0.97184) |
| CVE-2026-111560 | OS command injection, CWE-78 | 8.6 `AV:N/AC:L/AT:N/PR:H/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N` | 7.2 `AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:H/A:H` | High, 8.6 | 2026-11-10 / due 2026-11-13; ransomware Unknown | 0.10795 (p 0.96573) |

CSA's 9.8 / 7.2 [E9] are the NVD CVSS 3.1 scores; vendor and news 9.3 / 8.6 are the CNA CVSS 4.0 scores. They are different scoring versions, not a contradiction. All metrics observed 2026-11-28 UTC.

**Affected products and patches (vendor [E1])**

| Product | CVE-2026-116606 | CVE-2026-111560 | Patch |
|---|---|---|---|
| Email Security Gateway (ESG) | Yes | Yes | BNSF-40425 (9.4.017+), BNSF-40430 (<9.4.017) |
| Load Balancer ADC | No | Yes | BNADC-16586 |
| Web Application Firewall (WAF) | No | Yes | BNADC-16586 |
| Message Archiver (BMA) | No | Yes | BNMA-32468 |
| WAF Control Center (WCC) | No | Yes | BNWF-60060 |
| Web Security Gateway (WSG) | No | Yes | BNYF-24789 |

**Affected-version boundaries — sources disagree.** Rev 1 stated the listed versions were affected only *below* them; that is not what the CNA says.

| Product | CNA MNDT-2026-0041/0042 [E3][E4] | Cyber Centre [E2] | NVD CPE (versionEndExcluding) [E5][E6] |
|---|---|---|---|
| ESG (116606) | < 9.4.0.030 | prior to 9.4.0.030 | < 9.4.0.030 |
| ESG (111560) | <= 9.4.0.27 | prior to 9.4.0.030 | < 9.4.0.029 |
| Load Balancer ADC | <= 6.4.0 | prior to 6.4.0 | < 6.4 |
| WAF | <= 11.0.1 | prior to 11.0.1 | < 12.3.1.002 |
| WSG | <= 16.1.100.100 | prior to 16.1.100.100 | < 15.0.0.009 |
| BMA | <= 5.5.4.0 | prior to 5.5.4.0 | < 5.5.4.002 |
| WCC | <= 2.2.1 | prior to 2.2.1 | not listed |

Treat the listed versions themselves as affected (CNA). The vendor page gives patch IDs, not fixed build numbers, so confirm the patch is applied rather than relying on a version comparison. The NVD WAF/WSG boundaries are inconsistent with the CNA and remain an open question.

Inventory every ESG (physical and virtual), Load Balancer ADC, WAF, WSG, BMA and WCC instance. For each record: owner, model, firmware build, whether the relevant patch ID is applied [E1], and whether the administrative interface was reachable from the internet or other untrusted networks at any time since at least 2026-11-02 (earlier if configuration history allows). Classify as affected-unpatched, patched (with evidence), not affected, or unknown. Prioritize: ESG with exposed admin UI (unauthenticated chain), then other products with exposed admin UI, then internal-only.

### Exploitation evidence reviewed on 1 December 2026

| Identifier | Assigning authority and record update | SSVC exploitation field and assessment date | CISA KEV 2026.11.27 |
|---|---|---|---|
| [CVE-2026-116606](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/116xxx/CVE-2026-116606.json) | Mandiant · 2026-11-16 | active (2026-11-11) | Listed · 2026-11-10 · due 2026-11-13 · ransomware use: Unknown |
| [CVE-2026-111560](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/111xxx/CVE-2026-111560.json) | Mandiant · 2026-11-11 | active (2026-11-02) | Listed · 2026-11-10 · due 2026-11-13 · ransomware use: Unknown |

The SSVC column reports a dated assessment in the CVE record. A catalog listing establishes exploitation in the wild. An absent listing or an older assessment leaves exploitation unresolved unless a separate source establishes it. Local impact requires the asset and activity evidence below. [CISA catalog snapshot](https://github.com/cisagov/kev-data/blob/2e72167134c741e68926dacbbb632ab543b28f13/known_exploited_vulnerabilities.json)

<a name="sec-05"></a>

## 5. Attack Paths and Blast Radius

ESG sits inline on mail flow and holds relay, policy and directory-integration configuration; root compromise could expose or alter mail in transit and integration credentials. ADC/WAF/WSG sit inline on web traffic; BMA holds archived mail. Record per asset: dependent services, identities and secrets stored on the appliance, data classes and recovery objectives. Blast radius is potential, not observed.

<a name="sec-06"></a>

## 6. Incident Response and Containment

- [ ] Restrict administrative access to trusted networks and apply the product-specific patches. Confirm patch identifiers on the appliance, including intermediate updates required by older builds.

<a name="sec-07"></a>

## 7. Forensic Visibility and Telemetry

Needed: appliance administrative web/audit logs (source IP, account, action), configuration change and backup/restore history, firmware/patch history, system logs available through vendor support, and network flow or firewall logs for management-interface access and appliance-initiated outbound connections. Verify retention back to at least 2026-11-02 and UTC normalization. Root compromise can alter on-box logs, so prefer off-box copies (syslog/SIEM) and vendor-assisted collection. Exact log field names are not documented in the sources and must be verified locally.

[Open the 3 indicator records](../indicators/barracuda-nov-2026.json). Classifications in the original register include 2 behavioral ioa, 1 exposure.

<details>
<summary>Indicator values and handling</summary>

| Type | Observable | Classification | Handling | Limitations |
|---|---|---|---|---|
| behavior | Configuration import or backup restore on ESG not matched to an approved change | behavioral_ioa | hunt | Source-derived hypothesis; approved maintenance may match; not an observed attacker artifact. |
| behavior | Timezone configuration value containing characters outside a normal time-zone identifier | behavioral_ioa | hunt | Source-derived hypothesis, not an observed attacker artifact; verify legitimate configuration. |
| behavior | Admin UI access from outside the management allowlist | exposure | enrich | Exposure context only; not evidence of compromise or a malicious IOC. |

</details>

<a name="sec-08"></a>

## 8. Asset Inventory and Coverage

### Scenario-to-platform coverage

**S1** · Unapproved ESG configuration import/restore

- **Sentinel** · Native investigation or visibility gap. Barracuda ESG and appliances logs can reach Sentinel through CEF or Syslog (CommonSecurityLog, Syslog), but no documented field identifies the vulnerable build or exploitation of this CVE. Forwarded admin and authentication events are corroboration inside the native procedure. Evidence: Unapproved ESG configuration import/restore. Hunts: H1.
- **Defender XDR** · Native investigation or visibility gap. No Defender for Endpoint sensor runs on Barracuda ESG and appliances, so Defender XDR holds no inventory or event data from the device itself. Evidence: Unapproved ESG configuration import/restore. Hunts: H1.

**S2** · Unexplained timezone configuration change on ESG

- **Sentinel** · Native investigation or visibility gap. Barracuda ESG and appliances logs can reach Sentinel through CEF or Syslog (CommonSecurityLog, Syslog), but no documented field identifies the vulnerable build or exploitation of this CVE. Forwarded admin and authentication events are corroboration inside the native procedure. Evidence: Unexplained timezone configuration change on ESG. Hunts: H1.
- **Defender XDR** · Native investigation or visibility gap. No Defender for Endpoint sensor runs on Barracuda ESG and appliances, so Defender XDR holds no inventory or event data from the device itself. Evidence: Unexplained timezone configuration change on ESG. Hunts: H1.

**S3** · Unapproved administrative timezone change on other listed appliances

- **Sentinel** · Native investigation or visibility gap. Barracuda ESG and appliances logs can reach Sentinel through CEF or Syslog (CommonSecurityLog, Syslog), but no documented field identifies the vulnerable build or exploitation of this CVE. Forwarded admin and authentication events are corroboration inside the native procedure. Evidence: Unapproved administrative timezone change on other listed appliances. Hunts: H1.
- **Defender XDR** · Native investigation or visibility gap. No Defender for Endpoint sensor runs on Barracuda ESG and appliances, so Defender XDR holds no inventory or event data from the device itself. Evidence: Unapproved administrative timezone change on other listed appliances. Hunts: H1.

**S4** · Hypothesized downstream mail relay, rule or account changes

- **Sentinel** · Native investigation or visibility gap. Barracuda ESG and appliances logs can reach Sentinel through CEF or Syslog (CommonSecurityLog, Syslog), but no documented field identifies the vulnerable build or exploitation of this CVE. Forwarded admin and authentication events are corroboration inside the native procedure. Evidence: Hypothesized downstream mail relay, rule or account changes. Hunts: H1.
- **Defender XDR** · Native investigation or visibility gap. No Defender for Endpoint sensor runs on Barracuda ESG and appliances, so Defender XDR holds no inventory or event data from the device itself. Evidence: Hypothesized downstream mail relay, rule or account changes. Hunts: H1.

<a name="sec-09"></a>

## 9. Detection Engineering

> [!IMPORTANT]
> The KQL was checked offline. Run it first on a known asset and verify table coverage, time range and permissions before interpreting empty results. Queries with empty scope parameters require local values.

<details>
<summary>Shared hunt specifications</summary>

| Applies to | Field | Archived guidance |
|---|---|---|
| All hunts | Platform | Native |
| All hunts | Expected result and interpretation | Asset-specific leads with timestamp, source and account; absence is not proof of safety |
| All hunts | Tuning | Exclude only documented approved changes |
| All hunts | Validation at time of drafting | V0 conceptual; tests NOT EXECUTED |
| All hunts | Prerequisites | Read-only access, scoped assets, local field verification, UTC normalization, off-box log copy |
| All hunts | Frequency | Analyst-run daily during triage |
| All hunts | SOC response | Preserve evidence, treat appliance as potentially compromised, escalate to incident response and vendor support |

</details>

<details>
<summary>H1 · ESG unauthorized configuration import/restore</summary>

- **Objective** · Find configuration imports/restores and configuration drift on ESG consistent with CVE-2026-116606 abuse
- **Data** · ESG administrative audit/web logs, configuration and backup/restore history, firewall/flow logs for admin UI
- **Lookback** · From 2026-11-02 (or earliest retained) to present; baseline prior 30 days non-overlapping
- **Procedure** · Export configuration and backup/restore history via vendor-supported read-only means; list imports/restores with time, source and account; match to approved changes; diff current configuration against pre-2026-11-02 known-good backup.
- **Decision** · Unmatched import/restore OR unexplained configuration diff OR admin UI access from outside management allowlist
- **False positives** · Approved restores, migrations, vendor support actions
- **Blind spots** · On-box log tampering after root, short retention, missing backup history
- **Follow-up** · Change tickets, source IP, admin account, firewall logs, outbound connections from appliance
- **Hypothesis** · If CVE-2026-116606 was exploited, configuration history shows an import/restore not matched to an approved change, and the configuration differs from a known-good backup (source-derived from E3; not an observed IOC)
- **Evidence** · E1 E3 E7
- **Scenario** · S1 S4
- **IOC/IOA** · I01 I03 (behavior/exposure hypotheses; no atomic IOC)
- **ATT&CK (status)** · T1190 (contextual, vulnerability class)
- **Fields or native evidence** · Local field names unverified; collect time (UTC), source IP, account, action (import/restore), outcome, configuration diff
- **Scope and parameters** · Authorized ESG inventory only
- **Positive fixture** · Benign synthetic restore event without matching ticket, not executed
- **Negative fixture** · Benign synthetic restore with matching approved ticket, not executed
- **Edge fixture** · Restore event with missing source IP field, not executed
- **Severity / entities** · High if unmatched import on exposed ESG; entities: appliance, source IP, account

</details>

<details>
<summary>H2 · Timezone configuration injection review</summary>

- **Objective** · Find timezone configuration values or changes consistent with CVE-2026-111560 abuse
- **Data** · Administrative audit logs, configuration history, firewall/flow logs for appliance outbound traffic
- **Lookback** · From 2026-11-02 (or earliest retained) to present; baseline prior 30 days non-overlapping
- **Procedure** · Record the current timezone value and change history on each listed appliance; flag non-identifier values or unapproved changes; correlate with the admin session and appliance-initiated outbound connections in the same window.
- **Decision** · Timezone value not matching a plain time-zone identifier OR unapproved timezone change, correlated with admin session
- **False positives** · Legitimate timezone changes during maintenance
- **Blind spots** · Value reverted after execution, log tampering, short retention
- **Follow-up** · Admin account history, source IP, outbound connections, configuration diff
- **Hypothesis** · If CVE-2026-111560 was exploited, the timezone setting holds or held a value that is not a plain time-zone identifier, changed without approval (source-derived from E4; not an observed IOC)
- **Evidence** · E1 E4 E7
- **Scenario** · S2 S3
- **IOC/IOA** · I02 I03 (behavior/exposure hypotheses; no atomic IOC)
- **ATT&CK (status)** · T1059.004, T1078 (contextual)
- **Fields or native evidence** · Local field names unverified; collect time (UTC), account, source IP, setting name, old/new value
- **Scope and parameters** · Authorized ESG, Load Balancer ADC, WAF, WSG, BMA and WCC inventory
- **Positive fixture** · Benign synthetic timezone change containing non-identifier characters without ticket, not executed
- **Negative fixture** · Benign synthetic change between two valid identifiers with ticket, not executed
- **Edge fixture** · Change record missing old value, not executed
- **Severity / entities** · High if unexplained non-identifier value; entities: appliance, account, source IP

</details>

<a name="sec-10"></a>

## 10. Anomaly-Based Threat Hunting

<details>
<summary>Q301 · Unexpected egress from a Barracuda appliance · Sentinel</summary>

**Objective and scope.** Investigate the appliance egress address before NAT, using the observing firewall's address convention. Use a CEF firewall or equivalent sensor feeding CommonSecurityLog that covers the egress path. Set the address as recorded at that sensor. Confirm the pre- or post-NAT representation with one known session.

**Data and logic.** Compare the current day's destination IP, port and firewall action combinations with the previous fourteen days. Retain permits and denies for separate disposition. [CommonSecurityLog schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/commonsecuritylog)

```kusto
let AssetIP = "replace-with-observed-address";
let WindowEnd = now();
let WindowStart = WindowEnd - 1d;
let Observations = CommonSecurityLog
| where TimeGenerated >= WindowStart - 14d and TimeGenerated < WindowEnd
| where SourceIP == AssetIP and isnotempty(DestinationIP)
| project TimeGenerated, SourceIP, DestinationIP, DestinationPort, DeviceAction, DeviceVendor, DeviceProduct;
let Prior = Observations | where TimeGenerated < WindowStart | distinct DestinationIP, DestinationPort, DeviceAction;
Observations
| where TimeGenerated >= WindowStart
| join kind=leftanti Prior on DestinationIP, DestinationPort, DeviceAction
| order by TimeGenerated desc
```

**Threshold and baseline.** Review each new pair or combination. First confirm that the baseline contains normal events for this asset. Extend it through a representative service cycle when retention allows.

**Triage.** Match destinations to appliance configuration revisions and vendor support sessions. Compare the ESG configuration case separately from privileged execution on other appliance models.

**False positives and coverage.** Failover, service discovery, DNS changes and new approved integrations can introduce destinations. A flow can represent a blocked attempt or a shared proxy. Existing connections, same-host actions and unobserved segments are outside coverage. Firewall records alone cannot prove application success or data transfer.

**ATT&CK.** A match alone does not establish an adversary technique. Apply the evidence conditions in [MITRE ATT&CK Mapping](#sec-13) after corroboration.

</details>

<details>
<summary>Q201 · New sources reaching a scoped listener</summary>

**Objective** · New sources reaching a scoped listener for barracuda administrative listeners separated by appliance family.

**Inputs and scope** · Populate TargetIPs and Ports with the protected listener addresses and their actual destination ports as seen by this CEF sensor.

**Decision and baseline** · Review any source, destination and port combination seen in the most recent day but absent in the preceding 28 days. Compare the returned action values with the firewall’s documented allow and deny semantics.

**Triage** · Trace new clients to authenticated administrative events, configuration restores and approved backup jobs.

**False positives** · A management backup service with a new IP.

**Limitations** · Requires retained traffic on both sides of the comparison. NAT, forward proxies and a change of log source can create or conceal first-seen relationships. Network contact does not establish authentication.

**ATT&CK** · Unassigned for this observation alone.

**Microsoft Sentinel** · [Query file](../detections/library/Microsoft-Sentinel/inbound.kql) · [CommonSecurityLog](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/commonsecuritylog)

```kusto
let TargetIPs = dynamic([]);
let Ports = dynamic([]);
let traffic = CommonSecurityLog
    | where TimeGenerated >= ago(29d)
    | where DestinationIP in (TargetIPs) and DestinationPort in (Ports)
    | where isnotempty(SourceIP);
let baseline = traffic
    | where TimeGenerated < ago(1d)
    | distinct SourceIP, DestinationIP, DestinationPort;
traffic
| where TimeGenerated >= ago(1d)
| summarize FirstSeen=min(TimeGenerated), LastSeen=max(TimeGenerated), Events=count(),
            Actions=make_set(DeviceAction, 12) by SourceIP, DestinationIP, DestinationPort
| join kind=leftanti baseline on SourceIP, DestinationIP, DestinationPort
| order by Events desc
```

</details>

<a name="sec-13"></a>

## 13. MITRE ATT&CK Mapping

The mappings below describe investigation hypotheses or coverage. A matching event needs corroboration before attributing an adversary technique.

| Technique | Name | Tactic | Related hunt |
|---|---|---|---|
| [T1059.004](https://attack.mitre.org/techniques/T1059/004/) | Command and Scripting Interpreter: Unix Shell | Execution | H2 |
| [T1078](https://attack.mitre.org/techniques/T1078/) | Valid Accounts | Stealth, Persistence, Privilege Escalation, Initial Access | H2 |
| [T1190](https://attack.mitre.org/techniques/T1190/) | Exploit Public-Facing Application | Initial Access | H1 |

<a name="sec-14"></a>

## 14. SOC Investigation and Response

1. Confirm asset, model, build and patch ID; confirm admin UI exposure history.
2. Preserve off-box logs and request vendor-assisted evidence collection before changes where feasible.
3. Run H1 (ESG) and H2 (all listed products).
4. Unmatched configuration import, unexplained timezone value or unexpected admin activity → escalate to incident response; treat the appliance as potentially root-compromised.
5. Record per-asset disposition.

Restrict administrative interfaces to trusted internal networks with network access controls [E1][E9]; apply the product patch IDs [E1] (devices several versions behind may need multiple updates, per vendor statement reported in news); verify the patch is reported as applied. For appliances with suspected compromise, follow vendor support guidance on rebuild or replacement, restore configuration only from a verified pre-incident backup, and rotate appliance-stored secrets (§15). Apply only through authorized change control; no live actions were recorded.

After remediation: confirm patch state and admin UI restriction; re-run H1/H2 daily for at least seven days (adjust for retention and risk); monitor for configuration imports, timezone changes and new admin accounts; review use of rotated secrets.

```mermaid
flowchart TD
    node_history["ESG configuration history: historical inventory"] --> node_exposed{"Affected during the review window?"}
    node_exposed -->|Confirmed| node_logs["Correlate service and downstream audit records"]
    node_exposed -->|Uncertain| node_gap["Recover build, routing and retention evidence"]
    node_logs --> node_change{"Unexplained activity corroborated?"}
    node_change -->|Yes| node_ir["Preserve evidence and scope incident response"]
    node_change -->|No| node_verify["Record coverage and verify remediation"]
```

*Figure 2. Evidence and escalation decisions for Barracuda ESG and appliances.*

<a name="sec-15"></a>

## 15. Closure Criteria and References

- [ ] Close per asset only when: patch ID applied and verified; admin UI not reachable from untrusted networks; H1/H2 reviewed with no unexplained findings (or findings resolved through incident response); appliance-stored secrets rotated where compromise was possible; post-remediation monitoring period complete; residual risk accepted by the owner. No local closure asserted.

<details>
<summary>Previous publication checks · 29 November 2026</summary>

Related identifiers checked in the original edition:

| Cited identifier | Primary record | CISA KEV addition | CISA due date |
|---|---|---|---|
| CVE-2023-2868 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2023/2xxx/CVE-2023-2868.json) | 2023-05-26 | 2023-06-16 |
| CVE-2023-7102 | [Published](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2023/7xxx/CVE-2023-7102.json) | Absent from snapshot | — |

The 29 November edition contained no KQL exports.

</details>

### References and evidence registers

[trust.barracuda.com](https://trust.barracuda.com/security/pre-authentication-authorization-bypass-command-injection) · [CVE-2026-116606](https://www.cve.org/CVERecord?id=CVE-2026-116606) · [CVE-2026-111560](https://www.cve.org/CVERecord?id=CVE-2026-111560)

<details>
<summary>Source register</summary>

- E1: https://trust.barracuda.com/security/pre-authentication-authorization-bypass-command-injection

- E2: https://www.cyber.gc.ca/en/alerts-advisories/barracuda-networks-security-advisory-av26-1112

- E5: https://nvd.nist.gov/vuln/detail/CVE-2026-116606

- E6: https://nvd.nist.gov/vuln/detail/CVE-2026-111560

- E7: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json

- E8: https://api.first.org/data/v1/epss?cve=CVE-2026-116606,CVE-2026-111560

- E9: https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-162/

- E10: https://www.securityweek.com/recently-patched-barracuda-vulnerabilities-exploited-in-attacks/

- CISA BOD 26-04 forensic triage guidance (cited in KEV notes [E7]): https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk

</details>

<details>
<summary>Evidence register</summary>

| ID | Finding and limitations | Source date | Reference |
|---|---|---|---|
| E1 | Vendor advisory (published 2026-11-02; banners updated 2026-11-05 and 2026-11-09): CVE-2026-116606 pre-authentication authorization bypass, ESG only, vendor CVSS 9.3, 'No (Administrative UI Access Required)'; CVE-2026-111560 command injection, ESG/ADC/BMA/WCC/WAF/WSG, vendor CVSS 8.6, administrative access required; patch IDs per product; exploitation 'observed affecting a small number of organizations' (2026-11-09 banner); restrict administrative interfaces to trusted internal networks. [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://trust.barracuda.com/security/pre-authentication-authorization-bypass-command-injection) |
| E2 | Canadian Centre for Cyber Security AV26-1112 (2026-11-02, updated 2026-11-10): lists versions with 'Prior to' wording; Update 1 open-source reporting of in-the-wild exploitation of CVE-2026-116606; Update 2 CISA KEV addition of both CVEs on 2026-11-10. [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://www.cyber.gc.ca/en/alerts-advisories/barracuda-networks-security-advisory-av26-1112) |
| E5 | NVD (observed 2026-11-28 UTC; lastModified 2026-11-16, Analyzed): NVD CVSS 3.1 9.8 AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H; CNA CVSS 4.0 9.3; CWE-288; CPE ESG 300-900 firmware versionEndExcluding 9.4.0.030. [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://nvd.nist.gov/vuln/detail/CVE-2026-116606) |
| E6 | NVD (observed 2026-11-28 UTC; lastModified 2026-11-12, Analyzed): NVD CVSS 3.1 7.2 AV:N/AC:L/PR:H/UI:N/S:U/C:H/I:H/A:H; CNA CVSS 4.0 8.6; CWE-78; CPE versionEndExcluding ESG 9.4.0.029, WAF 12.3.1.002, WSG 15.0.0.009, ADC 6.4, BMA 5.5.4.002; WCC not in NVD configuration. [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://nvd.nist.gov/vuln/detail/CVE-2026-111560) |
| E7 | CISA KEV JSON feed catalogVersion 2026.11.27 (observed 2026-11-28 UTC): both CVEs dateAdded 2026-11-10, dueDate 2026-11-13, knownRansomwareCampaignUse Unknown, forensicTriage Yes; CVE-2026-116606 CWE-288, CVE-2026-111560 CWE-78; 'can be chained'. [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) |
| E8 | FIRST EPSS API (observed 2026-11-28 UTC), score date 2026-11-27: CVE-2026-116606 0.13801 (percentile 0.97184); CVE-2026-111560 0.10795 (percentile 0.96573). [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://api.first.org/data/v1/epss?cve=CVE-2026-116606,CVE-2026-111560) |
| E9 | CSA Singapore AL-2026-162 (2026-11-16, last updated 2026-11-27): reported active exploitation; states a proof-of-concept is publicly available (not retrieved or examined here); quotes CVSS v3.1 9.8 and 7.2 (matching NVD). [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-162/) |
| E10 | SecurityWeek 2026-11-11 (secondary): reports a third party (Previdian) observed 17 attempts targeting CVE-2026-116606 from 15 IP addresses in three countries, 2026-11-09 to 2026-11-11; no addresses published in the article; no actor attribution. [Historical rev 2 claim; not independently recertified in this migration.] | See dated original claim; no new date inferred | [Source](https://www.securityweek.com/recently-patched-barracuda-vulnerabilities-exploited-in-attacks/) |

</details>

[Publication record and source revision](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/publications/2026-11-29/reports/barracuda-nov-2026.md) · [Detailed platform assessment](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/barracuda-nov-2026/coverage-assessment.json) · [Source evidence](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/barracuda-nov-2026/source-evidence.csv) · [Recorded hunt checks](https://github.com/intomonx/CTI-TH/blob/3fc45d362a254448a102dc375eaadfb9bdb40be4/validation/barracuda-nov-2026/hunt-validation.json)

### Validation and remaining gaps · 1 December 2026

The report's Mermaid flowcharts passed offline syntax checks. Q301 uses documented Sentinel fields and received an offline logic and schema review. Live query execution, tenant-specific parser output, event retention and case outcomes remain unverified. The CVE and CISA records above were checked for this edition. Older publication checks below apply to their dated editions.

### Earlier publication checks · 30 November 2026

All 1 KQL blocks passed offline syntax parsing. All 2 Mermaid figures rendered in the offline browser check. The reference check retrieved 15 of 20 distinct external URLs. Retrieval confirms access only. Attribution, affected local assets and the outcome of any activity depend on the evidence stated above. No query was run in a live tenant. Offline schema analysis used documented table columns.

<details>
<summary>References without a confirmed fresh retrieval</summary>

- https://api.first.org/data/v1/epss?cve=CVE-2026-116606,CVE-2026-111560
- https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk
- https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
- https://www.cve.org/CVERecord?id=CVE-2026-111560
- https://www.cve.org/CVERecord?id=CVE-2026-116606

</details>
