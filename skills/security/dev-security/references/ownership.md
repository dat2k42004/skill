# Keep resource and tenant boundaries intact

- Bind the active tenant to verified membership or a service grant. Treat a supplied tenant or object ID only as a selection. Check ownership, delegation and explicit administrative exceptions for each operation.
- Scope lookups and writes by authorized tenant and resource. Include nested relationships, joins, list counts, exports and bulk updates. Preserve scope in cache keys, events and jobs. Clear request context on reused workers and pooled connections.
- Use distinct synthetic owners and tenants with overlapping local IDs. Check same-tenant non-owners, cross-tenant access, changed membership and mixed batches against the approved policy. Verify no protected output or unintended writes.
