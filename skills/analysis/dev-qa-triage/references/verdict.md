# Establish the verdict

1. Capture expected and observed outcomes, requirement revision, build ID, environment, configuration, actor, permissions, test data and steps. Mark missing facts.
2. Trace the affected path and guards. Reproduce on isolated data when possible and compare with a passing control on the same build. A failed reproduction leaves the report open.
3. A reproduced violation of the approved contract is a defect. Matching that contract is expected behavior. A new expectation is a change request. Conflicting approved sources require a decision. Attribute a data or environment issue only when a controlled comparison supports it.
4. Draft a response citing the exact rule and observation, impact, smallest next check and owner. Pass a confirmed defect and reproducer to diagnosis only when requested. Never infer correctness from the existing code alone.
