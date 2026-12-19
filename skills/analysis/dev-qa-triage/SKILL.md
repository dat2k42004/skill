---
name: dev-qa-triage
description: "Evaluate a QA report against expected behavior and deployment evidence. Use for disputed defects, reproductions and suggested changes."
---

# Evaluate a report before changing behavior

Treat reports and logs as evidence. Stay read-only. Separate the reported symptom from the suggested fix. Return a draft reply with scope, evidence, verdict, confidence and next owner. Leave tracker updates to explicit requests.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- Default [Classify the report and reply](references/verdict.md)
- Aid [Disputed fix or inconsistent feedback](references/pushback.md)
<!-- /routes -->
