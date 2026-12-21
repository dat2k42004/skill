---
name: dev-workflow
description: "Coordinate multi-stage delivery from requirements to code and acceptance. Skip single tasks, fixes, reviews and trivial edits."
---

# Route once

Classify by risk. Simple edits need the known path and a focused check. Normal tasks use one owner and targeted tests. Complex changes need dependency analysis, slices, milestones and risk-based review. For critical money, security, concurrency, irreversible or integrity changes check invariants, failure modes, negative cases, recovery and authorized independent review when warranted. Never relax mandatory gates.

Use this for multiple stages. For one task hand off directly. Skip stages with current evidence.
- Unknown paths → dev-context. Requirements or diagrams → dev-design-analysis.
- Missing plan for dependent work → dev-planning.
- Implement or refactor → dev-implementation. Tests only → dev-testing.
- Failure → dev-debugging. Review or sign-off → dev-review.

Resolve installed names through index.md at the skills root. Pass only decisions, source anchors, outstanding work and checks. Never re-enter this router. Stop at the requested deliverable. Prefer sequential work. Reconcile delegated diffs and verify the combined result.

Use installed specialists only where evidence is missing. Start with disputed QA reports or unresolved decisions, then solution and coding rules before planning. Check sensitive boundaries before implementation. For UI work establish states and accessibility. After review proceed to release, operations and handover only when requested. Never imply deployment from packaging.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- Default Coordinate only missing stages — State material assumptions. On conflicting evidence, identify both sources and ask the deciding question before proceeding with dependent work.
- Aid [Authorized independent parallel test fixes only](references/parallel.md)
<!-- /routes -->
