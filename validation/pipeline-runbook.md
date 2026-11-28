# CTI-TH publisher/verifier operational handoff

This operational runbook does not modify or supersede [master policy v4.4](../templates/CTI-TH-Master-Policy.md), particularly §0.1. The policy remains pinned to blob `c2c99893427f3208c342b7214fbacd333132562c`. No partial work, syntax-only check, or task completion is publication approval.

## Durable state

- [Review queue](../state/review-queue.json): publisher registers branch, report ID, exact checkpoint commit/path/blob, status, blockers, next actor and next action after verified read-back. Update the existing item rather than creating duplicate branches. If a report has not yet been registered on main, the queue can contain its candidate ID; the registry must not be updated prematurely.
- [Approvals](../state/approvals.json): initially empty, not an approval. Each genuine approval entry contains report_id, approved_revision_hash (actual report Git blob), reviewed_commit_sha, approver, approver_note, approved_at_utc, and evidence_paths; the verifier must inspect the exact revision, actual test provenance and all five gates. Keep prior approvals as history. Stale approvals do not carry over.
- [Inventory](../validation/report-inventory.json), [registry](../state/report-registry.json), [verification ledger](../state/verification.json) and frozen [baseline](../validation/detection-remediation-baseline.json): main is authoritative for registered reports; use compact counts and per-ID records instead of dumping these large files into chat.
- [Candidate queue](../state/candidates.json): discovery and dedup; separate from publication/approval state.

## State transitions

AUTHORING → TEST_PENDING → REVIEW_READY → REVIEW_APPROVED → PUBLISHED (or REMEDIATED for an existing report). A failure returns to AUTHORING or TEST_PENDING with the actual blocker. REVIEW_READY requires complete source/coverage/companion artifacts and real revision-bound parser/schema/fixture evidence, not an unfinished note. Verifier may independently inspect incomplete work but must not approve it. Only publisher publishes a passing new report ID; existing legacy reports remain explicitly open until strict closure. Preserve distinct roles. Read fresh branch/head and file blob before updating; if changed, re-read/reconcile without force. Update shared state with atomic non-force commits, verify read-back. Do not mistake staggering two schedules for a mutual-exclusion guarantee.

## Execution evidence — no-cost mode

GitHub Actions and the isolated Kusto emulator are disabled as prerequisites under v4.4 §0.2. Do not trigger either, ask for setup, or incur charges. Historical workflow is retained in Git history. Run `python3 tools/check_repository.py` and `python3 tools/check_detection_coverage.py --require-backlog-clear` using an authorized available no-cost local runtime; report exact exit codes. Keep strict closure open while backlog remains. Use scoped connector read-back, exact export comparison, documented schema review and source corroboration when full execution is unavailable. Separate syntax/semantic analysis, fixture execution, independent review and tenant validation. No substitute tests or unexecuted checks may be called PASS. Existing staged parser and fixture harness artifacts are retained for traceability but neither GitHub Actions nor emulator execution is requested. Continue authoring and independent evidence review off main even when required runtime evidence is missing. Full-verification release requirements remain unchanged. No report certification from static checks alone.

## Per-report promotion readiness (no-cost triage)

Use `python3 tools/check_detection_coverage.py --report-id REPORT_ID` (repeat the flag for a bounded batch) to isolate the existing strict evidence/coverage checks for registered report revisions. Unknown IDs, open findings, incomplete evidence and pending independent review fail closed. This mode is diagnostic only: it does not certify the repository, substitute for the global `--require-backlog-clear` run, certify execution, or override the master's release requirements. A scoped zero exit is not approval; independently verify sources and evidence, current revision and matching approval in the ledger before promotion. No unrelated legacy finding should prevent identifying a report's own remaining blockers.

When an execution environment is unavailable, carry out bounded source, documentation and scenario remediation and record exact unresolved checks in the queue. Prefer actual benign native-procedure fixtures where applicable, without claiming KQL non-applicability merely to avoid a missing engine. Do not manufacture parser/schema/fixture evidence or treat a manual simulation as execution of an actual query. Preserve the global closure status separately.

## Progress reporting

Distinguish invocation accepted, run completed, checkpoint staged, candidate test passed, independent approval and main publication. Count only actual independently confirmed new reports on main toward 2/2 (maximum two per run); show existing remediation separately. Do not retry an unchanged blocker without attempting a different bounded action. A report checkpoint is not a report repair. Do not promise throughput or claim 100% coverage without evidence.
