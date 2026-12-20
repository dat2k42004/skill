# Explain unexpected database state

- Pin engine, schema revision, connection target and transaction context. Compare ORM output with actual SQL, parameter types and sanitized values. Check tenant filters, joins, null semantics, date ranges, precision and ordering. Compare keys and counts after each step to find the first missing or multiplied row.
- Match the exact error code and constraint name to deployed definitions, defaults, triggers and migrations. Distinguish a conflicting row from schema drift. Keep constraints enabled.
- Trace affected rows, connection ownership, isolation, flush, commit and rollback boundaries. On disposable data verify state from a fresh connection after success and failure. Compare source, replica and cache visibility using existing evidence. Separate data already wrong at input from an incorrect write or stale read.
- Never repair live rows as a diagnostic step. Report the minimal dataset and statement that expose the difference.
