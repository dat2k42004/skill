# Exercise a real boundary

- Choose the smallest setup that exercises the risk. For an API use the configured request pipeline including validation, identity, access checks, serialization and error mapping. For persistence check mappings and constraints on an isolated matching engine. Inspect setup hooks first. Run migrations only on explicit request.
- Use synthetic data, unique identifiers and deterministic cleanup. Confirm the target is disposable before writes. Keep real credentials and live services out. Exercise dependency success, malformed response, timeout or unavailability through a controlled adapter or authorized sandbox.
- Verify response, durable state and downstream effects including their absence on rejection. Record which components were real, simulated or unavailable. A mock cannot establish real wiring, provider compatibility or rollback.
