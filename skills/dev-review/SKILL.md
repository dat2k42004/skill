---
name: dev-review
description: "Review a diff, evaluate feedback or verify acceptance. Stay read-only for review requests."
---

# Read-only assessment

Review the exact snapshot. For combined diff and sign-off requests use the diff guide once and assess evidence in the same report. No mutation, publication or merge. Report severity, location, impact and evidence. Trace requirements through design, symbols and tests where available. Separate observed and reported checks. Withhold completion on failed or unverified mandatory criteria.

<!-- routes -->
First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Evaluate received feedback](references/feedback.md)
- If [Verify completion evidence only](references/acceptance.md)
- Default [Review a change](references/diff.md)
- Aid [Module boundary changes](references/architecture.md)
<!-- /routes -->
