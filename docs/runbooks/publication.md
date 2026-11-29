# CTI-TH publisher/verifier operational handoff

Master policy [v4.6](../../templates/CTI-TH-Master-Policy.md), blob `78256d551f1f47aa5abcb390de9f786fd8143bf9`, §§0.3–0.4 controls tier-specific release. No-cost restrictions, distinct roles, atomic writes and truthful evidence remain mandatory.

## Workflow

AUTHORING → INTELLIGENCE_REVIEW_READY → REVIEW_APPROVED → PUBLISHED (Intelligence Reviewed). Separately: TEST_PENDING → DETECTION_REVIEW_READY → DETECTION_VALIDATED → ENVIRONMENT_VALIDATED → PRODUCTION_READY as evidence permits. Use existing queue statuses AUTHORING, TEST_PENDING, REVIEW_READY, REVIEW_APPROVED, PUBLISHED with a `target_tier` and specific blockers to preserve compatibility. A review-ready Intelligence Reviewed candidate requires complete independent-reviewable content, design, companion artifacts and explicit unexecuted-test limitations, not execution of unavailable KQL. Prepare exact final destination bytes and artifact paths before review. A revision-specific approval must reference those exact bytes and reviewed commit. No author self-approval, stale approvals, duplicate drafts or false test claims.

## Durable records

Maintain [queue](../../state/review-queue.json), [approvals](../../state/approvals.json), [registry](../../state/report-registry.json), [inventory](../../validation/report-inventory.json), [verification](../../state/verification.json), [frozen baseline](../../validation/detection-remediation-baseline.json), [candidates](../../state/candidates.json). Store `review_tier` in verification and `tier` in approval; preserve historical assessments, exact revision hash, independent review date, five gate decisions, evidence paths and all unexecuted tests. Reconcile current head before atomic non-force writes and read back all changes. Prioritize confirmed source errors, then complete candidate designs, then independent review. Existing open detection gaps remain tracked after intelligence release.

## Attempt-first optional components

Try each applicable check with available authorized no-cost tools, then try a reasonable alternative when feasible. Record actual check_attempts (check, status, attempted_at_utc, method, result; blocker and next_action for PARTIAL/NOT EXECUTED) in the current revision verification record. Unavailable parser, runtime schema/ingestion, fixtures, native collection, renderer, local QA and environment exercises may be deferred for Intelligence Reviewed after attempt and independent review. Do not retry the same unchanged blocker indefinitely; proceed with source, design, artifacts and other checks. Capability/authorization checks are sufficient attempts for prohibited or inaccessible tools. Never make a material factual error, safety, source integrity or independent approval optional. See policy §0.4. Use `--release-report-id REPORT_ID` for scoped Intelligence Reviewed release metadata and `--report-id REPORT_ID` for strict detection closure.

## No-cost checks

Run `python3 tools/check_repository.py` if available. The incremental coverage checker allows independently approved Intelligence Reviewed new IDs with complete structural/design metadata; `--report-id REPORT_ID` and `--require-backlog-clear` remain strict detection closure checks and must fail while relevant runtime evidence is missing. A metadata check never substitutes for genuine review or engine execution. No GitHub Actions, Kusto emulator, paid services, Azure provisioning, production telemetry or live probing. Record unavailable tests as NOT EXECUTED. Actual benign native decision fixtures may be run without representing them as KQL or complete native collection validation.

## Reporting

Count two genuinely new, independently approved Intelligence Reviewed or higher reports per publisher run as target and ceiling. Existing draft promotions and remediation do not count. Show tier, exact evidence, actual tests, read-back, open coverage and detection-validation backlog separately. No automatic promotion of pending reports. No quota padding. Keep existing schedules and enable/disable state unchanged.
