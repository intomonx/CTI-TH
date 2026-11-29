# All-report remediation — current baseline

> [!NOTE]
> Historical checkpoint (28 Nov 2026, 27 reports). Counts and blockers here are out of date. Current status: [report inventory](report-inventory.json), [verification state](../state/verification.json) and the [29 Nov repair record](repair-2026-11-29.md).

Census commit: `8a12793a0dfdfa4311929e4a6777c20c375a9d2b`. Registry: 27 reports. Verification queue: 27 report IDs. Current registry classifications: 14 PARTIAL, 10 PROVISIONAL, 3 INTELLIGENCE REVIEWED. These are inherited labels, not independent v4 PASS certifications.

- Priority 1: repair the ten incompatible canonical JSON record shapes with lossless mapping and exact regeneration, one pilot before expansion; resolve cross-artifact/schema discrepancies. Draft path helper unit tests (3) passed locally on benign fixtures, full integration NOT EXECUTED.
- Priority 2: reverify corrected Barracuda revision separately; resolve exact version boundaries, source/IOC reconciliation and scenario-specific hunts. Preserve the previous verifier finding and revision history.
- Priority 3: reconcile ten legacy provisional placements with non-destructive migration, only after draft floor and link/hash/registry QA pass. Repair remaining 14 partial records and re-evaluate three previously reviewed reports. Prioritize risk and rotate; record evidence per gate and revision.
- No report content or status changed in this update. No KQL parser, synthetic, tenant or Mermaid validation ran. No approval was created. A true PASS count requires independent evidence against the exact current revision and all applicable gates.

Use [verification queue](../state/verification.json) and [existing quality ledger](Report-Quality-Ledger.md) for per-report status. Do not copy old PASS claims into new revisions. See [prior blockers](v4-publication-blockers.md).
