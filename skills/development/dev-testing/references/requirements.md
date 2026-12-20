# Derive cases from requirements

- Select the approved revision. Reuse existing IDs and examples. Trace each in-scope FR to the relevant use case step, actor, preconditions, trigger, main, alternate and exception paths. Include denied actions and forbidden effects.
- For each distinct outcome record a case ID, source, initial state and data, action, expected output and durable effects, test level, existing test or gap. Derive expectations independently of the implementation. Reuse a case for identical rules and retain all source links.
- Check both directions for untested rules and invented behavior. Separate ambiguous or contradictory outcomes, cite both clauses and ask only for the blocking decision. Continue with independent cases.

Example — FR-8 / UC-5 E2 → R3, non-owner submits a refund → agreed denial, balance unchanged and no payment event. Use the actual contract for status and error details.
