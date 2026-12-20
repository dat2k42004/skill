# Retain the regression case

- For a known recurrence validate the trigger and the historical assertion against current requirements. Exercise the real boundary when required. Prefer one durable automated check over duplicate test runs. A past pass cannot establish a changed input.

- Preserve the smallest deterministic failing example, environment and relevant sequence from the defect. Name the broken rule and link the case to the issue when available. Use a nearby passing control and check the original observable symptom.
- Reuse the same case and evidence during the fix. Keep it in the normal suite and check related callers, adjacent boundaries and existing tests. Report unrelated failures separately.
- If already fixed, verify the current behavior and identify the old defect the assertion would catch. Use existing pre-fix evidence when available. Never undo a fix or claim an unobserved failure. For intermittent failures control timing or seeds and report residual uncertainty.
