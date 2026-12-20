# Minimum backend checklist

- Identify the actor, operation, protected data and trust boundary. Verify identity and session validity. Enforce action, resource ownership and tenant scope on the server before effects.
- Validate allowed fields, types and bounds. Bind SQL values. Check the runtime identity has only necessary database access.
- Limit API exposure and sensitive outputs. Keep secrets out of code, responses and telemetry. Review changed direct and transitive dependencies.
- Pair an allowed case with relevant denial and invalid-input cases. Verify protected state and external effects remain unchanged on refusal. Record what was actually checked.

For identity or privilege changes, shared tenant storage, financial operations, sensitive exports or project-designated critical paths, trace the flow and include explicit security tests in the main plan. Report each required control as verified, failed or unverified, with evidence and owner for gaps. Keep routine checks concise.
