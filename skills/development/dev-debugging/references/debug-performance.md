# Measure where time goes

- Define the slow operation and a matching baseline. Hold data size, concurrency, build, cache state and warmup comparable. Record repetitions, elapsed times and variability. Attribute time to the critical path across CPU, I/O, locks, queues, database and downstream calls before choosing a target.
- For suspected N+1 count statements per request with one and many parent rows. Group by query shape and locate the call site. Distinguish per-row loads from batching, pagination and retries.
- Compare plans with representative bind types and selectivity. Inspect estimated versus actual rows where available, loops, joins, scans, sorts, spills and time. A scan alone proves little. Start with a non-executing plan. Check engine semantics first. Actual plans may execute writes and are limited to authorized disposable data.
- Re-measure the same workload without probes. Check result equivalence, query count and latency separately. Weigh index write cost, memory and extra rows before suggesting changes.
