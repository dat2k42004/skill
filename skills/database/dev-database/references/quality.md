# Make each quality claim measurable

- For each rule give owner, dataset and grain, population, numerator, denominator, approved limit, severity and action. Distinguish absent input, an expected empty partition and an undefined rate. Mark unknown thresholds as proposals.
- Completeness compares expected keys, partitions and mandatory values with observed ones. Validity checks type, domain, range and time boundaries. Consistency checks relationships, cross-field rules and totals across stages. Uniqueness checks the full business key including tenant or version and reports excess occurrences.
- Show one passing case and one violation per affected rule, including null handling. Distinguish warnings from release blockers. Report counts, trends and masked examples. Preserve rejected rows for traceability under project policy. Never silently drop, impute or widen tolerances.
