# Barracuda — SOC investigation and recovery (generated from report rev 3)

Provisional; no local actions performed. Native V0 procedures; not deployment-ready.

## 18. SOC triage and investigation playbook

1. Confirm asset, model, build and patch ID; confirm admin UI exposure history.
2. Preserve off-box logs and request vendor-assisted evidence collection before changes where feasible.
3. Run H1 (ESG) and H2 (all listed products).
4. Unmatched configuration import, unexplained timezone value or unexpected admin activity → escalate to incident response; treat the appliance as potentially root-compromised.
5. Record per-asset disposition.

## 19. Containment, remediation and recovery

Restrict administrative interfaces to trusted internal networks with network access controls [E1][E9]; apply the product patch IDs [E1] (devices several versions behind may need multiple updates, per vendor statement reported in news); verify the patch is reported as applied. For appliances with suspected compromise, follow vendor support guidance on rebuild or replacement, restore configuration only from a verified pre-incident backup, and rotate appliance-stored secrets (§15). Apply only through authorized change control; no live actions performed by this task.

## 20. Post-remediation threat hunting

After remediation: confirm patch state and admin UI restriction; re-run H1/H2 daily for at least seven days (adjust for retention and risk); monitor for configuration imports, timezone changes and new admin accounts; review use of rotated secrets.

## 21. Detection testing and validation

Hunt maturity: H1 V0, H2 V0. Parser, schema, synthetic, backtest and Mermaid rendering NOT EXECUTED for this revision. No KQL exists to parse.

Gate status, rev 3 (publisher structural repair; independent verification pending): Intelligence PARTIAL (vendor fixed builds and NVD WAF/WSG boundaries unresolved); Detection PARTIAL (native V0 only; no verified log schema); Validation NOT EXECUTED; Documentation PARTIAL (companion artifacts generated; full integration and source reconciliation pending); Operational PARTIAL. Historical rev 2 review reports a Mermaid render PASS, while the rev 2 report says NOT EXECUTED. This discrepancy is not resolved here; rev 3 rendering was not executed.

Blockers: no environment or appliance log samples; vendor patch notes for fixed build numbers not retrieved; CISA web pages returned errors to the fetcher (KEV checked via the official JSON feed instead).

## 22. Incident closure criteria

Close per asset only when: patch ID applied and verified; admin UI not reachable from untrusted networks; H1/H2 reviewed with no unexplained findings (or findings resolved through incident response); appliance-stored secrets rotated where compromise was possible; post-remediation monitoring period complete; residual risk accepted by the owner. No local closure asserted.

