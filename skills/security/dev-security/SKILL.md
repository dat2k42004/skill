---
name: dev-security
description: "Protect sensitive data in staging, rejected records and exports. Apply backend coding safeguards to identity, permissions, tenant data, APIs, SQL, sessions, secrets and dependencies. Define security tests and verify evidence. Skip infrastructure and deployment tasks."
---

# Backend and data security checks

Start with the baseline for backend changes and sensitive data flows. Reuse verified controls for the same scope and revision. Open only aids matching the changed paths. Follow approved project rules and existing framework facilities.

Treat sensitive changes and mandatory project rules as acceptance criteria from design through verification. Before coding, resolve missing permissions or trust decisions for the affected path. Continue independent work. Return control IDs, enforcement points, checks and remaining risks to the calling stage. Do not restart its workflow.

Respect read-only requests. Use isolated synthetic data and approved checks. No live probes, credential disclosure, privilege changes or automatic package upgrades. Do not mark mandatory controls complete without current evidence.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- Default [Minimum backend checklist](references/baseline.md)
- Aid [High-impact paths or changed trust boundaries](references/model.md)
- Aid [Authentication or authorization policy](references/identity.md)
- Aid [Resource ownership or multiple tenants](references/ownership.md)
- Aid [Input schemas, binding or validation](references/validation.md)
- Aid [SQL injection prevention and dynamic queries](references/sql.md)
- Aid [API endpoints, integrations or callbacks](references/api.md)
- Aid [Sessions, cookies or token lifecycle](references/session.md)
- Aid [Credentials and secret references](references/secrets.md)
- Aid [Sensitive fields, staging, rejects, logs, caches, retention or exports](references/data.md)
- Aid [Database roles, grants or privileged routines](references/db-permissions.md)
- Aid [Security acceptance cases and evidence](references/testing.md)
- Aid [Direct or transitive dependency changes](references/dependencies.md)
<!-- /routes -->
