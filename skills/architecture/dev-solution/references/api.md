# Define observable behavior

- Identify consumers, identity and permission checks, operation, inputs, validation, nullability, outputs, stable errors, timeouts and cancellation. Show a success and a rejected request. Preserve the project's transport and versioning rules.
- Compare old and new contracts including defaults, enum changes, ordering and side effects. Test old clients against new servers and the reverse where versions coexist. Specify deprecation, rollout order and evidence required for retirement.
- For writes define whether retries are safe. Where deduplication is needed, scope the key to operation and authorized caller or tenant, bind it to the payload, define retention and atomically coordinate the claim with the effect. Recheck permissions before replay. Specify outcomes for in-flight duplicates, changed payloads and lost responses.
- Give contract tests for compatibility, denied access, concurrent duplicates and retry after timeout. Flag unresolved product decisions.
