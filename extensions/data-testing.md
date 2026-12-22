# Test a bounded data change

- For design only, return cases without running anything. Use one existing test cycle and authorized disposable fixtures. Hand-calculate expected keys, versions, units and multiplicities at a fixed cutoff independently of the transform.
- Reverse conflicting same-version payloads. Require the same pending key and no progress without approved precedence. Compare exact duplicates, newer corrections, late events after deletion and moves across partitions.
- Interrupt before write and after commit before cursor save. Reopen independently and replay twice. Assert durable effects per key, target state and progress for both the scheduled run and overlapping backfill. Distinguish injected exceptions from process termination.
- Compare a one-pass input with the same finite list and its reverse. Check physical writes separately from business effects. Leave a gap then fill it, verify the contiguous prefix or source token chain, and test independent work during a dispute plus authorized replay after resolution. Use only applicable schedules.
- Test malformed rows, missing keys, mixed versions, overflow and non-finite amounts on load and adjudication. Contrast zero with explicit deletion. Compare all affected state on rejection, caller rollback, incomplete pages, approved but unapplied decisions and publication after replay.
