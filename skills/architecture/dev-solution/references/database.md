# Design storage and access

- Start with actual storage technology, access paths, volume and invariants. Map each dataset to its owning module and each actor or service role to allowed reads, inserts, updates and deletes. Separate schema changes from runtime grants. Identify enforcement points and negative tests for unauthorized or cross-tenant access.
- Sketch entities, relationships, cardinality, fields, types, nullability and defaults. For relational data choose primary, natural and foreign keys, uniqueness scope, checks and deletion behavior. For other stores identify equivalent guarantees and gaps.
- Tie each invariant to an enforceable constraint or a coordinated write. Include concurrent writes, tenant-scoped references, consistency across readers and acceptable staleness. State how to detect and repair divergence.
- Justify indexes from query shape and account for write cost. Check representative queries and test duplicate, orphaned and invalid records. For existing data identify violations, affected consumers and migration prerequisites before enforcing constraints.
