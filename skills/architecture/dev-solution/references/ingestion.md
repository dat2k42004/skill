# Design bounded ingestion and recovery

Return a read-only stage table with owner, input interval, allowed reads and writes, commit evidence, retry policy, stop condition and recovery point. No job execution, cursor changes or schedule activation.

1. Pin the source snapshot or upper bound, stable page order and tie key, rate limit, pagination expiry, delete feed and late arrival policy. Require a verified end signal even for empty input. An empty intermediate page is not completion. Stop on repeated tokens, missing pages, exhausted retries or ambiguous snapshot changes.
2. Identify dependencies, attempt identity, bounded retries and partition writer. For scheduled loads verify the project's cadence and time zone. For a one-time import define the completion boundary without inventing a schedule or backfill.
3. Bind immutable batch identity to source and range. Commit effects and progress together where supported. Otherwise record completion with durable keyed effects and advance only the contiguous verified prefix under one cursor owner. For sequential batches hold gaps. For opaque tokens verify predecessor links. Never infer completion from the largest offset.
4. Before commit retry the bounded batch. On uncertain commit reconcile the batch ledger and target keys first. After commit before progress, safely deduplicate replay. Retain delete versions. Define the approved conflict boundary (key, batch, partition or dataset), decision owner, release evidence and replay procedure. Continue independent work only where permitted.
5. For requested backfills use the approved window and actual writer policy. If runs overlap, separate live progress and serialize writes or fence stale writers. Specify expected per-key differences against the same snapshot, stop criteria and authorized resumption.
6. For confirmed Airflow only, check installed scheduling semantics, DAG loading, dependency edges, retries and interval isolation in a disposable environment. Never import untrusted job code for a design review.
7. Separate durable ingestion progress from publication readiness. Name the approved keys or partitions, source cutoffs and required batches. Check missing ranges, cross-stream disputes, unapplied decisions and independent reconciliation at the same cutoff. Block affected publication until verified replay or explicit supersession. Isolate unrelated scope only by policy. If evidence is missing, report unverified. For late disputes identify affected published versions and consumers for revalidation without rewinding ingestion.

## Example interval plan

Use the actual approved schedule and zone. Pin interval I = [start,end) and snapshot S for all dependencies. No recurring schedule for a one-off import.

| Task / owner | Requires | Retry or stop | Durable evidence |
|---|---|---|---|
| Extract / source reader | I, S and read grant | retry same page within limit, stop on expiry | immutable staged pages and end marker |
| Verify / validator | completed extract | recheck same manifest, hold gaps | accepted key counts and rejects |
| Apply / partition writer | accepted input and current fence | retry aborted batch only | atomic effects and ledger for I, S and batch |
| Publish check / data owner | all contiguous commits | hold mismatches | independent same-cutoff comparison and decision |

For a backfill overlapping live I, serialize writers or issue a new epoch and reject stale epochs inside the write transaction. Keep separate progress. After lost ACK check ledger and target keys before replay. A committed matching batch needs no new effects. Stop on disagreement.
