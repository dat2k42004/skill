# Trace a database object

- Resolve the qualified object, aliases, version and proposed delta. Trace direct dependencies through views, procedures, functions, triggers and constraints. Follow indirect paths through generated SQL, mappings, batch jobs, transformations, reports and contracts.
- Mark each reader and writer with evidence, owner, expected break and verification. Separate historical migrations and tests from active references. Flag dynamic names, external clients and unsearched catalogs as gaps.
- Return a dependency path and compatible change order. Do not infer safety from an empty search or connect to a database to fill gaps implicitly.
