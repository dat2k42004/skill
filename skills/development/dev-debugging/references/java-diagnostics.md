# Correlate JVM evidence

- Verify JDK, process identity, resource limits and time window. Start with available metrics, sanitized logs and existing recordings.
- Compare several timestamped thread samples. For high CPU correlate hot threads with repeated runnable stacks. For stalls inspect lock ownership, executor queues, pool saturation and blocked I/O. Compare pause times with GC events and post-collection memory trends. A single sample rarely proves the cause.
- Corroborate with a second signal. Do not attach to live services or expose process arguments, environment or heap contents. For any new local recording confirm authorization, scope, duration, overhead and safe cleanup first. Compare the same measures after a fix.
