# Protect a write invariant

- State the invariant, transaction owner, participating reads and writes, commit point and external effects. Draw a two-session interleaving that could violate it through stale writes, phantoms, write skew or duplicate delivery.
- Check configured isolation and connection scope on the actual engine. Compare a constraint or conditional update with version checks, ordered locks or stronger isolation. Check the affected row count. Consider absent rows, lock scope, contention and starvation.
- Keep locks short and ordered. Define timeout and rollback behavior. Retry the entire failed unit only for recognized transient failures, with bounds and idempotent effects. Resolve an unknown commit outcome before replay.
- Specify independent connections and synchronization points for competing commits and a forced failure. Assert final state and external effect count. Document what a mock or another engine cannot prove.

Last unit example under a conditional write with predicate recheck. A and B each read 1. A decrements where stock > 0, affects one row and records reservation R in the same transaction. B tries the same predicate and waits. A commits. B rechecks, affects zero and aborts its reservation. Expect stock 0 and one reservation. If the engine aborts a serialization conflict, retry the whole transaction within policy. If A loses its commit ACK, look up R and the committed effect first. Return the existing outcome or hold on uncertainty.
