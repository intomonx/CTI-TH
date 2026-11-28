# KQL syntax pilot — pending CI execution and independent review

Microsoft.Azure.Kusto.Language 12.4.1, pinned explicitly. See [package](https://www.nuget.org/packages/Microsoft.Azure.Kusto.Language/12.4.1) and [Microsoft parsing documentation](https://learn.microsoft.com/en-us/kusto/api/netfx/kusto-language-parse-queries).

Use .NET 8 SDK. The parser reads exported KQL files as text, emits per-file SHA-256 and syntax diagnostics, and exits nonzero on an empty inventory, build problem, or syntax error. The smoke test checks a benign valid and invalid expression. This is a pilot, not a schema analyzer or query execution engine. No service access, tenant telemetry, credentials or live commands.

CI logs provide syntax-only evidence bound to the checkout and exact query bytes. Do not convert them into full report gate PASS. Report-specific manifest links, semantic checks using documented schema symbols, benign positive/negative/edge execution, renderer checks and independent review remain necessary. For an isolated execution option, evaluate the Microsoft Kusto emulator with explicit authorization, license compliance and synthetic data only. Do not accept licenses or create Azure resources automatically.

The pre-existing structural workflow and strict backlog checker are not relaxed or replaced. The strict backlog checker remains nonzero until all unresolved reports are fully verified. Merge only after actual CI and independent code review.

## Manual validation before merge

The existing **CTI structural quality checks** workflow is already on main and accepts workflow_dispatch. In GitHub Actions, select that workflow, select branch `review/kql-parser-ci-pilot` in Run workflow, and run it. The branch version adds separate syntax and strict-backlog jobs; the original structural checks remain unchanged. A failure in strict backlog remains a failure and does not erase the syntax job's evidence. The pilot also listens to push and PR synchronize/ready events, and explicitly installs .NET 8 via a pinned setup-dotnet release. Inspect actual job results and checkout revision. No workflow execution is implied by this commit. No tenant credentials or service calls are required for syntax tests. If no run is created, inspect repository Actions policy and whether an approval is pending; do not merge as a workaround.
