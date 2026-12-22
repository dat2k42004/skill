# Compare dataset contracts

- Pin producer, owner, contract version, effective interval and each supported reader. Record grain, stable key, unit and scale, null versus absent, event and ingestion clocks, time zone, delete semantics and approved precedence for equal versions.
- Return a compatibility table with writer version, reader version, field or semantic change, concrete input, expected interpretation, evidence, impact and required action per reader. Include downstream joins, exports and aggregates.
- Test old readers on new samples and the reverse during rollout. An optional field may break a strict reader. A money column changing from units to thousands breaks unchanged readers even with identical types.
- For breaks specify transition order, parallel version or approved adapter, reconciliation gate, cutover owner, fallback and retirement evidence. Keep review read-only and leave unresolved precedence pending.
- Specify row shape, key normalization and collisions, numeric types and bounds before conversion. Distinguish absent, invalid, non-finite, unknown, zero and explicit delete according to the approved contract. Apply the same domain checks to adjudication.
