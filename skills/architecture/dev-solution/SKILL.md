---
name: dev-solution
description: "Check approved architecture, review designs, assess change impact or design data ingestion DAGs, cursor recovery, systems, modules, APIs, schemas, transactions and non-functional requirements. Skip code-only tasks and diff reviews."
---

# Design within project decisions

Before routing, check project rules, architecture decisions (ADRs), specs and explicit approvals. Cite the effective decision, scope and status after checking supersession and exceptions. Trace a comparable implementation and enforcement tests where available. Separate approved rules, observed code and proposals.

- Approved design takes precedence over every guide and example. Check conformance first and compare only permitted variants. Code drift, missing documents and requests for alternatives never authorize a redesign.
- If a requirement conflicts, a rule is unsafe or approval is disputed, show the conflict and consequence. Offer a compliant path if feasible. Keep exceptions separate as proposals requiring explicit approval. Block only dependent work until resolved.
- For open choices, reuse proven conventions as a provisional baseline. Ask only if uncertainty changes the decision. For new systems mark recommendations as proposed.

Route by requested deliverable, one primary guide per stage. Reuse evidence. Assess impact before breaking changes. Check relevant performance, security, reliability and scaling constraints throughout.

Return a concise verdict with evidence, trade-offs, affected path, failure behavior and verification gaps. For implementation handoff include decision IDs or source anchors, the reference module, allowed dependencies and writes, exclusions and acceptance checks. Keep unapproved changes out of executable steps. Stay read-only during design and review.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Change impact or dependency trace](references/impact.md)
- If [Architecture review or conformance audit](references/improve.md)
- If [Migration or contract retirement plan](references/migration.md)
- If [Data ingestion DAG, scheduling, backfill or cursor recovery design](references/ingestion.md)
- If [Transaction, DB-to-broker consistency, locking or concurrency design](references/transaction.md)
- If [Schema, data ownership or access design](references/database.md)
- If [API contract, retries or compatibility](references/api.md)
- If [Module responsibility, interface or dependency direction](references/module.md)
- If [Non-functional requirements or capacity targets](references/quality.md)
- Default [System shape and architectural trade-offs](references/boundary.md)
- Aid [Missing implementation evidence](references/map.md)
- Aid [REST or GraphQL protocol details](references/web.md)
<!-- /routes -->
