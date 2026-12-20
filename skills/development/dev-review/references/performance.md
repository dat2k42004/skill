# Performance review

- Identify the affected workflow, workload size and approved budget or baseline. Trace repeated queries, unbounded reads, nested work, allocation, blocking calls, lock duration and queue growth on the relevant path.
- Separate a proven cost, such as one additional query per item, from a predicted latency impact. Cite the code path, plan or trace. A loop or scan alone is insufficient evidence of a bottleneck.
- For performance claims compare equivalent inputs, results, builds, load, warmup and cache conditions. Check sample counts, variability and relevant latency, throughput or resource metrics. State missing evidence and the smallest useful comparison.
- Report proven regressions separately from measurement requests. Check trade-offs in memory, write cost, freshness and correctness. No load tests against live systems.
