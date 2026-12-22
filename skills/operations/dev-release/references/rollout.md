# Release checklist

1. Record revision, version, artifact digest, dependencies, feature flags and approved scope. Use the project's packaging command when requested. Exclude credentials and local datasets.
2. Build a matrix for actual environments with target, artifact, configuration differences, permissions, migration state, health, smoke results, time, owner and evidence. Keep planned, built, deployed and verified distinct.
3. Check evidence of reader compatibility, backfill reconciliation and recovery. Only rehearse migrations, backfills or rollback when each action is explicitly requested on an isolated target. Specify backups, restore validation and a forward repair for incompatible schema changes.
4. Define staged rollout, observation window, service indicators, stop threshold and recovery owner. Verify a successful journey and a failure case per authorized target. Stop promotion on a failed gate and report outstanding checks.

## Example decision record

Illustrative policy only. Replace every value with approved project rules. D represents one verified digest. The orders team owns flag F until all readers have switched, the recovery window closes and removal is approved.

| Stage / digest | Cohort / flag | Approver | Window / minimum eligible operations | Remaining budget | Decision | Evidence to collect after action |
|---|---|---|---|---|---|---|
| Test D | internal / F off then on | test lead | one suite / both paths | separate test allowance | hold on any incompatible read or write | read-back on both versions, failed-write isolation |
| Canary D | 5% / F on | release lead | full 15 min / 1,000 | positive required | propose increase only below 1% final failures with compatibility and approval | observed digest, cohort, operation counts, budget and journey results |
| Next D | approved larger group / F on | release lead | fresh 15 min / 1,000 | recheck positive | hold until gates pass again | compare control, error rate and smoke results |
| Recovery D | affected group / F off if safe | incident lead | immediate safety check / both paths | record actual | freeze increases, restore safe behavior | verify writes, read-back and reconciled counts |

3/1,200 = 0.25% clears only the rate gate. 12/1,200 = 1% blocks. Wait on 0/80 or incomplete telemetry. Exhausted budget blocks even at zero errors. Record the approval separately from execution authority.

If the previous binary cannot read the new schema, exclude binary rollback. Disable F only if both paths can safely read and write current data. Otherwise have the incident lead authorize a compatible forward repair and verify old and new records before resuming. For packaging alone stop at the digest and mark undeployed.
