# Implement and measure database access

- Match the actual engine, ORM and existing access boundary. Bind values as parameters, allow only known identifiers, and preserve authorization, tenant predicates and null semantics.
- Project required columns, bound result sets and use deterministic order with a unique tie-breaker for paging. Check joins for missing or multiplied rows. Count statements for a representative list to catch per-row queries.
- For performance changes compare the same inputs, results, plans, row counts and latency before and after on authorized disposable data. Check whether a plan command executes the statement. Never infer that a scan is a defect from its name alone.
- Justify indexes from observed access patterns, selectivity, storage and write overhead. Keep proposals separate from migration generation and execution. Each requires explicit scope. Report unmeasured effects.
