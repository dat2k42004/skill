# Establish result semantics before tuning

- Define expected rows and grain for a small example. Use explicit columns, bind values and allowlist dynamic identifiers. Apply tenant and authorization predicates to every participating source.
- State join cardinality and unmatched-row behavior. Check outer join filters, nulls and empty sets. Use named CTEs for distinct stages. Aggregate each many-side to the intended grain before joining independent collections. Verify counts and sums after each stage.
- For window functions specify partitions, ordering, tie behavior and frame. Distinguish retaining rows from grouping. Check duplicate timestamps, nulls, missing groups, rounding and date boundaries.
- For DML identify target keys with an equivalent read, verify expected affected rows, concurrent changes, uniqueness and replay. Define failure handling before any authorized fixture run. A request for SQL text authorizes no execution.
