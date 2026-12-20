# Preserve existing clients

- Identify actual callers, published schema, examples and supported versions. Capture a representative old request and its expected result before editing.
- Preserve route and method, field names and types, missing versus null, defaults, enum behavior, status, error shape, ordering, pagination and retry semantics. Check strict readers before assuming an additive change is safe.
- For REST check method semantics and content types. For GraphQL check existing selections, input requirements, resolver authorization and null propagation. Use the existing versioning and deprecation policy.
- Run an old client or contract fixture against the change alongside new and rejected requests. Compare wire output and side effects. If compatibility requires a new version or coordinated rollout outside scope, surface the decision before breaking consumers.
