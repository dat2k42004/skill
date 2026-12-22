# Implement an approved durable event path

- Follow the existing delivery mechanism. Persist state and publication intent atomically when using an outbox. Relay only committed intents. Reconcile unknown commit outcomes before retrying. Never invent a broker for a local write.
- Keep event ID, tenant, aggregate key, schema version and sequence stable across retries. Advance relay state after confirmation. Treat lost confirmation as possible redelivery.
- Couple the consumer's durable deduplication claim to its business effect. Acknowledge after commit. Reconcile external calls by their approved idempotency key. Enforce ordering per contract and hold gaps or conflicting versions.
- Bound retries and isolate invalid messages with redacted diagnostics and an authorized recovery path. Verify one intended effect under duplicate delivery and lost acknowledgement. Never claim exactly-once transport from local deduplication.
