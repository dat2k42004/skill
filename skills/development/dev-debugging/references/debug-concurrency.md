# Reconstruct competing operations

- State the invariant and map each worker or transaction to reads, versions, lock ownership, waits, writes and commits on a timeline. Compare with a serial control.
- For a suspected deadlock draw waiter → holder edges with resource and lock mode. Seek a cycle or an engine deadlock report and identify any victim. A timeout alone also fits blocking, starvation or pool exhaustion.
- For a race force the suspected interleaving using barriers and bounded waits in isolated independent sessions. Try both orders. Compare stale versions, affected rows, retries, duplicate effects and final state. Include external workers when deciding whether an in-process lock could protect the resource.
- Record the failing schedule and the control. Verify any authorized fix against both without sleeps or probes. Never kill sessions, change production isolation or run unbounded stress tests.
