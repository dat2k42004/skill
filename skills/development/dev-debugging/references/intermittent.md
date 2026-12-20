# Isolate an intermittent failure

- Record the exact signature, attempts and failures. Bound the run count and total time. Hold the build, fixture, seed and clock stable. Compare one failing run with a passing one.
- For suite-only failures compare the test alone, after the suspect predecessor and in reversed order. Check unreset globals, shared data, caches, pending tasks and cleanup. For environment-only failures compare resolved versions, flags, time zone and resource limits without exposing secrets.
- For timing issues synchronize on observable events and use bounded waits. Separate a stale assertion from an actual race. An arbitrary delay can mask the bug. Recheck without probes that could alter scheduling.
- Report frequencies under comparable conditions. A passing retry alone cannot demonstrate a fix. Preserve existing assertions until the contract establishes what should change.
