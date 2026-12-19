# Project engineering contract

1. For each rule record ID, scope, source, required behavior, compliant example, violation, enforcement command and approved exceptions. Derive thresholds from CI, stated targets or measured baselines.
2. For backend work trace one reference slice. Specify where request mapping, validation, identity, resource authorization, use-case orchestration, domain invariants, transactions, query limits and response mapping belong. Define naming, dependency injection, error/log redaction, cancellation, retries, migration and test placement.
3. Require a concrete reason and an approved scope change for a new dependency, abstraction, shared utility, layer, schema or public contract. Keep business behavior explicit. Reject unrelated cleanup and disabled checks.
4. Attach existing formatter, import rules, architecture tests and CI commands. Identify manual checks separately. Demonstrate how a disallowed dependency would be caught. For audits report rule ID, location, impact, minimal correction and verification.
