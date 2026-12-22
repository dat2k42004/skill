# Trace one distributed outcome

- Define propagation across API, database commit, relay, broker, consumer and downstream effect. Correlate attempts with stable event identity and separate spans for retries. Link asynchronous work across trace boundaries.
- Compare enqueue time, consumer delay, processing time, acknowledgement and confirmed effects. Check clock skew, sampling and dropped spans before assigning blame. Mark missing hops unverified.
- Use bounded metric dimensions. Keep request identifiers in approved restricted traces only. Exclude payloads, tokens and personal data from labels, baggage and logs. Document retention, owner and coverage checks.

Fixture event E links producer send → consumer attempt 1 timeout → redelivery attempt 2 success → one committed effect. Correlate by a safe test key across traces and compare attempt timestamps with broker receipts and the effect ledger. A missing consumer span also fits sampling or export loss. Check those signals before assigning fault.
