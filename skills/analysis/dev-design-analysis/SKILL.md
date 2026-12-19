---
name: dev-design-analysis
description: "Reconcile FR, use cases, scenarios, diagrams, DB or API specs. Skip implementation from settled requirements."
---

# Analyze without redesign

Prefer the document trace for existing specifications. Use scope only for new multi-capability requirements, clarification only for vague ideas. Extract permissions, validations, state transitions, error outcomes and relationships across API, sequence and database. Cite both sides of conflicts, ask about the distinguishing case and pause only dependent work. Never invent rules. Return a brief without coding.

For BA reviews compare the approved rule with deployed behavior, configuration and stored data. Treat current implementation as evidence, never as the sole authority. Draft the reply with the distinguishing case and the decision owner.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Split new bundled requirements](references/scope.md)
- If [Clarify a vague idea without existing specs](references/clarify.md)
- Default [Reconcile existing documents](references/trace.md)
- Aid [Feasibility, conflicting rules or costly side effects](references/challenge.md)
<!-- /routes -->
