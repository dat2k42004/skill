# API and service integration

- Compare the approved contract, handlers and consumers for required fields, nullability, error mapping, compatibility and pagination.
- Enforce access at the resource boundary. Check cross-owner denial with unchanged state and replay after a partial failure.
- Preserve transaction ownership across service and repository calls. Return only the requested fields. Reuse the existing checks for persistence details.
