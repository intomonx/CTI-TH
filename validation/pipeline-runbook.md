# CTI-TH publisher/verifier operational handoff

This operational runbook does not modify or supersede [master policy v4.3](../templates/CTI-TH-Master-Policy.md), particularly §0.1. The policy remains pinned to blob `be07b987ee6db69929e804b56fee2021a452c9fb`. No partial work, syntax-only check, or task completion is publication approval.

## Durable state

- [Review queue](../state/review-queue.json): publisher registers branch, report ID, exact checkpoint commit/path/blob, status, blockers, next actor and next action after verified read-back. Update the existing item rather than creating duplicate branches. If a report has not yet been registered on main, the queue can contain its candidate ID; the registry must not be updated prematurely.
- [Approvals](../state/approvals.json): initially empty, not an approval. Each genuine approval entry contains report_id, approved_revision_hash (actual report Git blob), reviewed_commit_sha, approver, approver_note, approved_at_utc, and evidence_paths; the verifier must inspect the exact revision, actual test provenance and all five gates. Keep prior approvals as history. Stale approvals do not carry over.
- [Inventory](../validation/report-inventory.json), [registry](../state/report-registry.json), [verification ledger](../state/verification.json) and frozen [baseline](../validation/detection-remediation-baseline.json): main is authoritative for registered reports; use compact counts and per-ID records instead of dumping these large files into chat.
- [Candidate queue](../state/candidates.json): discovery and dedup; separate from publication/approval state.

## State transitions

AUTHORING → TEST_PENDING → REVIEW_READY → REVIEW_APPROVED → PUBLISHED (or REMEDIATED for an existing report). A failure returns to AUTHORING or TEST_PENDING with the actual blocker. REVIEW_READY requires complete source/coverage/companion artifacts and real revision-bound parser/schema/fixture evidence, not an unfinished note. Verifier may independently inspect incomplete work but must not approve it. Only publisher publishes a passing new report ID; existing legacy reports remain explicitly open until strict closure. Preserve distinct roles. Read fresh branch/head and file blob before updating; if changed, re-read/reconcile without force. Update shared state with atomic non-force commits, verify read-back. Do not mistake staggering two schedules for a mutual-exclusion guarantee.

## Execution evidence

GitHub Actions [structural checks](../.github/workflows/cti-structural-qa.yml) run original repository QA, including incremental coverage. Retrieve the run for the exact commit/PR and actual logs, not an older green badge. Run `python3 tools/check_detection_coverage.py --require-backlog-clear` separately; it must fail until the backlog closes. Never suppress failures or interpret a passing incremental check as complete verification. Last inspected historical Actions run 46096342972 failed on nine missing report_id fields; those fields now exist in main but fresh full CI is needed to confirm the repair.

KQL syntax, semantic schema analysis, benign fixture execution, independent review and tenant validation are distinct checks. Microsoft's [Kusto.Language parser](https://learn.microsoft.com/en-us/kusto/api/netfx/kusto-language-parse-queries) can provide syntax and, with actual schema symbols, semantic diagnostics; [Kusto emulator](https://learn.microsoft.com/en-us/azure/data-explorer/kusto-emulator-overview) is an option for isolated synthetic execution, subject to engine/platform differences and license. Neither is proof of Sentinel/Defender ingestion or tenant behavior. Test only benign synthetic data in a controlled, authorized environment; record actual engine/version, fixture, expected/actual, exact report and query blob, run link, outcome. No live probing or deployment. When unavailable, record NOT EXECUTED and continue bounded research and design off main.

## Progress reporting

Distinguish invocation accepted, run completed, checkpoint staged, candidate test passed, independent approval and main publication. Count only actual independently confirmed new reports on main toward 2/2 (maximum two per run); show existing remediation separately. Do not retry an unchanged blocker without attempting a different bounded action. A report checkpoint is not a report repair. Do not promise throughput or claim 100% coverage without evidence.
