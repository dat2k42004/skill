# Challenge the remedy separately

- Separate the symptom, desired business outcome, suspected cause and proposed change. Test the proposal against the failing example and a valid control. Check permissions, existing callers, data invariants, compatibility and retry behavior as relevant.
- Support a justified proposal with evidence. If unsafe, show a concrete counterexample and the smallest safer alternative with its trade-off and regression check. If the evidence cannot discriminate, name the missing check. Never invent an objection.
- A flawed remedy cannot dismiss a real defect. A plausible remedy cannot prove one. Surface any change to an approved rule for a separate business decision. Leave implementation and commitments out of triage.
