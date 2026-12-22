# Minimize sensitive data

- Identify protected fields and authorized purposes. Limit reads, writes, serialization, exports and messages to necessary fields. Use explicit response projections and project-approved storage and transport protections.
- Trace success and failure paths through logs, traces, audit events, queues, caches and temporary files. Keep correlation metadata without credentials, raw payloads or unnecessary personal details. Match retention and deletion obligations.
- Verify with synthetic sentinel values that restricted fields stay out of unauthorized responses and telemetry. Check that approved audit events still identify the action and outcome. Record only redacted evidence.

- Trace classification, allowed fields, service identity, tenant filters, retention and deletion per hop through staging, logs, rejected rows, backups and exports. Require project policy for each exception. In isolated checks seed synthetic markers. Verify authorized fields and absence in unauthorized tenants, exports and diagnostics. Report affected surfaces without copying sensitive values.
