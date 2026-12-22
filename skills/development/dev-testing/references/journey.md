# Check an affected browser journey

- Use the smallest useful layer. A static label normally needs only a component assertion. Keep design-only work read-only. For authorized E2E checks isolate accounts, browser storage and deterministic fixtures. Identify mock responses separately from an isolated real API.
- Hold an old request, switch accounts, then resolve it. Assert no prior user's data appears in the DOM or new cache. Reject a pending save and check rollback, recoverable error, retry and reload against durable state.
- Wait for observable user states instead of sleeps. Check focus, keyboard recovery and effect count. Clear only owned fixtures and redact failure artifacts.
