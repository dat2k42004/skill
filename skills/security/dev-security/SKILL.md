---
name: dev-security
description: "Define defensive security controls and verify evidence for application, identity, tenant data, integration or deployment changes."
---

# Security by design

Work within the approved scope. Use redacted evidence and isolated tests. Record each requirement, control owner, enforcement point, verification, residual risk and release decision. Flag gaps before a sensitive change proceeds.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Design review or changed trust boundaries](references/model.md)
- If [Deployment permissions or pipeline safeguards](references/deploy.md)
- Default [Application security requirements and checks](references/baseline.md)
<!-- /routes -->
