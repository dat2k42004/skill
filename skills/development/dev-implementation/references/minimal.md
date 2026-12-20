# ASP.NET Core Minimal API

- Confirm the target framework, hosting model and actual endpoint mapping. Follow the existing route group, authorization policies, filters and binding conventions. Do not convert controllers to Minimal APIs.
- Match request validation and the established response and error types. Verify validation is active on this runtime. Keep route names, operation IDs, content types and OpenAPI metadata aligned with the wire contract.
- Exercise the configured pipeline with valid, malformed and forbidden requests. Compare generated API descriptions where available. Do not install another OpenAPI tool.
