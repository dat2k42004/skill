# Isolate one observable rule

- Choose the smallest stable public function, class or module interface that exposes the rule. State what it can prove and what needs a real boundary. Use normal inputs and observe outputs, errors and externally visible effects.
- Exercise real local logic with deterministic time, randomness and independent state. Replace only uncontrollable dependencies at their public boundary. Model their actual success and failure contracts.
- Derive expected values separately. Avoid private helpers, call order and interaction counts unless externally required. A behavior-preserving refactor should keep the test valid.

A mocked refund decision returning “approved” goes green even if the cutoff is wrong. An import error fails before exercising it. Neither demonstrates a failing business assertion. Restore the real decision path, resolve or report setup failure, freeze time and derive eligibility from the approved rule. For a 40-unit refund from zero credit expect balance 40 and one ledger entry even after replay. Confirm a wrong cutoff fails this assertion. Keep one test cycle. Test-only work leaves production untouched. Design-only work writes no files and runs no commands.
