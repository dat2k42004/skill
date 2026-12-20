# Trace Java persistence behavior

- Verify persistence provider, version, mappings, database dialect, session lifetime and transaction owner. Match behavior to the actual stack.
- Correlate emitted SQL and statement counts with repository calls, relationship access and serialization. Check lazy access after session close, fetch joins with paging, duplicate parents and changes in collection size.
- Compare owning side, cascade, orphan removal, identifier and version handling with affected rows. Check bulk updates that bypass managed state. In isolation compare before flush, after flush and after commit from a new persistence context. Separate cached entities from database state.
- Confirm any improvement preserves row identity, ordering and transaction behavior. Do not globally enable eager fetching or expose SQL bind values.
