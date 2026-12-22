# Locate the first divergence in a data run

- For diagnosis only inspect redacted existing evidence. No job invocation, cursor reset, target edits or implicit replay. Correlate run, attempt, batch, partition, snapshot, cursor before and after, and target transaction outcome.
- Trace one failing key and a passing control across source, join, staging, commit and publication. Compare counts before and after each join with duplicate attempts across runs. Check delete order, late arrivals and overlapping writers. A commit without progress is a possible replay window. Report the first proven discrepancy and any unobserved gap.
- For progress without matching writes compare consumed versus persisted rows and inspect gaps in completed ranges. For an unrelated blocked batch compare dispute keys, hold scope and decision state.
- Compare redacted type and delete indicators at source, parser, conversion, driver and storage. Locate the first invalid coercion or premature completion signal. Treat non-finite input as a hypothesis until verified.
