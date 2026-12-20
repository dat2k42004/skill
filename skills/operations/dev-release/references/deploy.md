# Verify release and pipeline permissions

- Map runner identity, artifact origin, approval gate, target and rollback privileges. Separate credentials by environment and use least privilege.
- Check secret references, masked logs, trusted build inputs, dependency lock, artifact integrity, transport configuration, debug settings and recovery access. Record status without exposing values.
- Require evidence that untrusted jobs cannot use deployment credentials. Withhold readiness where a required control is missing. Do not trigger a job or change live permissions.
