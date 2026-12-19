# Performance investigation

- Define representative input, throughput, concurrency and baseline. Capture latency percentiles, errors, CPU, memory, network, storage and database metrics over the same interval.
- Isolate a limiting component using traces, query counts, wait time and resource saturation. Change one variable on an isolated target.
- Repeat at comparable load. Compare tail latency, throughput, error rate, cost per successful operation and regression risk. Document uncertainty and a rollback threshold.
