# Verify provider behavior

- Check persistence namespace, provider version, owning side, identifier generation, version column and session lifetime. Compare SQL at flush and commit. Check entity equality and cascading deletes with real mappings.
- Measure statement counts across lazy access, entity graphs, batch fetching or projections. Check provider warnings for collection fetch joins with limits and verify pagination occurs in SQL.
- Verify driver batching with the chosen identifier strategy. Check stale managed entities after bulk updates. Do not enable automatic schema generation or change dependencies for this check.
