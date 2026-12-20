# Trace a sensitive backend change

- Inventory actors, service identities, sensitive records, stores and third parties. Trace one request, its background work and its failure path across trust boundaries.
- At each crossing identify who authenticates, who authorizes the action and resource, how integrity and confidentiality are preserved, and what is logged.
- Compare with the last approved design. Track changes in effective permissions, tenant scope and data exposure. Include alternate entry points, asynchronous work and retries.
- Add each required control to the affected task with its source, enforcement point, accountable role and acceptance check. Separate confirmed obligations from proposed protections. Surface unresolved access decisions before dependent changes.
