# Isolate one observable rule

- Choose the smallest stable public function, class or module interface that exposes the rule. State what it can prove and what needs a real boundary. Use normal inputs and observe outputs, errors and externally visible effects.
- Exercise real local logic with deterministic time, randomness and independent state. Replace only uncontrollable dependencies at their public boundary. Model their actual success and failure contracts.
- Derive expected values separately. Avoid private helpers, call order and interaction counts unless externally required. A behavior-preserving refactor should keep the test valid.
