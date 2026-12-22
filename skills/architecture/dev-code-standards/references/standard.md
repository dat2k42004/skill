# Learn a scoped baseline

Start from approved standards, module instructions, formatter and lint settings, build manifests, architecture tests and CI. Separate checks that fail the build from advisory warnings. Trace a maintained feature from entry to persistence, failure path and tests. Compare another representative example and look for counterexamples. Exclude generated, vendor, deprecated and experimental paths. A single example is a lead, not a rule.

For a full baseline cover each applicable topic below. For narrower work fill only the requested gaps. Record unknowns and inapplicable areas explicitly. Never invent names, tools, thresholds or a preferred framework.

- **Structure and naming** — map package, module and layer placement and allowed dependency directions. Capture real names for classes, methods, variables, tables, columns, keys, constraints and indexes. Keep different stacks and scopes separate.
- **Responsibilities** — locate mapping, input validation, authorization, orchestration, domain invariants, data access and response shaping. Specify which components must not take on those duties.
- **Dependencies and reuse** — identify approved versions, injection and public entry points, shared components and their owners. Check existing reuse before adding dependencies or extracting shared code. Record restrictions on cycles, internal imports and cross-module writes.
- **Failures** — trace invalid input and domain errors to exception handling, stable error responses and logging. Identify where errors propagate, where to log once, correlation fields and data to redact.
- **Transactions** — capture the owner, begin and commit points, coordination of writes, isolation, conflict and retry policy, rollback triggers and treatment of external effects. Verify against actual configuration.
- **SQL and migrations** — identify query location, parameter binding, filters, limits and naming. Trace the migration runner, file ordering, history policy, compatibility, backfill, verification and recovery on isolated data.
- **Testing** — distinguish unit from integration locations, names, fixtures, doubles, real dependencies, isolation, cleanup and runner commands. Include failure paths and how architecture boundaries are checked.

Reference existing authoritative documents instead of copying them. Report learned scope, missing evidence and which checks actually ran. Do not change application code or weaken checks to match the baseline.

Scope each rule by technology, module and path. In a mixed repository verify service and warehouse conventions separately. Java class naming does not govern SQL models without an explicit shared rule.
