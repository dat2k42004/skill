# Stage the transition

- Identify old and new readers, writers, data volume, lock impact and actual owners. Trace dependencies before retiring any field.
- Plan compatible expansion, resumable backfill, reconciliation, consumer switch and removal. Define evidence for each transition and a safe stop point.
- Describe isolated rehearsal and recovery for partially migrated data. Require a forward repair when old code cannot read new writes.
