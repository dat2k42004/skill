# Locate the first costly operation

- Record engine version, query shape, representative parameters, data skew, statistics freshness, baseline latency, reads and returned rows. Prefer supplied plans. Check plan-command side effects first. Never run an executing plan on shared data or use a write as a probe.
- Trace filters, join order, repeated loops, scans, lookups, spills and sorts. Compare estimated and observed cardinality on the same per-loop basis. Locate the earliest major divergence and check skew, casts, correlated predicates and stale statistics.
- Compare a predicate or join rewrite with an index matching filters and ordering. Account for selectivity, write amplification, storage and redundant keys. For partitioning verify pruning against real predicates, key constraints, skew, retention and maintenance overhead.
- Compare equivalent results including multiplicity and ordering, then measure under matching inputs and load. Separate estimates from observations. Propose physical changes without applying them. A scan alone proves no regression.

## Example supplied plans

Same snapshot, engine and binds per pair. For a common value the original scan estimates 10 rows but emits 9,000, then the join estimates 20 and emits 9,000. Start at the scan. Check skew and statistics before blaming the join. A range rewrite estimates 8,800 and emits 9,000. Verify identical row multiplicities, bounds, zone and NULL behavior independently.

| Candidate | Common reads / 9,000 rows | Rare reads / 1 row | Added storage | Write time for equal batch |
|---|---|---|---|---|
| Original | 500 | 500 | 0 | 20 ms |
| Equivalent range | 300 | 120 | 0 | 20 ms |
| Range plus index | 310 | 4 | 8 MiB | 29 ms |

Prefer the rewrite alone for frequent writes and common lookups. Consider the index for a dominant rare lookup with an unmet latency goal. Repeat under comparable cache and load. Missing measurements leave a hypothesis. Never execute writes or executing plans against shared data.
