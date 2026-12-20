# Choose a system shape

Trace one representative request from identity through rules, data, external effects and failure recovery. Identify invariants, workload, team ownership, release cadence and operational capacity. Separate code organization from deployment. Layers can exist inside modules or services.

For approved architecture, show how this flow fits its boundaries and identify deviations. For an open decision compare the current or simplest viable shape with one or two feasible alternatives.

| Candidate | Evidence favoring it | Cost to check |
|---|---|---|
| Layered application | One team, straightforward flows, shared release and local transactions | A feature may span many layers. Check for shared logic and direct database shortcuts. |
| Modular monolith | Distinct capabilities with shared deployment or strong local consistency needs | Test module boundaries and data ownership. Releases and scaling remain coupled. |
| Independently deployed services | Measured need for separate scaling, failure containment or independent releases, clear owners and mature operations | Network latency, partial failure, access controls, version skew, distributed consistency and on-call load. |

Compare on the same change and load scenario. Assess coupling via shared writes, synchronous calls and coordinated releases, cohesion via rules that change together, complexity via moving parts and failure states, scalability via the first saturated resource and scaling unit, maintainability via edit sites, owners and test isolation. Include security exposure, latency, running cost and reversibility. Cite observations or mark estimates. Avoid invented scores.

Show the chosen call path, allowed dependencies, write and transaction owners, recovery and tests. State the deciding constraint, a rejected option when applicable, and what evidence would justify revisiting the decision.
