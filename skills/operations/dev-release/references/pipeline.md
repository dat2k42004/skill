# Pipeline plan

- Identify source revision, test gates, runner privileges, artifact identity and dependency provenance. Separate build, verification, promotion and recovery.
- Prefer promoting the same immutable artifact. If configuration requires separate builds, record per-target hashes and reconcile differences.
- Specify approval owners, secrets by reference, concurrency and cancellation behavior. Use isolated rehearsals for failure propagation and rollback. No implicit publishing.
