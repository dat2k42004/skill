# Handle duplicate intent

- Identify which operation may repeat and its approved caller or event key. Preserve one key across attempts. Scope by verified tenant, principal where relevant and operation. Equal payloads can represent different intentions.
- Bind the key to the agreed semantic request. Atomically claim it through existing durable uniqueness or conditional storage. Coordinate the claim, local effect and outcome in one transaction when possible. Never rely on a separate lookup followed by a write.
- For a repeat, recheck authorization before returning stored output. Reject changed intent under the same key. Follow the contract for in-progress, failed, expired and completed attempts. Never invent replay safety for an unkeyed operation.
- If a remote effect may already have happened, reconcile via the approved downstream key or durable delivery record. A local rollback cannot retract it. Escalate missing recovery guarantees instead of adding infrastructure silently.
- Verify simultaneous duplicates, response loss after commit, crash before acknowledgement, mismatched payload, independent keys and tenant isolation. Count actual effects alongside responses.
