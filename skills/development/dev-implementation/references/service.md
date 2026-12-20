# Implement a backend path

- Follow a maintained endpoint and its tests in the same module. Map the following responsibilities to existing components. Do not create one class per responsibility.
- At the entry point bind allowed input, validate structure, derive caller and tenant from verified identity, and check access to the resource. Keep transport details out of domain logic. Reject unauthorized writes before effects.
- In the existing use case enforce business invariants against current state, coordinate persistence and effects, and propagate cancellation. Keep transaction ownership and dependency direction consistent with the approved design.
- Scope reads and writes to the authorized resource using the existing persistence interface. Check affected rows. Map the result to the agreed response without leaking internal fields.
- Exercise the real wiring with a successful call, invalid input and wrong-owner denial. Check returned values, durable state and absence of forbidden effects.
