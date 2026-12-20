# Bound persistence work per request

- Identify ORM, provider, version, identity mapping, relationship owner, cascades, lifecycle and transaction boundary. Compare generated SQL and parameter types with keys, nullability and tenant scope. Preserve access checks across every fetch.
- Count statements and rows at two list sizes to expose N+1. Compare projections, bounded batch loading and fetch joins for row multiplication, memory and lazy access. For writes verify batching in actual driver traces and flush boundaries. Keep atomicity intact.
- For offset paging check deep-page cost and inserts between pages. For cursor paging define a total order with a unique tie-breaker, null ordering and direction. Encode the full sort tuple, bind scope and filters, validate input and seek strictly after the last tuple. Define behavior for mutable sort keys.
- Page root IDs before loading collections when joins multiply rows. Restore root order. Test tied values, empty collections, boundary cursors, concurrent changes and invalid cursors. Compare concatenated pages to the ordered reference under the promised snapshot.
