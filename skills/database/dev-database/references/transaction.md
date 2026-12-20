# Protect a write invariant

- State the invariant, transaction owner, participating reads and writes, commit point and external effects. Draw a two-session interleaving that could violate it through stale writes, phantoms, write skew or duplicate delivery.
- Check configured isolation and connection scope on the actual engine. Compare a constraint or conditional update with version checks, ordered locks or stronger isolation. Check the affected row count. Consider absent rows, lock scope, contention and starvation.
- Keep locks short and ordered. Define timeout and rollback behavior. Retry the entire failed unit only for recognized transient failures, with bounds and idempotent effects. Resolve an unknown commit outcome before replay.
- Specify independent connections and synchronization points for competing commits and a forced failure. Assert final state and external effect count. Document what a mock or another engine cannot prove.
