# Release checklist

1. Record revision, version, artifact digest, dependencies, feature flags and approved scope. Use the project's packaging command when requested. Exclude credentials and local datasets.
2. Build a matrix for actual environments with target, artifact, configuration differences, permissions, migration state, health, smoke results, time, owner and evidence. Keep planned, built, deployed and verified distinct.
3. Test compatibility of old and new readers, backfill reconciliation and recovery on isolated data. Specify backups, restore validation and a forward repair for incompatible schema changes.
4. Define staged rollout, observation window, service indicators, stop threshold and recovery owner. Verify a successful journey and a failure case per authorized target. Stop promotion on a failed gate and report outstanding checks.
