---
name: dev-database
description: "Design or document ERDs and schemas, develop or tune SQL, handle transactions, ORM and migrations, model warehouses, check dataset contract compatibility, transform ETL/ELT data, check quality or reconcile datasets. Supply data evidence within existing development or review tasks."
---

# Work from the data contract

Identify the requested artifact, approved rules, engine and version, grain, keys, tenant boundary and consumers. Follow the project's architecture. Distinguish requirements, observations and proposals. Keep planning, diagnosis, review and reconciliation read-only. Preserve the caller's workflow, evidence and test cycle.

A schema description or ERD request changes documentation only. Require explicit scope for each action separately — generating a migration, changing the baseline schema or snapshots, and executing a migration, backfill or rollback. Never infer one from another. Check automatic ORM, test and build hooks before running anything. If unclear, provide analysis and ask only about the blocked write.

Use authorized disposable fixtures for execution. Never write shared data, expose secrets or start a live job. Open one branch per deliverable. Use impact before breaking changes and vendor aids only for confirmed stacks. Return the requested artifact, invariants, measured differences, checks and remaining gaps.

For scheduler or cursor recovery architecture, return data constraints to the design owner. On a direct request identify the solution specialist in the index or report missing orchestration guidance. Never restart the calling workflow.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Explicit migration task or review of an existing migration](references/migration.md)
- If [Source versus target discrepancies or backfill verification](references/reconcile.md)
- If [Dataset version, units, schema evolution or reader compatibility](references/dataset.md)
- If [Dataset quality rules, thresholds or exceptions](references/quality.md)
- If [ETL, ELT, incremental loads or dbt](references/transform.md)
- If [Warehouse grain, dimensional model or Data Vault](references/model.md)
- If [ERD, schema description, normalization or constraints](references/design.md)
- If [Isolation, locking, concurrency or consistency](references/transaction.md)
- If [ORM mapping, fetching, batching or cursor paging](references/orm.md)
- If [Execution plan, cardinality, index or partition choices](references/optimize.md)
- Default [SQL development, joins, CTEs, windows, aggregates or DML](references/sql.md)
- Aid [Object dependencies before a breaking change](references/impact.md)
- Aid [PostgreSQL only, types, constraints, triggers or access](references/postgres-review.md)
- Aid [PostgreSQL only, access path or pruning evidence](references/postgres-plan.md)
- Aid [Confirmed Java Hibernate or JPA only](references/jpa.md)
- Aid [Confirmed dbt adapter and incremental strategy](references/dbt.md)
<!-- /routes -->
