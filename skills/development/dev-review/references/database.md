# Database review

- Check the deployed dialect, schema and ORM mappings. Inspect types, defaults, nullability, key scope, foreign keys, uniqueness, checks and deletes. Verify old data and mixed-version readers tolerate each migration stage. Look for destructive operations and missing recovery evidence.
- Trace SQL and parameter types. Check tenant filters, join cardinality, nulls, precision, aggregation, stable pagination and affected rows. Use a minimal dataset to demonstrate any missing, duplicated or incorrect records.
- Check transaction ownership across writes, commit, rollback, isolation, contention, retries and duplicate delivery. Distinguish database effects from external calls.
- Match index order and selectivity to actual predicates and available plans. Account for lock time, storage and write costs. Avoid assuming that an index or a scan is intrinsically good or bad. Never apply migrations during review.
