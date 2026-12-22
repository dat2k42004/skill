# UI and contract integration

Use for affected screens and client requests.

- Locate the project's component library, request client, state owner and API contract. Check missing fields, nullable values, error responses and cancellation. Keep permission enforcement on the server.
- Exercise loading, empty, success, denial, failure and retry. Check that an older response cannot replace a newer selection. Prevent repeated submission while pending when required.
- Verify keyboard navigation, focus after error, accessible names and narrow layouts. Use existing component tests and a real browser for relevant journeys when available. Distinguish simulated responses from evidence against the actual API.

- Identify the cache owner and scope keys by account and query. Invalidate affected views after mutation, discard late responses after identity changes and restore the prior snapshot on failed optimistic writes. Verify persisted state after retry and reload within the requested scope.
