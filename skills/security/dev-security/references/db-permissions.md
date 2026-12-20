# Limit database privileges

- Map each service or worker identity to the required schemas, objects and actions. Separate runtime access from schema migration and administrative ownership. Avoid broad grants as a remedy for application errors.
- Check role inheritance, default grants, privileged procedures, views, row policies and connection reuse against the actual engine. Confirm whether routines run as caller or owner. Preserve application-level access decisions.
- Compare approved grants with effective permissions using supplied evidence or a disposable matching database. Verify allowed operations and denial outside scope with the runtime role. An administrator-only test is insufficient. Do not modify live permissions.
