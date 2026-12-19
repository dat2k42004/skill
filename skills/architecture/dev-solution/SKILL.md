---
name: dev-solution
description: "Choose a system or backend architecture, API contract, consistency model or migration strategy. Use before a detailed task plan."
---

# Recommend a solution

Start with measured constraints and the current module. Compare keeping the design with feasible alternatives on correctness, maintainability, security, performance, operating cost and reversibility. Return a decision record with the selected option, rationale, rejected alternatives, diagram or call path, failure behavior and checks. Stay within design scope.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Public API or module contract](references/api.md)
- If [Schema evolution or replacing a contract](references/migration.md)
- Default [Choose module and persistence boundaries](references/boundary.md)
- Aid [Existing architecture is undocumented](references/map.md)
- Aid [Refactor a leaky or fragmented boundary](references/improve.md)
<!-- /routes -->
