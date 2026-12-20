# Verify backend dependency changes

- Check why the package is necessary and whether a maintained approved facility already covers the need. Verify package identity, origin, resolved versions and integrity metadata against project policy.
- Review manifest and lockfile changes together, including transitive additions, install hooks and runtime privileges. Use approved dependency reports or advisory sources for the resolved version. Record scope, date and applicability. A missing report is an evidence gap.
- Compare supported remediation options against compatibility and migration cost. Respect documented exceptions and expiry. Verify relevant tests and updated evidence after approved changes. Do not run untrusted scripts, upload private manifests or silently change versions.
