# Code review

- Follow execution through success, empty or invalid input, failures and cleanup. Check branch conditions, types, error propagation, resource lifetime, shared state, concurrency and retries where affected.
- Compare names, public contracts, validation and dependency choices with applicable project rules. Cite mandatory rules by ID. Keep inferred conventions and preferences advisory.
- Check whether names reveal intent, branches hide side effects, duplication causes inconsistent decisions or a new abstraction increases the cost of a concrete future change. Verify that a refactor preserves externally visible behavior.
- Show a reachable failure or a specific maintenance cost. Avoid speculative redesign and minor formatting noise.
