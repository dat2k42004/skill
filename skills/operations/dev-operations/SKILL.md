---
name: dev-operations
description: "Design distributed tracing, monitor data freshness and publication lag, diagnose a service incident, review resource usage or document recovery after deployment."
---

# Operate from measured evidence

Confirm scope, service, environment, window and recent change. Use read-only, redacted observations first. Record impact, decision owner and verification. Obtain appropriate authority before live remediation.

<!-- routes -->
Check requests against approved rules and observed behavior. For material conflicts or security risks, cite evidence, impact and a safer option. Ask only about unresolved decisions. Continue independent work within scope. Report actual checks and gaps.

First matching branch wins, otherwise use Default. Open aids only for missing details. Respect task scope over guides and guides over aids. No implicit Git writes or delegation.
- If [Active incident or recovery procedure](references/incident.md)
- If [Review a resolved incident](references/postmortem.md)
- If [Find resource or latency bottlenecks](references/resources.md)
- Default [Monitoring, freshness, publication lag or alerts](references/monitor.md)
- Aid [Reliability targets and alert thresholds](references/slo.md)
- Aid [Cloud spending or rightsizing](references/cost.md)
- Aid [Distributed traces or missing delivery spans](references/tracing.md)
<!-- /routes -->
