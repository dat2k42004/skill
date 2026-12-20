# Handle secrets by reference

- Use the approved secret provider or workload identity. Scope access to the component and environment. Keep actual values out of source, configuration examples, fixtures, diagnostics, exception text and command history.
- Check missing or unavailable secrets fail safely without a shared fallback. Account for expiration, refresh and rotation without logging credential values. Verify with a disposable provider or dummy values.
- For suspected disclosure stop propagation. Report only a safe location and the responsible owner. Follow the approved incident process for revocation and replacement. Never test a discovered credential.
