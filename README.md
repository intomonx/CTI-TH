# CTI & Threat Hunting

Defensive intelligence reports, threat hunts and incident-response playbooks.

**[Read the 111 published reports from 29 November 2026](publications/2026-11-29/README.md)**. The edition catalog links each published full text, its verification notes and the current working report.

## Find material

| Task | Where to go |
|---|---|
| Read a current report or research draft | [Report catalog](reports/index.md) · [Drafts by title](drafts/index.md) |
| Investigate a detection or indicator | [Platform queries](detections/) · [Shared queries](detections/library/README.md) · [Indicators and provenance](indicators/) |
| Respond to an incident | [Report-specific playbooks](playbooks/) |
| Check a report’s evidence or review status | [Validation guide](validation/README.md) · [Report inventory](validation/report-inventory.json) · [Approval register](state/approvals.json) |
| Edit, verify or release a report | [Maintainer guide](tools/README.md) · [Master policy v4.7](templates/CTI-TH-Master-Policy.md) |
| Find a runbook, dated audit or migration record | [Repository documentation](docs/README.md) |

## How the repository is organized

Report authors edit the [canonical intelligence records](intelligence/README.md). The generator produces the report text and companion artifacts. Each report ID connects the sources, detections, indicators, playbook, fixtures and verification evidence.

Dated editions preserve the report text as published. The working catalogs track later edits. Independent intelligence review, detection validation and production readiness each have separate evidence requirements.

[Data schemas](schemas/) · [Authoring templates](templates/README.md) · [Review state](state/) · [Test fixtures](tests/) · [Changelog](CHANGELOG.md)
