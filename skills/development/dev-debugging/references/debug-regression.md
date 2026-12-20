# Find when behavior changed

- Establish the approved expectation and a verified passing reference. Record build or revision, configuration, dependency versions, schema and sample input for both sides. Check for intentional contract changes.
- Replay the same focused check in isolated copies with equivalent initial state. Compare outputs, errors, durable effects and relevant timings. For intermittent results compare failure rates. If no old build is available, distinguish recorded evidence from a fresh comparison.
- Vary one difference at a time. Narrow a large range with read-only history and available builds when the signal is reliable and the change is monotonic. Skip inconclusive samples. Do not switch revisions in the user's checkout or modify Git state.
- A suspect change is a lead. Confirm the mechanism with a discriminating control, preserve the original failing case and verify that previously valid behavior still works.
