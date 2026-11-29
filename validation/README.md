# Report validation

Use the report ID to find its validation directory. The manifest identifies the report revision and exported queries. The scenario assessment maps each scenario to Microsoft Sentinel and Defender XDR. The source register, per-hunt results and evidence files document what was checked.

| Question | Record |
|---|---|
| Which report and revision are current? | [Inventory](report-inventory.json) |
| Which checks ran? | [Check results](check-results.json) · [Verification ledger](../state/verification.json) |
| Has a person approved this exact revision? | [Approval register](../state/approvals.json) |
| What still needs work? | [Maintainer guide](../tools/README.md) · [Detection remediation](detection-remediation.md) |
| What changed during past reviews? | [Dated audits](../docs/README.md#dated-audits) · [Quality ledger](Report-Quality-Ledger.md) · [Repair record](repair-2026-11-29.md) · [Original extraction evidence](extraction-integrity.json) |

A passing parser or schema check establishes a property of the query. Fixture results and authorized environment tests provide separate evidence of detection behavior. The release requirements are in the [master policy](../templates/CTI-TH-Master-Policy.md).
