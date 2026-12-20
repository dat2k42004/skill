# Verify a database transaction

- Identify the invariant, transaction owner and approved boundary. Use the actual engine on isolated data and an independent observer. Check whether a test wrapper or ORM cache hides the real commit.
- Capture initial state. Verify successful commit persists every related change. Force a failure after the first write and before commit. Once rollback completes, read through a fresh connection and verify no partial writes, duplicate receipts or orphan rows. For approved partial batches check each item's boundary.
- Overlap independent writers with controlled synchronization where relevant. Check affected rows, final invariant, stale writes and duplicate requests. Simulate loss of the response after commit and verify retry yields one intended effect.
- Separate database rollback from delivery to external systems. Check durable delivery records or agreed recovery. Mock calls and injected errors alone cannot prove durability or process crash recovery.
