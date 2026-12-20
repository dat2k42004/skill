# Keep Python changes proportional

- Confirm interpreter, package manager, locked dependencies, type checks and existing conventions. Reuse a standard library function or existing module when it meets the approved requirement.
- Keep validation, domain decisions and I/O independently understandable. Prefer a simple function or composition for a local responsibility. Add no protocol, base class, factory or dependency solely to anticipate another implementation.
- When simplifying, characterize callers, exception types, mutation, iteration order and resource lifetimes first. Remove one real source of complexity at a time. Run focused tests, type checks and the existing formatter in check mode.
