# Review a design against its constraints

- For each material approved rule cite its source and compare the proposed and observed paths separately. Mark compliant, violated or unverified. A design diagram alone cannot establish runtime compliance.
- Challenge the strongest assumption with a concrete failure or change scenario. Try a second writer, a stale client, a denied caller, a slow dependency or a partial deployment. Show where the invariant first fails.
- Trace coupling and cohesion through callers that repeat coordination, cycles, shared writes and scattered changes. Check complexity, maintainability and scaling under the same scenario. Test whether removing an abstraction spreads knowledge back across clients.
- Rank findings by consequence and evidence. For each give the affected path, counterexample, impact, smallest compliant correction and a check that would disprove the finding. Separate required fixes, optional improvements and approval questions. If no issue is supported, report coverage and remaining uncertainty.
