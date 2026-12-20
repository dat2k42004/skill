# Verify controls through behavior

- Add cases to the existing test plan and test cycle. For each affected rule record the source ID, actor, role, tenant, resource, initial state, operation, expected result and forbidden effects. Include an allowed control and relevant denial cases.
- Use synthetic identities and isolated stores. Check missing or expired identity, insufficient permission, wrong owner or tenant, invalid input and sensitive output where applicable. Verify responses, durable state, events and logs. Distinguish required denial audit entries from forbidden business effects.
- Use real framework wiring for policy enforcement and a matching database role for permission claims. Record what mocks cannot prove. Report command, snapshot, result and missing evidence. A passing status assertion alone cannot establish protection.
