# Audit compliance without edits

- Select applicable IDs and exceptions for the requested modules or changed files. Verify mandatory evidence first. Distinguish pre-existing drift from newly introduced violations.
- Trace import and package edges, injected implementations, public entry points and actual writes. Check forbidden directions, cycles, layer bypasses, cross-owner table access and business logic hidden in shared helpers. Compare observed and permitted paths with file and symbol evidence.
- Check affected validation, exception mapping, logging, transaction ownership, SQL, migrations and tests against the scoped rules. Look for removed assertions, suppressions and disabled checks.
- Use existing authorized lint, architecture or dependency checks when appropriate. Report failures, skips and manual findings separately. Explain which forbidden edge a check detects and its blind spots. Never edit the baseline to make an audit pass.
- Report rule ID, status, location, actual behavior, impact, smallest compliant fix and verification. Separate confirmed violations from advisory differences and unverified risks. INFERRED alone cannot block acceptance.
