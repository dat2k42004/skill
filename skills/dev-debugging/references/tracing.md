# Trace the first invalid value

### 1. Observe the symptom
Capture the exact failure and smallest reproducible input on isolated data.
### 2. Find the immediate cause
Locate the failing operation and compare its actual arguments with its contract.
### 3. Identify the caller
Find the call site and the value it supplied. Record file and line.
### 4. Follow the value back through the call stack
Repeat for each caller, checking conversions, defaults, shared state and initialization order against a passing example.
### 5. Find the original trigger
Identify the first violated invariant. For example, a fixture read before setup supplied an empty directory name. Prove the link with a focused reproducer. Correct the producer only if authorized.

## Adding stack traces
If the chain is unclear and instrumentation is allowed, capture a temporary stack at the boundary with redacted input shape and a test identifier. Collect it from the isolated test's error stream. Compare the first differing frames, caller lines and recurring inputs. Remove only your instrumentation and rerun the reproducer.
