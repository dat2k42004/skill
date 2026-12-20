# Make a transformation replayable

- Trace source → staging → transform → target and consumers. State input and output grain, business keys, time zones, casts, filters and reject handling. Choose ETL or ELT within approved trust boundaries and compute limits. Check whether raw data may land at the destination.
- Define full versus incremental semantics, event and ingestion clocks, watermark ties and late corrections. Select a bounded overlap or change feed. Specify how to detect rows outside that window and how to handle deletes. Do not rely solely on a maximum event time.
- Deduplicate by the true key with approved deterministic precedence and tie-breakers. Flag unresolved ties. Prevent stale events from overwriting newer rows. Persist progress only after durable writes. Make retries safe across that gap.
- With dbt inspect source/ref lineage, selectors, materialization, unique key and adapter behavior. Verify compiled SQL and selected tests only in authorized isolation. Compare replay, interruption, empty input and late data with a full reference on a tiny fixture. Never start a full refresh implicitly.
