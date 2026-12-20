# Resolve web contract details

- For REST follow existing resource naming, method semantics, status codes, error shape, pagination and version negotiation. Distinguish repeatable effects from identical responses.
- For GraphQL check field types and nullability, query versus mutation behavior, pagination, resolver fan-out, authorization and field deprecation.
- Use only the project's protocol. Show a compatibility example and a consumer test before changing a version or removing a field.
