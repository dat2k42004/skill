# Verify identity and enforce policy

- Use the project's established identity provider and maintained authentication middleware. Identify the verified human or service principal. Reject missing or invalid identity on protected paths. Never substitute a request field or a permissive default.
- Resolve action, resource, allowed fields and current permissions on the server. Deny by default. Apply the same policy across alternate routes, bulk operations and background handlers before reading protected data or producing effects.
- Follow approved sign-in, recovery and step-up policies. Avoid disclosing account existence. Verify an allowed action, an unauthenticated request and an authenticated but unauthorized one.
