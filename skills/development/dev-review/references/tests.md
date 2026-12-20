# Test review

- Trace changed outcomes to assertions, including parameterized, shared and integration tests. Check rejection, boundary, failure, state, permission and retry paths affected by this diff.
- Identify the realistic regression each assertion would detect. Check that expected values are independent of production logic. Look for ignored errors, tests asserting mock calls alone, unrealistic doubles, skipped or weakened checks and order dependence.
- Check observables beyond the response, including durable state and absence of forbidden effects. A coverage percentage cannot prove behavior.
- Cite the changed path and test evidence. Distinguish confirmed gaps from uninspected areas. Suggest the smallest reliable test with input and expected result. No edits or mutation testing.
