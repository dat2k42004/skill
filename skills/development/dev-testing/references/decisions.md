# Cover decisions

- List conditions with their domains and actions including denials, error priority and side effects. Build a row per feasible combination. Mark impossible combinations with the constraint that excludes them. Flag missing or contradictory outcomes.
- Collapse rows only when the omitted condition cannot change any observable result. Cover each distinct rule and overlapping conditions that exercise precedence. For many conditions split independent groups and report untested interactions.
- Map each feasible row to concrete inputs and a case ID. Compare actual actions to the approved table.

Example when ownership denial has priority

| Case | Owner | In window | Result |
|---|---|---|---|
| D1 | No | Either | Deny without refund |
| D2 | Yes | No | Reject as expired |
| D3 | Yes | Yes | Refund once |

Include a non-owner outside the window to check priority. Do not assume this priority in another contract.
