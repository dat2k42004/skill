# Entity Framework Core

- Confirm the actual provider, context lifetime, mappings, migration history and transaction owner. Reuse the existing unit of work. Avoid parallel operations on the same context.
- Check LINQ translation, scoped predicates, projection, tracking needs, navigation loading and statement counts. Bound materialization and preserve stable paging. Inspect generated SQL for the actual provider.
- Keep save boundaries aligned with the approved operation. Check concurrency tokens and affected rows, including bulk paths that bypass tracking. Verify stale updates with independent contexts and inspect migration SQL on a disposable matching provider. In-memory tests alone cannot prove relational behavior.
