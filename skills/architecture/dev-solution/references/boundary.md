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

## Create order under a single modular application ADR

API adapter authenticates and maps the request → Orders use case checks scope and positive quantities → repository port stores order and unique (tenant, request key) → use case commits before responding. Adapters depend inward on application ports. Domain rules import neither HTTP nor ORM. Keep one deployment.

For local persistence stop there. Only when durable publication is required consider inserting an outbox record in that same commit. A separate dispatcher retries with a stable event ID. Consumers deduplicate after lost broker ACKs. Budget for backlog monitoring, replay and retention. Sending only after commit without a durable record can lose the event on a crash. On lost client ACK look up the original key, return the same order for the same payload and reject conflicting reuse.

In module unit tests use an in-memory repository to show zero quantity stores nothing and a repeated valid request returns one order. Adapter integration tests must separately prove concurrent uniqueness and rollback of both records on the target database. Broker tests must demonstrate one downstream effect after redelivery. Mark either boundary unverified if unavailable.
