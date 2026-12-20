# Partition inputs and probe limits

- Divide the domain into valid and invalid equivalence classes by expected behavior. Separate missing, null, malformed, empty and out-of-range values when the contract distinguishes them. Pick a representative per class.
- Identify inclusive and exclusive endpoints, precision, units, rounding and time zone. Test the exact boundary and nearest representable values on each side. For unbounded domains avoid invented maxima. Cover lengths and counts as well as values.
- Hold other inputs valid to isolate each rejection. Add combinations only for interacting rules. Reuse representatives already covered by boundary cases. Assert the reason and absence of side effects.

Example — for integer quantities 1 through 10 use 0, 1, 2, 9, 10, 11. If a quantity may be fractional, derive the step from the approved precision.
