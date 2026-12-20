# Python tests

- Detect the project's runner and configured discovery. Use existing pytest parameterization or unittest subtests with descriptive case IDs. Keep each expected result independent of the function being tested.
- Give each case fresh mutable data and isolated temporary resources. Register cleanup even on assertion failures. Avoid leaking patched globals, environment or clock values between cases.
- For external failures patch where the dependency is looked up and model its real interface. For retry tests supply deterministic outcomes and check the final effect without sleeping. Do not add a framework.
