# KQL syntax pilot — pending CI execution and independent review

Microsoft.Azure.Kusto.Language 12.4.1, pinned explicitly. See [package](https://www.nuget.org/packages/Microsoft.Azure.Kusto.Language/12.4.1) and [Microsoft parsing documentation](https://learn.microsoft.com/en-us/kusto/api/netfx/kusto-language-parse-queries).

Use .NET 8 SDK. The parser reads exported KQL files as text, emits per-file SHA-256 and syntax diagnostics, and exits nonzero on an empty inventory, build problem, or syntax error. The smoke test checks a benign valid and invalid expression. This is a pilot, not a schema analyzer or query execution engine. No service access, tenant telemetry, credentials or live commands.

CI logs provide syntax-only evidence bound to the checkout and exact query bytes. Do not convert them into full report gate PASS. Report-specific manifest links, semantic checks using documented schema symbols, benign positive/negative/edge execution, renderer checks and independent review remain necessary. For an isolated execution option, evaluate the Microsoft Kusto emulator with explicit authorization, license compliance and synthetic data only. Do not accept licenses or create Azure resources automatically.

The pre-existing structural workflow and strict backlog checker are not relaxed or replaced. The strict backlog checker remains nonzero until all unresolved reports are fully verified. Merge only after actual CI and independent code review.
