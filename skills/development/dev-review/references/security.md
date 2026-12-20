# Security review

- Trace the approved access rule from trusted identity through the operation to the resource, tenant and affected fields. Check enforcement on the server before reads, writes and downstream effects, including alternate entry points and background jobs.
- Check validation, parameter binding, least privilege and failure behavior. Inspect what responses, logs, caches and events expose. Consider data minimization, retention and existing protections for sensitive values.
- Check evidence for allowed and denied roles, owners and tenants, including unchanged state on denial. Report the missing control, affected data class and defensive verification needed. Redact values and use only authorized review artifacts.
