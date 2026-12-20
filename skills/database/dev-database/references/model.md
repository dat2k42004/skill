# Choose a model for the approved use

- Write one sentence defining what one row represents before selecting keys. Include source identity, tenant, event or snapshot time and correction policy. Trace one example from source to report. Keep incompatible grains separate.
- For a dimensional mart choose event or snapshot facts, dimensions, key strategy and which measures can be summed across time. Resolve late dimensions and historical changes by the approved effective interval. Check overlaps and fan-out before aggregating.
- For Data Vault map stable business keys to hubs, relationships to links and descriptive history to satellites. Preserve record source, load time and business effective time separately. Check identity across sources, replay and the path from history to a point-in-time mart.
- Respect an existing architecture. For an open choice compare query simplicity and freshness with lineage, multi-source change, join cost and operational overhead. The two models can serve different layers. Return grain, keys, relationships and a test for double counting.
