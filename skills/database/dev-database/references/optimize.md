# Locate the first costly operation

- Record engine version, query shape, representative parameters, data skew, statistics freshness, baseline latency, reads and returned rows. Prefer supplied plans. Check plan-command side effects first. Never run an executing plan on shared data or use a write as a probe.
- Trace filters, join order, repeated loops, scans, lookups, spills and sorts. Compare estimated and observed cardinality on the same per-loop basis. Locate the earliest major divergence and check skew, casts, correlated predicates and stale statistics.
- Compare a predicate or join rewrite with an index matching filters and ordering. Account for selectivity, write amplification, storage and redundant keys. For partitioning verify pruning against real predicates, key constraints, skew, retention and maintenance overhead.
- Compare equivalent results including multiplicity and ordering, then measure under matching inputs and load. Separate estimates from observations. Propose physical changes without applying them. A scan alone proves no regression.
