# Handle exceptions and partial completion

- Separate invalid input, permission denial, domain conflict, transient failure, timeout, cancellation and unknown faults. Preserve the original cause and stack. Catch specific failures where recovery or translation is possible. Release resources on every exit.
- Follow the existing error contract. Log at the owning boundary with safe correlation data. Avoid duplicate logging, swallowed errors, sensitive details and blind retries. Propagate cancellation according to the runtime.
- Honor the agreed batch policy. For all-or-nothing work roll back the unit. For approved partial success isolate each unit, report stable item outcomes and resume only unfinished work. If unspecified and the result would differ, resolve the decision first.
- Inject a failure mid-write and another after commit but before delivery. Assert persisted state, caller-visible error and recovery behavior. Distinguish safe retry from uncertain completion or compensation.
