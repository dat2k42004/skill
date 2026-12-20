# Execute one authorized plan task

1. Match the task ID to its source, dependencies, allowed paths, steps and acceptance cases. Verify prerequisites, applicable rule IDs and actual symbols against the working tree. Leave other tasks alone.
2. For each step identify the command and its Expected result (the observable outcome, including any intended failure). Derive missing details from the agreed contract or ask when ambiguous.
3. For behavior changes use the single test cycle from the router. Follow the planned order. Run authorized checks, read output and compare actual vs expected before advancing.
4. On mismatch, distinguish a faulty implementation from an outdated plan. Reproduce and isolate the cause for a code defect. For a plan discrepancy, record a ruling in the response with task ID, evidence, smallest compatible adjustment and consequences. Pause dependent steps for decisions that change scope, contracts or permissions.
5. Recheck affected cases and report each changed rule with its implementation symbol, test and result. Include verification commands, rulings and outstanding checks. Do not infer completion from a diff.
