# Protect the API contract

- Identify which operations are public and which require a verified principal. Enforce the allowed methods, content types, size limits and resource policy on every supported route and version. Scope response fields to the caller.
- Apply approved quotas, bounded page sizes, timeouts and retry rules. Preserve authorization on repeated requests and before returning previously stored results. Verify callback origin with the project's supported integration library.
- Use approved secure transport, browser origin policies and request forgery protections appropriate to the authentication model. Keep errors generic and cache behavior appropriate for private responses. Check the actual response and downstream effects on denial.
