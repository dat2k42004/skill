### Step 1: Establish scope
Identify the base and changed behavior, requirements, callers and constraints. Stay read-only.

### Step 2: Review tests first
Map changed behavior to assertions. Identify missing boundary and rejection cases. Explain which realistic regression each test would catch. Do not edit the snapshot to demonstrate it.

### Step 3: Inspect implementation
- Correctness — trace success, empty and invalid inputs, failures, state transitions, retries and concurrent updates.
- Security — check access at the resource boundary, tenant isolation, validation, parameter binding, secrets and sensitive logs.
- Performance — bound repeated queries, loops, memory growth and blocking calls. Distinguish measurements from risks.
- Readability — check names, branching, duplicated logic and whether a simpler implementation preserves behavior.
- Architecture — check public contracts and dependency direction. Use the boundary checklist for cross-module changes.

### Step 4: Validate findings
Check reachable inputs, callers, guards and tests. Separate pre-existing issues from regressions. Rank by severity and impact. Cite file and line, trigger, consequence and a concrete remedy. Report zero findings when appropriate.

### Step 5: Check evidence
Compare required checks with observed runs, reported results and gaps. Flag missing build or test evidence even when the author reports success.
