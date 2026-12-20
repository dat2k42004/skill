# Reconcile a comparable population

- Fix the same snapshot or watermark, tenant, time zone, interval, currency and grain on both sides. Apply approved transforms and exclusions to the expected side. Record source, accepted, rejected and pending rows. Treat incompatible snapshots as inconclusive.
- Compare counts and totals by partition first. Check null keys and duplicates on each side before joining. For non-unique grain compare multiplicities of each full row or use an approved matching rule. Never pair arbitrary duplicates.
- Compare keys both ways with anti-joins, then compare matched columns with null-safe semantics, approved precision and tolerances. Report missing, extra, duplicate and changed counts separately. Equal sums or checksums cannot establish equality.
- Trace the first divergence to a batch, join or rule. Give masked examples, affected totals and the smallest repeatable check. Label sampled or incomplete coverage. Keep repairs outside reconciliation.
