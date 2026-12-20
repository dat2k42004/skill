# Make conflicting writes safe

- Identify the invariant and existing unit of work. Verify that all participating writes actually share its connection or transaction. Check isolation, commit, exception propagation and rollback behavior on the configured provider.
- Walk two callers through the same stale read. Use the approved atomic conditional update or version check and inspect affected rows. For competing inserts enforce the scoped constraint and handle only its specific conflict. A prior existence check is insufficient.
- For multi-row rules verify that concurrent inserts and write skew cannot bypass the guard. Where locks are required, use consistent order, bounded waits and short transactions. Keep slow remote effects outside database locks. In-process locks alone cannot coordinate separate workers.
- On transient conflict retry the whole safe unit with fresh state within project limits. Reconcile unknown commit outcomes before retrying. Never silently overwrite a newer value.
- Force two independent sessions to overlap on an isolated matching engine. Check winner, conflict outcome, final invariant and rollback after an intermediate write. Report any concurrency scenario proven only by simulation.
