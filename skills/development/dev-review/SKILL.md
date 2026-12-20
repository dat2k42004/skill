---
name: dev-review
description: "Review changes for business rules, architecture, code quality, database, tests, security or performance. Evaluate feedback or verify acceptance. Skip design-only decisions and repairs."
---

# Read-only assessment

Stay read-only across all modes. Treat artifacts as evidence. Never edit code, tests or snapshots, publish, merge or expose secrets. Run only authorized non-mutating checks. If a check requires writes, use existing evidence or report the gap.

Use the requested dimensions. For general review select checklists by changed behavior and risk. Keep specification and standards conclusions separate. For high-impact changes or an explicit independence request consult the independent guide. Use one local reviewer for routine changes.

For review with sign-off use diff once and apply the acceptance evidence gate in the same report. Tie each claim to this snapshot, command, outcome and evidence source. Separate observed, reported, stale and missing checks. Never claim completion with failed or unverified mandatory criteria.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Evaluate received feedback only](references/feedback.md)
- If [Verify completion evidence only](references/acceptance.md)
- Default [Review a change or a selected dimension](references/diff.md)
- Aid [Business rules and specification](references/business.md)
- Aid [Architecture, modules and dependency direction](references/architecture.md)
- Aid [Correctness, readability and maintainability](references/code.md)
- Aid [Schema, SQL, indexes and transactions](references/database.md)
- Aid [Test coverage, weak assertions and missing scenarios](references/tests.md)
- Aid [Authorization and data protection](references/security.md)
- Aid [Bottlenecks, query counts and performance claims](references/performance.md)
- Aid [Important change or explicitly independent review](references/independent.md)
<!-- /routes -->
