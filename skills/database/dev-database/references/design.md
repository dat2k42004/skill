# Define the relational contract

- Start from approved invariants and real read/write paths. Draw an ERD or compact relationship table with entities, cardinality, optionality, owners and associative entities for many-to-many links. Separate current and proposed state.
- Map attributes to types, precision, time semantics, nullability and defaults. List candidate keys and functional dependencies. Normalize repeating groups, partial and transitive dependencies. Justify any denormalization by measured need, source of truth and synchronization cost.
- Specify primary keys, tenant-scoped uniqueness, foreign keys, checks and update/delete policies. Distinguish database enforcement from application checks. Verify dialect-specific null and constraint semantics. Show valid, duplicate, orphan and cross-tenant examples.
- Identify existing violations and affected consumers. For documentation changes update only requested descriptions or diagrams. Keep executable schema, snapshots and migration history untouched.

## Illustrative keys

One order per tenant and code. Child identity includes the line number. For ERD-only work show cardinality and optionality and stop there. This example is no authorization to create a migration.

```sql
CREATE TABLE orders (
  tenant TEXT NOT NULL, order_id TEXT NOT NULL,
  PRIMARY KEY (tenant, order_id)
);
CREATE TABLE items (
  tenant TEXT NOT NULL, order_id TEXT NOT NULL, line_no INTEGER NOT NULL,
  amount INTEGER NOT NULL,
  PRIMARY KEY (tenant, order_id, line_no),
  FOREIGN KEY (tenant, order_id) REFERENCES orders (tenant, order_id)
);
```

With FK enforcement, T1/A alone must reject a T2/A line. After adding T2/A, both orders may have line 1. Reject a duplicate within one order or a NULL key. Enforce caller access separately.
