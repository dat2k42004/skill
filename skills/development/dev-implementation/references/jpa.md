# Hibernate and JPA

- Check the provider, persistence namespace, owning side of relationships, cascades, orphan behavior and schema tooling before changing mappings. Avoid exposing managed entities as public responses.
- Inspect emitted SQL, projections and query count. Verify lazy access within the intended session boundary. Check paging with collection fetches for duplication or in-memory filtering.
- Exercise flush and commit with real constraints in an isolated database. Clear or reopen the persistence context to check stored state. Test stale writes from a second session and verify whether bulk operations participate in version checks.
