# Make a transformation replayable

- Trace source → staging → transform → target and consumers. State input and output grain, business keys, time zones, casts, filters and reject handling. Choose ETL or ELT within approved trust boundaries and compute limits. Check whether raw data may land at the destination.
- Define full versus incremental semantics, event and ingestion clocks, watermark ties and late corrections. Select a bounded overlap or change feed. Specify how to detect rows outside that window and how to handle deletes. Do not rely solely on a maximum event time.
- Deduplicate by the true key with approved deterministic precedence and tie-breakers. Flag unresolved ties. Prevent stale events from overwriting newer rows. Persist progress only after durable writes. Make retries safe across that gap.
- With dbt inspect source/ref lineage, selectors, materialization, unique key and adapter behavior. Verify compiled SQL and selected tests only in authorized isolation. Compare replay, interruption, empty input and late data with a full reference on a tiny fixture. Never start a full refresh implicitly.

- Confirm whether the contract requires a latest-state snapshot or every transition. For snapshots choose the approved winner per key before writing. For history preserve required transitions in contract order. Distinguish physical writes from business effects.
- For conflicting payloads at equal key and version hold the agreed scope and its progress. Persist the decision and replay only after approval. Reverse input order as a control. Preserve tombstones against stale replay. Check both old and new partitions for a moved row.
- Validate before sorting, serialization and writes. Bind replay to validated content including multiplicity. Preserve caller transaction ownership. Reopen disputes on new alternatives and require fresh approval. Distinguish a decision from its verified application. Keep decision history where required.

An order K for 40 moves from D to D+1. Use both old and new partition keys. Recompute both from the pinned corrected snapshot, including an explicit empty replacement for D. Merely appending nonempty output leaves stale K.

| Checkpoint | D | D+1 |
|---|---|---|
| Before correction | K 40 | empty |
| After correction | empty | K 40 |
| Replay | empty | K 40 |
| Independent full rebuild | empty | K 40 |

Compare key multiplicities and sums in each partition, then verify only one K across both.
