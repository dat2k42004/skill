---
name: dev-implementation
description: "Implement approved designs, plan tasks, APIs, data changes and safe retries, or refactor without behavior changes. Skip diagnosis, design-only, planning and review requests."
---

# Deliver one verified slice

Preserve user edits and approved boundaries. Follow only the requested plan steps in order, including refactors. Map each changed rule to its source, file and symbol, flow and acceptance test. Reuse existing mappings. Pause only work blocked by a contradiction.

Follow the approved reference slice and dependency direction. Check manifests, locked versions and existing capabilities first. No unapproved dependencies, abstractions, layers, business rules, schema or contract changes. If blocked, compare reuse with the smallest proposed addition. For approved packages verify version compatibility and inspect direct and transitive lockfile changes.

For schema documentation edit only the requested description. Generating migrations, changing baseline files and executing them each need explicit scope.

Use one primary guide. Select aids by affected behavior and verified stack only. Profile checklists constrain scope. Enforce resource access on the server. For changed writes verify atomicity, contention, retry and partial failure. Protect existing consumers.

For behavior changes hand off once to dev-testing before production edits. For pure refactoring first capture uncovered behavior, start green, preserve effects and show the complexity removed. Compare expected and actual outcomes. Report changed symbols, checks, build, lint, architecture tests and gaps. No extra ledgers, branch changes, commits or deployment.

Override the no-repeat rule only for authorized, bounded replay, contention, nondeterminism or changed state or environment. State the evidence sought and stop condition. Skip identical successful deterministic builds with unchanged inputs.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Preserve behavior during refactoring](references/refactor.md)
- If [Execute a current plan](references/execute.md)
- Default [Implement a bounded change](references/increment.md)
- Aid [Uncertain versioned API only](references/api.md)
- Aid [Design to symbol or flow gaps](references/mapping.md)
- Aid [Backend validation and persistence](references/service.md)
- Aid [Consumer compatibility](references/contract.md)
- Aid [SQL and query cost](references/queries.md)
- Aid [Explicitly requested migration only](references/migration.md)
- Aid [Atomicity and lost updates](references/transaction.md)
- Aid [Duplicate requests or events](references/replay.md)
- Aid [Exceptions and partial failures](references/failure.md)
- Aid [Python structure or reuse](references/python.md)
- Aid [ASP.NET Minimal API only](references/minimal.md)
- Aid [EF Core only](references/ef.md)
- Aid [Java Spring Boot only](references/spring.md)
- Aid [Hibernate or JPA only](references/jpa.md)
- Aid [Approved event publication, relay or consumer retries](references/events.md)
<!-- /routes -->
