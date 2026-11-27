# APIM management plane and downstream secret access — SOC investigation playbook

[Report](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md) · [Candidate scenario matrix](../validation/azure-apim-classic-mzk9-gh0/scenario-coverage.csv) · [Query inventory](../validation/azure-apim-classic-mzk9-gh0/README.md)

**Review status: PARTIAL.** This playbook organizes existing report procedures; validate actual product scope, sources and owner-specific response before operational use. Confirm APIM Classic scope and provider advisory; administrative and credential activity are investigation leads.

| Triage scenario | Evidence and decision | Candidate query IDs |
|---|---|---|
| Unexpected management-plane activity | Review actual control-plane audit, caller and asset scope. | Q001; Q005; Q006 |
| Potential exposed secret access or change | Validate affected resource and approved secret access, preserve event identifiers. | Q007; Q008 |
| Potential use of downstream service identity or key | Review role, vault and API owner evidence; do not infer compromise from access alone. | Q009; Q010; Q011 |

1. Confirm in-scope running build, historic reachability and owner ([report §07](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-07)).
2. Validate indicator class, date, actual event outcome and independent native evidence ([§10](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-10), [§11](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-11), [§16](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-16)). Preserve read-only evidence with UTC, hashes and chain of custody; restrict confidential data.
3. Escalate credible unauthorized privileged activity, integrity loss or safety impact to incident lead and relevant service owner. Distinguish anomaly, attempt, and confirmed compromise ([§18](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-18)).
4. Coordinate vendor-supported containment, patching, credential/trust recovery and rollback with business owners ([§19](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-19)). Do not execute tests or changes from this public playbook.
5. Review recurrence, trusted state, downstream dependencies and owner-accepted measurable closure ([§20](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-20), [§22](../reports/Azure_APIM_Classic_MZK9-GH0_25%20NOV%202026.md#v2-22)). No operational or synthetic validation executed.
