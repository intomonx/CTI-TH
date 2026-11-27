# Publication quality gate

Complete independently before release. Values: PASS, FAIL, PARTIAL, NOT EXECUTED, NOT APPLICABLE. A missing check never passes automatically. Critical unsupported claims, contradictions, incomplete public IOC reconciliation, missing attribution, unaccounted scenarios, secret/restricted content or unsafe details block publication.

| Gate | Checks | Status | Evidence / blocker |
|---|---|---|---|
| Intelligence | Primary sources; claim/Evidence ID; conflicts; exploitation vs compromise; metrics and versions; IOC reconciliation | NOT EXECUTED | Template |
| Detection | Scenario coverage; product-specific hunts; native/identity/downstream; FP/FN | NOT EXECUTED | Template |
| Validation | Official schemas; parser; fixtures; edge cases; maturity; readiness | NOT EXECUTED | Template |
| Documentation | 24 sections; canonical reports/ path; no root-level report; synchronized references and source hashes; direct navigation; IOC register; references; history; artifacts | NOT EXECUTED | Template |
| Operational | SOC actions; safe response; continuity; monitoring; closure | NOT EXECUTED | Template |

## Publication status

- RESEARCH DRAFT: critical evidence or completeness unresolved; not a completed report on main.
- INTELLIGENCE REVIEWED: evidence, scenario, documentation and operational requirements met; unexecuted detection tests explicitly disclosed.
- DETECTION VALIDATED: applicable parser, schema and synthetic tests passed.
- ENVIRONMENT VALIDATED: authorized environment testing passed.
- PRODUCTION READY: intended environment deployment requirements independently evidenced.

Per-hunt V0 conceptual, V1 manual, V2 parser plus schema, V3 executed synthetic, V4 authorized backtest, V5 independently verified deployment. No automatic level promotion. Record tool, timestamp, input, expected and actual evidence. Structural QA is not intelligence validation. Quality outranks quantity.
