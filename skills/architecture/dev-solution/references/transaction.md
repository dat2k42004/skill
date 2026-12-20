# Protect an invariant under concurrency

- Name the invariant and transaction owner. Trace reads, checks, writes, commit and externally visible effects. Mark what must succeed together and what may lag. Verify actual engine isolation, ORM behavior and rollback rules.
- Walk two overlapping requests through the same state. Show one harmful interleaving such as two reservations taking the last item. Check whether a constraint or atomic conditional write suffices.
- Compare version checks and bounded retries under low contention with short, consistently ordered locks under high contention. Check lock scope, waits, timeouts and deadlocks. For multi-row rules verify protection against concurrent inserts or write skew. Justify any stronger isolation.
- Specify rollback on pre-commit failure, reconciliation on unknown commit outcome and safe retry limits. A database rollback cannot undo remote effects. Use the project's approved delivery or compensation mechanism for post-commit failures. Identify duplicate and replay handling.
- Define a two-session test and failure checks before commit, after commit and before acknowledgement. Give expected persisted state, external effects and caller response for each.
