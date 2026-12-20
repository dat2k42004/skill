# Minimize sensitive data

- Identify protected fields and authorized purposes. Limit reads, writes, serialization, exports and messages to necessary fields. Use explicit response projections and project-approved storage and transport protections.
- Trace success and failure paths through logs, traces, audit events, queues, caches and temporary files. Keep correlation metadata without credentials, raw payloads or unnecessary personal details. Match retention and deletion obligations.
- Verify with synthetic sentinel values that restricted fields stay out of unauthorized responses and telemetry. Check that approved audit events still identify the action and outcome. Record only redacted evidence.
