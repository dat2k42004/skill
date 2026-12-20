# Make non-functional requirements testable

For each material scenario record workload, environment, observed baseline, approved target and source, measurement window, failure criterion and verification method. Label estimates and proposed targets separately. Leave unknown thresholds open.

- Performance and scalability — check throughput, tail latency, peak concurrency, data growth, first bottleneck, saturation behavior and scaling cost under a representative load.
- Reliability — define successful outcomes, availability, allowed loss and recovery time where relevant. Exercise dependency failure, backlog recovery and restored data in an isolated test plan.
- Security — identify identities, trust boundaries, sensitive data and allowed operations. Define observable denial, isolation and audit checks that avoid exposing sensitive values.
- Show where requirements compete, such as freshness versus latency. State which approved constraint rules out an option and which experiment would resolve uncertainty.
