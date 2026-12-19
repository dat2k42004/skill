# Choose controls for changed data paths

1. Identify the data classification, actors, action, session lifetime and owner or tenant boundary. Check authorization server-side at the resource, including background paths.
2. Specify validation of input shape and limits, parameterized data access, context-appropriate output encoding, safe error mapping and request protections appropriate to the authentication model.
3. Check secret storage, sensitive log fields, retention, dependency changes, external response validation and bounded retries. Use approved platform facilities.
4. On isolated fixtures verify allowed access, denial across roles and tenants, invalid input and unchanged state on denial. Tie checks to the project's security baseline or applicable versioned ASVS requirements. Mark unverified controls explicitly.
