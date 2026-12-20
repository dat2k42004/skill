# Check PostgreSQL semantics

- Confirm server version and installed extensions from project evidence. Review identity generation, domain or enum changes, numeric and timestamp behavior, uniqueness with nulls and JSONB structure against the contract.
- Inspect trigger side effects and function execution privileges. Verify schema resolution, grants and row-level policies under the actual runtime role for each command. Distinguish owner privileges from application behavior. Never grant access as a test.
- Check dependent views and mixed-version clients. Report version assumptions and missing role or plan evidence.
