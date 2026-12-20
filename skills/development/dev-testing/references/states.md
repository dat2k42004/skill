# Exercise state transitions

- Derive the initial, reachable and terminal states and transitions from the approved lifecycle. For each case record source state, event, actor, guard, target state, response and expected effects.
- Exercise valid edges, rejected events, failed guards and attempts to leave terminal states. Check both resulting state and effect count. Verify rejected actions leave protected state intact.
- Include meaningful sequences such as create → cancel → confirm, duplicate delivery, delayed events and recovery after failure. Check intermediate results. Distinguish a permitted self-transition from an ignored duplicate or a rejection by the agreed response and effects.
- Map missing or conflicting edges back to the source. Do not invent transitions from code alone.
