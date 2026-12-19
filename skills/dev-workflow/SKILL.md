---
name: dev-workflow
description: "Coordinate multi-stage delivery from requirements to code and acceptance. Skip single tasks, fixes, reviews and trivial edits."
---

# Route once

Use this for multiple stages. For one task hand off directly. Skip stages with current evidence.
- Unknown paths → dev-context. Requirements or diagrams → dev-design-analysis.
- Missing plan for dependent work → dev-planning.
- Implement or refactor → dev-implementation. Tests only → dev-testing.
- Failure → dev-debugging. Review or sign-off → dev-review.

Use installed skill names or sibling SKILL.md files. Pass only decisions, source anchors, outstanding work and checks. Never re-enter this router. Stop at the requested deliverable. Prefer sequential work. Reconcile delegated diffs and verify the combined result.

<!-- routes -->
First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- Default Coordinate only missing stages — State material assumptions. On conflicting evidence, identify both sources and ask the deciding question before proceeding with dependent work.
- Aid [Authorized independent parallel test fixes only](references/parallel.md)
<!-- /routes -->
