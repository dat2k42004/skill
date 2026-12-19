# Design from a representative request

1. Trace entry, identity, use case, rules, persistence, external effects and response. Identify ownership and an invariant that must survive concurrent requests.
2. Prefer the project's working module shape. For a new system compare a simple layered or modular process with isolated services only where scale, ownership or failure isolation warrants the extra contracts and operations.
3. Draw allowed dependencies. Keep transport and database details outside core business rules. Introduce a port only for a concrete seam. Specify transaction scope, conflict policy, deduplication and failure between a write and a notification.
4. List schema constraints, expected access paths, load assumptions, recovery, monitoring and tests. Explain the migration path and evidence that would change the recommendation.
