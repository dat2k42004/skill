---
name: dev-planning
description: "Create or revise an implementation plan with dependencies and acceptance checks. Skip existing actionable plans and small edits."
---

# Plan only

Choose the detailed plan when signatures or file-level steps are requested. Reuse one existing plan. Order tasks by dependency, identify interfaces and independent writes, use this task format for each slice — ID, source, dependencies, allowed paths, steps, acceptance cases, verification command and Expected (observable result including failure behavior). Work read-only and respond inline.

For each task attach decision IDs, approved reference module, standards and excluded changes. Trace authorization, persistence, UI states and failure paths where relevant. Identify deployment and recovery needs. Keep possible migrations as impact notes unless explicitly requested as tasks. Resolve material choices before scheduling dependent work.

For batch plans specify affected partitions, overlapping schedules, verified resume point, rollback limits and reconciliation gates. Planning grants no authority to run jobs.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Detailed file and interface plan](references/interfaces.md)
- Default [Decompose by dependencies and outcomes](references/slices.md)
<!-- /routes -->
