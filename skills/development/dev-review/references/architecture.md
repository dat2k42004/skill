# Architecture review

- Locate the approved architecture decision, module ownership, dependency rules and scoped exceptions. Compare the affected package, layer and public interface with the approved path.
- Trace imports, runtime wiring, events and data access in both directions. Look for cycles, bypassed interfaces, direct access to another module's storage and business logic leaking into shared code.
- Check consumer compatibility, coupling and responsibility after the change. Show the exact dependency edge and consequence. Separate a documented violation from a design suggestion. An existing deviation is not approval to repeat it.
