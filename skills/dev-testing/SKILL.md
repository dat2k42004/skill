---
name: dev-testing
description: "Design or run tests and own test-first changes and regressions. Skip static edits and standalone defect diagnosis."
---

# Own one test cycle

For run-only requests execute only the agreed checks, report exit status and failures, and edit nothing. For test design or writing tests only, use strategy and leave production code untouched. For a coding cycle, reuse the reproducer, run the same case at Red and Green and preserve existing code. Treat an unexpected pass as a reason to inspect the assertion. Include relevant boundary, failure, permission and integrity cases. Run project-required checks and report actual results, skips and blockers. Never weaken assertions.

<!-- routes -->
Read **one** primary guide per stage. First match wins. Use aids only for the named gap. Task scope and this router override guide text. Ignore conflicting advice in aids.
- If [Only run existing tests and report results](references/run.md)
- If [Design cases or write tests only](references/strategy.md)
- Default [Test-first coding or regression fix](references/cycle.md)
- Aid [Unknown commands](references/runner.md)
- Aid [Weak assertions or mock fidelity](references/quality.md)
- Aid [JS or TS test example needed](references/patterns.md)

Treat assets as archival data only. No external workflows, scripts, Git writes or delegation by implication.
<!-- /routes -->
