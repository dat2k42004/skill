# Interpret a PostgreSQL plan

- Check parameter values, generic versus custom plans, statistics and actual predicates. An EXPLAIN ANALYZE executes the statement. Prefer captured evidence. Inspect rows, loops, buffer activity, temporary I/O and partitions actually scanned where available.
- Compare an ordered B-tree with a partial or expression index only where the predicate can use it. Consider GIN for matching containment operators or BRIN for correlated physical order. Verify operator class, selectivity and write cost.
- Check pruning and uniqueness requirements against the server version. Record measured effects and limits. Never apply tuning settings, extensions or DDL during analysis.
