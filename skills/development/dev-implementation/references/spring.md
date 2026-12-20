# Java Spring Boot

- Inspect the build and active configuration for Java, Boot version, actual web stack, persistence technology and test conventions. Reuse existing injected services and request models. Do not switch starters or persistence stacks.
- Verify binding and validation through the configured controller and error advice. Check the actual JSON payload, including absent fields and failure format.
- Where transaction behavior relies on proxies, exercise the injected bean and check for self-invocation or an ineffective annotation. Confirm the transaction manager and rollback policy. Use existing project tests to verify wiring and failed writes.
