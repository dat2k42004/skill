# Spring Boot

- Check resolved Spring Boot, test modules, JUnit and existing imports before choosing annotations or test doubles. Preserve project versions and conventions.
- Use a plain unit for logic, a web slice for HTTP and validation, a repository slice for queries, or the application context for actual wiring. Include real security configuration when access is the claim.
- Verify database replacement and transaction defaults. Flush and clear to check constraints and mappings. Use a real commit and an independent read for durability. Account for server work outside test-managed transactions and clean its data separately.
