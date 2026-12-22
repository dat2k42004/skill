# Locate a broken handoff

- Map caller → adapter → transport → receiver → persistent effect. For in-process calls compare arguments, return values and exceptions. For remote calls compare protocol, versions, destination, identity scope, deadlines and configuration.
- Follow one synthetic correlation ID across both sides of each boundary. Compare what was sent, received, accepted and committed with a working path. Account for missing traces and clock skew. A missing log alone cannot establish that delivery failed.
- For asynchronous work correlate request, relay, broker and consumer attempts with redacted IDs. Check commit, delivery, effect, ACK, redelivery and deduplication separately. Distinguish rejection, timeout before delivery, response loss after commit and partial completion. Mark missing spans unverified even if later work succeeded.
- Isolate one boundary with a controlled substitute, then verify against the real isolated integration if available. State which side is unverified. Reconcile uncertain effects before retrying.
