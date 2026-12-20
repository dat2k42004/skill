# Decide each observable outcome

1. Normalize the report by ID, symptom, affected build and environment, actor, starting state, steps and evidence. Separate QA's expectation from the approved result. Mark material gaps. Split distinct claims, including a correct response with an incorrect stored effect.
2. Trace FR → use case step → scenario or exception → design, API or data rule. Cite exact sections, revision, approval and release applicability. Reuse existing traces. Resolve supersession only from explicit decisions. Missing links stay unknown.
3. Compare the reported build, flags, role and data with the tested context. Check the same action, response, before/after state and downstream effects against a control. Distinguish reported claims, inspected reproduction artifacts and checks run now. State attempts and occurrences.

| Evidence for this claim | Decision |
|---|---|
| No clear applicable approval or conflicting rules | Pending business decision. Cite the competing outcomes and the distinguishing case. |
| Not tested, not reproduced, or only observed in a different context | Open pending evidence. Specify the smallest repeatable check. |
| Verified reproduction violates the approved rule | Confirm a defect within that scope. Root cause remains separate. |
| Verified behavior satisfies the approved rule | State conformance only for the tested outcome. A requested departure is a proposed change. |

Apply both pending reasons if needed. A verified intermittent failure counts even when other attempts pass. A clean rerun alone cannot invalidate contrary evidence. Attribute environment or data effects only after a controlled comparison.

Give impact, severity and priority separately with reasons and uncertainty. Evaluate any remedy independently. Draft concise replies in the user's language using shared evidence once. For QA give build, steps, expected versus observed, verdict and retest or missing artifact. For BA cite the approved rule, business consequence and precise decision needed, if any. State confidence and next owner. Do not promise a fix or invent a decision.
