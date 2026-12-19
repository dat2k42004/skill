# Pipeline, SQL and dbt changes

Use for transformations and data quality checks.

- Identify the engine, dialect, source tables, output grain, keys, timezone, materialization and downstream consumers. Compare counts and join cardinalities on representative safe fixtures.
- Check empty partitions, nulls, duplicates and late corrections. Run the same input twice and compare keys, counts and aggregates. Compare incremental and full results on isolated data where applicable.
- In dbt projects inspect project selectors and existing ref/source dependencies. Check compiled SQL and run selected uniqueness, relationship and business tests against a verified non-production target. Compilation alone cannot verify row semantics. Do not start a full refresh or write to shared datasets implicitly.
