# PolinRider developer and CI supply-chain exposure — SOC investigation playbook

[Report](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md) · [Candidate scenario matrix](../validation/polinrider-supply-chain/scenario-coverage.csv) · [Query inventory](../validation/polinrider-supply-chain/README.md)

**Review status: PARTIAL.** This playbook organizes existing report procedures; validate actual product scope, sources and owner-specific response before operational use. Differentiate source-observed artifacts from shared service context and local execution.

| Triage scenario | Evidence and decision | Candidate query IDs |
|---|---|---|
| Potential poisoned repository or runtime exposure | Review Git object provenance, before/after revisions and authenticated actor. | Q001; Q005; Q006 |
| Campaign network, loader or runtime behavior | Correlate time-bounded indicators and process lineage, no sample execution. | Q002; Q003; Q004; Q007; Q017 |
| Potential credential or privilege misuse | Review developer and CI identities and privileged access. | Q008; Q009; Q010; Q011; Q012 |
| Potential downstream cloud access or recurrence | Correlate cloud owners, release artifacts and trusted recovery. | Q013; Q014; Q015; Q016 |

1. Confirm in-scope running build, historic reachability and owner ([report §07](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-07)).
2. Validate indicator class, date, actual event outcome and independent native evidence ([§10](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-10), [§11](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-11), [§16](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-16)). Preserve read-only evidence with UTC, hashes and chain of custody; restrict confidential data.
3. Escalate credible unauthorized privileged activity, integrity loss or safety impact to incident lead and relevant service owner. Distinguish anomaly, attempt, and confirmed compromise ([§18](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-18)).
4. Coordinate vendor-supported containment, patching, credential/trust recovery and rollback with business owners ([§19](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-19)). Do not execute tests or changes from this public playbook.
5. Review recurrence, trusted state, downstream dependencies and owner-accepted measurable closure ([§20](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-20), [§22](../reports/PolinRider_Supply-Chain_27%20NOV%202026.md#v2-22)). No operational or synthetic validation executed.
