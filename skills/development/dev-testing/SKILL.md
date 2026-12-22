---
name: dev-testing
description: "Derive tests from requirements, audit coverage and assertions, write or run tests, or drive test-first changes and regression fixes. Skip standalone diagnosis and general code review."
---

# Own one test cycle

Only cycle owns Red–Green–Refactor, once per changed behavior and only for authorized production changes. Reuse the caller's case, reproducer and current phase. Aids and checklists refine that case. Never start a separate loop per source, layer or tool. Preserve existing work.

For design only return cases without edits or execution. For tests only leave production untouched, even on failure. With unclear scope use strategy. During a change observe the intended failure before editing production, then rerun the same case. Investigate unexpected passes and setup errors. Never manufacture a failure or weaken assertions.

Use approved rules, isolated fixtures and existing tools. Check cross-role and cross-tenant denial with unchanged state where applicable. For edits run authorized project checks. Report case IDs, expected vs actual results, commands, failures, skips and gaps. Distinguish planned, simulated and executed checks.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If Only run existing tests and report results — Run only the requested checks. Read the full output and report the command, exit status, failures and skips. Make no edits and stop.
- If [Audit test coverage or quality only](references/audit.md)
- If [Design cases or write tests without production changes](references/strategy.md)
- Default [Authorized test-first change or fix only](references/cycle.md)
- Aid [Unknown commands](references/runner.md)
- Aid [Weak assertions or mock fidelity](references/quality.md)
- Aid [JS or TS test example needed](references/patterns.md)
- Aid [FR, use case or scenario coverage](references/requirements.md)
- Aid [Equivalence classes and boundary values](references/partitions.md)
- Aid [Interacting rules and decision tables](references/decisions.md)
- Aid [Business state transitions](references/states.md)
- Aid [Unit behavior and public interfaces](references/unit.md)
- Aid [API, storage and dependency wiring](references/integration.md)
- Aid [Consumer and provider contracts](references/contract.md)
- Aid [Commit, rollback and atomicity](references/transaction.md)
- Aid [Data quality and transformations](references/data.md)
- Aid [Bug reproducer and regression scope](references/regression.md)
- Aid [Python fixtures and parameterization](references/python.md)
- Aid [Spring Boot test scope](references/spring.md)
- Aid [Java Testcontainers when supported](references/containers.md)
- Aid [Browser journeys, cache isolation or failed saves](references/journey.md)
<!-- /routes -->
