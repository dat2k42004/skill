# Define the relational contract

- Start from approved invariants and real read/write paths. Draw an ERD or compact relationship table with entities, cardinality, optionality, owners and associative entities for many-to-many links. Separate current and proposed state.
- Map attributes to types, precision, time semantics, nullability and defaults. List candidate keys and functional dependencies. Normalize repeating groups, partial and transitive dependencies. Justify any denormalization by measured need, source of truth and synchronization cost.
- Specify primary keys, tenant-scoped uniqueness, foreign keys, checks and update/delete policies. Distinguish database enforcement from application checks. Verify dialect-specific null and constraint semantics. Show valid, duplicate, orphan and cross-tenant examples.
- Identify existing violations and affected consumers. For documentation changes update only requested descriptions or diagrams. Keep executable schema, snapshots and migration history untouched.
