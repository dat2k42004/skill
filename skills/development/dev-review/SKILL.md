---
name: dev-review
description: "Review a diff, evaluate feedback or verify acceptance. Stay read-only for review requests."
---

# Read-only assessment

Review the exact snapshot. For combined diff and sign-off requests use the diff guide once and assess evidence in the same report. No mutation, publication or merge. Report severity, location, impact and evidence. Trace requirements through design, symbols and tests where available. Separate observed and reported checks. Withhold completion on failed or unverified mandatory criteria.

Compare actual changes to the approved plan, module rules and API compatibility. Identify unapproved additions, disabled checks, access-control gaps and missing deployment or recovery evidence.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Evaluate received feedback](references/feedback.md)
- If [Verify completion evidence only](references/acceptance.md)
- Default [Review a change](references/diff.md)
- Aid [Module boundary changes](references/architecture.md)
<!-- /routes -->
