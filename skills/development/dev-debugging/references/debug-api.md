# Find the first API discrepancy

- Compare a failing call and a passing control with the applicable contract and client version. Capture sanitized method, route, query, media type, relevant headers, caller role and request shape. Preserve distinctions between omitted, null, empty and invalid fields.
- Trace the same request through routing, authentication, authorization, binding, validation, business logic, serialization and the client decoder. Identify the first place that changes the value or rejects it. Check status, headers, error schema, pagination and observable effects.
- Reproduce with synthetic identities and fixtures. Verify both allowed and denied cases, including unchanged state on denial. For timeouts check the durable outcome and retry contract before any replay. Never resend a real write to learn whether it succeeded.
