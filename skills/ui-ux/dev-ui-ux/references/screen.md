# Screen specification

1. Describe entry point, actor, goal, primary action and recovery. Sketch content hierarchy and navigation with existing components first.
2. Map each control to its API field, permissions, validation, persistence and feedback. Include initial, loading, empty, success, partial, denied, error and retry states as applicable.
3. Handle stale responses, repeated submission, unsaved changes, focus restoration and small screens. For dense tables plan keyboard navigation, filters, sorting and pagination.
4. Give acceptance checks for the main task and failure path. Mark unresolved API behavior and distinguish target design from observed browser behavior.

- Specify what remains visible while switching accounts, discarding stale responses, pending save, rollback, retry and reload. Never expose a previous account’s cached view. Define focus and error recovery for each failure.

## Orders during an account switch

The account shell owns identity, grants and a request generation. The orders screen owns account-scoped filters, cursor and selected IDs. The grid renders authorized rows and the editor owns its draft. Check list and update permissions separately on the server. Bind list reads to account, permission scope, normalized filters and cursor. Include these in the cache key and match the active generation before applying any success, error or mutation result.

Switch A → B while A is loading. Synchronously invalidate the old generation, clear selection, rows, draft and stale errors, restore B filters and reset paging before rendering B loading. Cancel A where possible. Resolve B first, then A. Record each frame: no A rows or actions after switch, even for A → B → A. A successful empty B shows no orders. Denied B clears cached visibility and offers no edits.

On failed B save restore the last confirmed row, keep only B's draft with field errors and retry after checking the outcome. For unknown completion refetch authorized state before resubmitting. Preserve the same actions and status labels in a narrow list.
