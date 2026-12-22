# Select an incremental strategy on a confirmed dbt project

- Inspect installed adapter and version, supported strategies, compiled predicates, hooks, selectors and actual target. Estimate rows scanned and rewritten, locks and recovery cost.
- For sparse corrections compare keyed merge with transactional delete and insert. Check null keys, duplicates and explicit deletes. For bounded partitions consider replacement only with complete input for each affected partition. If an order moves dates, rebuild both old and new dates, including a now empty partition.
- For broad rule changes or unavailable history assess an isolated rebuild with cost and cutover approval. No implicit full refresh. Check a tiny incremental result against an independent full snapshot by key, partition and multiplicity. Compilation alone proves no data outcome.

For a row moving from D to D+1, inspect compiled SQL for how the adapter selects affected partitions. Deriving them solely from returned rows skips empty D. Require explicit old-partition cleanup within the approved strategy and compare both partitions after replay against a full rebuild at the same cutoff. Without adapter, version and configuration, leave executability unverified.
