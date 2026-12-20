# Audit behavior coverage

- Stay read-only. Inventory the requested surface and its tests, including shared, generated and parameterized cases. Prioritize high-impact paths. State the scope inspected and what was only surveyed. Do not run commands that mutate project files.
- Trace each risk from rule or changed path to the actual assertion. Identify stale expectations, missing negative paths, skipped cases, assertions on mocks alone, shared setup leakage and tests that would pass if the effect were removed. Use the quality aid for doubtful assertions.
- For each gap cite evidence, impact, confidence, smallest reliable test level and concrete input and expected outcome. Distinguish confirmed gaps from areas you could not inspect. A line coverage percentage cannot prove behavior.
- Do not generate files, create issues, install tools or start fixes. Report existing protection as well as gaps.
