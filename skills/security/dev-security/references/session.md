# Manage session and token lifetime

- Follow the project's authentication scheme. Use maintained middleware for validation. For signed access tokens verify authenticity, allowed algorithm, issuer, audience, purpose, validity window and required permissions. Decoded claims alone do not establish identity.
- Apply approved idle and absolute lifetimes. Renew session identifiers after authentication and privilege changes. For cookies check Secure, HttpOnly, appropriate SameSite and scope, plus request forgery protection where needed.
- Trace refresh, logout, revocation and permission changes across clients and services. State any remaining validity window. Use synthetic sessions to check expiration and revoked access. Never put tokens in URLs, logs or reports.
