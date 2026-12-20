# Work only on an explicitly requested migration

- Documentation and design approval grant no migration permissions. Separate drafting a migration, changing a baseline or snapshot, and running a transition, backfill or rollback. Only perform explicitly requested actions. Check automatic tooling before invoking it.

- Check current schema, mapping, previous migrations, database version and runner. Confirm approved types, defaults, nullability, key and uniqueness scope, checks, references and delete behavior. Identify readers, writers and historic invalid rows.
- When asked to generate a migration, follow project history policy and leave applied files intact. Inspect generated SQL for accidental drops, broad rewrites, blocking locks and unsupported transactional DDL. Report related mapping and snapshot changes outside scope.
- For mixed versions implement only the approved phase. Expand compatibly, reconcile concurrent writes during a bounded resumable backfill, validate the data, then enforce constraints when safe. Defer destructive removal until all consumers have switched and removal is authorized.
- Only with explicit execution permission, rehearse from both an empty database and representative previous state in an isolated store. Test valid and invalid writes, interrupted backfill, old readers and recovery. Verify rollback or forward repair against actual engine behavior. Report pending operational steps. Never run against live data.
