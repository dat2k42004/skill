**Detection.** Decompose before specifying when a single requirement bundles several independently testable capabilities:

- The requirement names distinct capabilities with their own consumers or data (e.g. identity, billing, notifications, reporting)
- Acceptance criteria cluster into groups that could ship and be verified separately
- One capability could be cut or replaced without rewriting the others' requirements

## Split the specification

- Propose a map with stable module ID, responsibility, consumers, dependencies and delivery order. Resolve cycles by inspecting the shared boundary. Keep tightly coupled requirements together.
- Confirm disputed boundaries before detailing dependent work. Assign each cross-module contract to a provider and reference it from consumers.
- For each module in dependency order, give its objective, exclusions, inputs, outputs, error outcomes and independently testable acceptance cases. Trace each original requirement to a case. Flag gaps and duplication. Return the map and scoped sections without creating files unless requested.
