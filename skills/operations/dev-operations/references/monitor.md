# Service monitoring

- Map a user action to request, queue, dependency and storage spans. Correlate with bounded identifiers and redact private data.
- Select latency, traffic, errors and saturation metrics. Bound label cardinality, retention and sampling cost.
- For each alert record user impact, dashboard, owner, first check, escalation and recovery signal. Test notification and missing telemetry handling in isolation.

- For each dataset and partition track latest eligible event, successful ingestion and publication separately with clock sources. Compare source age, ingestion lag, publication delay, counts and reject rate to approved windows. Trace impacted downstream consumers. Distinguish stale output after job success, valid empty holiday intervals and missing telemetry via source calendar and independent heartbeat. Report missing thresholds instead of inventing an SLA.

## Example observation

For a synthetic order submission, allow only bounded metric labels such as service, stage and outcome. Keep duration as a measurement and version in the sanitized log.

```json
{"service":"orders","stage":"commit","version":"v2","outcome":"failure","error_class":"timeout","duration_ms":420}
```

Compare independent fixture receipts with terminal counter deltas for the same cohort and window. Of 1,200 eligible operations, 1,188 succeeded including 30 after retry. Final failure rate = 12/1,200 = 1%. Count attempts separately. Missing counters or unexplained resets mean unverified. Intact counters with heartbeat and confirmed zero traffic mean no sample. In isolation suppress a signal, verify the missing-data notification, restore it and verify clearance. Hand measurements and gaps to the release owner for decisions.

Same zone, same partition: event 09:00 → ingested 09:05 → published 09:40 gives 5 min ingestion, 35 min publication delay and 40 min end to end. Without publication time only the first is known. Check the approved calendar and independent heartbeat before classifying silence.
