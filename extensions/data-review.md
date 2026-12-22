# Review pipeline evidence only

- Stay read-only. Never trigger a schedule, replay, refresh or repair. Match source snapshot, target cutoff, time zone, grain, keys and contract versions. Check independent row differences including equal totals, rejects, late corrections and deletes.
- Require evidence of a durable write before cursor advancement and safe retry after commit. Inspect overlapping backfill and scheduled writers for partition conflicts and progress regression. Report the missing proof and affected consumers when recovery remains unverified.
- Check that validation cannot exhaust a one-pass input before writing. Require coverage of every predecessor before advancing progress and a scoped hold with an approved path to replay. Check snapshot versus history semantics before interpreting write counts.
- Ingestion progress alone cannot approve publication. Require complete source evidence, affected keys across streams, applied decisions and same-cutoff reconciliation. Report any published version needing revalidation and the missing release evidence.
