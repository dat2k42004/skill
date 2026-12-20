# Trace a design into the existing code

- Resolve the applicable spec revision, use case, sequence, contract and approved decision for this task. Trace one equivalent working path and its tests. Use actual repository paths and symbols. Mark new symbols as proposed until implemented.
- For each changed rule connect its source ID to actor and preconditions, entry point, class or function and method, branches, data reads and writes, observable outcome and test. Include denied and failure paths. Follow the same flow through a queue or UI only when affected.
- Check that every requested outcome has an owner and every edit serves a rule. Reuse the plan rather than writing another document. Keep unrelated discrepancies out of scope.
- After editing reconcile the mapping with the actual diff. Report missing coverage or conflicts explicitly. A passing build alone cannot establish conformance.

Example of a failure path — UC-7 S2 → `order.py` / `Order.confirm()` → `Inventory.reserve(order)` returns false → status stays pending → `test_no_stock_keeps_pending`. Substitute the actual project symbols and observed result.
