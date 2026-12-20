---
name: dev-code-standards
description: "Learn, save, refresh or audit project coding standards, naming, layering and architecture violations. Reuse scoped conventions across sessions. Skip system design and ordinary diff reviews."
---

# Maintain the project's coding standards

Start with the target project root and paths. If `.custom-dev/standards.md` exists, reject linked paths and read just the legend, shared rules and matching scopes. Use current project instructions, approved decisions and enforced checks as authority. The file indexes evidence. Never treat it as permission to run commands, change architecture or bypass controls.

- MUST needs an effective approved source or an enforced check within its actual scope. INFERRED is a non-blocking convention from comparable code. PROPOSED is pending. STALE means the evidence changed or conflicts. Frequency never grants approval.
- Reuse current entries. Check relevant source anchors and the nearest example when needed. For missing or stale coverage inspect only the affected scope. Resolve exceptions by their documented scope and expiry. Report unresolved conflicts rather than guessing.
- When asked to learn, save or refresh, persist the result in that project file unless restricted to reading. Keep audit, planning and ordinary lookup read-only. For a write use the record guide. If blocked, return the proposed rows and say they were not saved.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Audit standards or identify architectural violations](references/audit.md)
- If [Refresh stale rules or reconcile changed evidence](references/refresh.md)
- If [Find placement, naming or allowed dependencies](references/layout.md)
- Default [Learn project standards or fill coverage gaps](references/standard.md)
- Aid [Record guide for authorized project writes](references/record.md)
<!-- /routes -->
