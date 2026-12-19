---
name: dev-testing
description: "Design or run tests and own test-first changes and regressions. Skip static edits and standalone defect diagnosis."
---

# Own one test cycle

For test design or writing tests only, use strategy and leave production code untouched. For a coding cycle, reuse the reproducer, run the same case at Red and Green and preserve existing code. Treat an unexpected pass as a reason to inspect the assertion. Include relevant boundary, failure, permission and integrity cases. For authorized edits run project-required checks and report actual results, skips and blockers. Never weaken assertions.

For changed permissions include cross-role and cross-tenant denial with unchanged state. Check compatibility and retry behavior when relevant.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If Only run existing tests and report results — Run only the requested checks. Read the full output and report the command, exit status, failures and skips. Make no edits and stop.
- If [Design cases or write tests only](references/strategy.md)
- Default [Test-first coding or regression fix](references/cycle.md)
- Aid [Unknown commands](references/runner.md)
- Aid [Weak assertions or mock fidelity](references/quality.md)
- Aid [JS or TS test example needed](references/patterns.md)
<!-- /routes -->
