---
name: dev-implementation
description: "Implement a feature or plan slice, or refactor without changing behavior. Skip defect diagnosis, planning and review-only tasks."
---

# Deliver one verified slice

Preserve user edits, architecture and existing dependencies. Refactor with a passing baseline. For behavior changes hand off once to dev-testing before the production edit. For a plan follow only the requested steps in order, compare each expected and actual result, stop on unresolved contradictions. Do not create ledgers, switch branches, commit or deploy. Report diff, build, actual checks and gaps. Use profile checklists only as domain constraints.

Follow the approved reference slice and dependency direction. Confirm scope before adding layers, dependencies, business rules, schema or contract changes. Enforce resource access at the server boundary. Run project lint and architecture checks when applicable.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Preserve behavior during refactoring](references/refactor.md)
- If [Execute a current plan](references/execute.md)
- Default [Implement a bounded change](references/increment.md)
- Aid [Uncertain versioned API only](references/api.md)
<!-- /routes -->
