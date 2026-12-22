# Pipeline plan

- Identify source revision, test gates, runner privileges, artifact identity and dependency provenance. Separate build, verification, promotion and recovery.
- Prefer promoting the same immutable artifact. If configuration requires separate builds, record per-target hashes and reconcile differences.
- Specify approval owners, secrets by reference, concurrency and cancellation behavior. Use isolated rehearsals for failure propagation and rollback. No implicit publishing.

Pass the gate evidence, target, revision and digest to the named approver. Invalidate approval on changes. Serialize promotions per environment and recheck the active revision under the lock. Discard superseded queued work and wait for an active deployment to reach a known safe state before releasing its lock.
