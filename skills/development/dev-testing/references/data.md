# Check data and transformations

- Specify input and output grain, keys, types, null rules, valid values, references and freshness where required. Use a small deterministic source fixture with missing, duplicate, unmatched, late and boundary rows as relevant.
- Hand-calculate expected rows for filters, joins, grouping, deduplication, rounding and time conversion. Compare by key, multiplicity and value. Reconcile counts, totals and rejected rows. Equal totals can hide a missing row and a duplicate.
- Check a rerun of the same batch and a late correction against the approved append or upsert policy. Compare incremental and full results where equivalence is promised. Isolate fixtures from real pipelines. Use only existing tools and approved thresholds.
