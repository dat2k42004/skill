# Trace the impact before a change

- Pin down the exact artifact and proposed delta, including module, schema-qualified object, interface or event version. Record search scope and distinguish active consumers from historical migrations.
- Follow dependencies in both directions. For code inspect imports, runtime wiring, callers, API clients, event consumers and deployment configuration. For data include readers and writers, keys, views, triggers, functions, procedures, ORM mappings and raw queries. Follow chains into jobs, reports, integrations and affected screens.
- For each affected path record owner, evidence, direct or indirect dependency, breakage, severity, transition order and regression check. Flag uncertain dynamic SQL, reflection, runtime configuration and external consumers separately. Give a verification step for each gap.
- Report the risk of mixed versions, permission changes, data loss and recovery limits. State what can proceed, what blocks removal and how to confirm readiness. An empty search cannot establish safety.
