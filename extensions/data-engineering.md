# Implement a bounded pipeline change

- Identify the affected model, source contracts, consumers, materialization and checkpoint owner. Record the row grain and key before edits. Reuse the selected data guide.
- Limit changes to the requested pipeline stage. Inspect selectors, hooks and resolved output targets before authorized checks. Never trigger a schedule, shared write or full refresh implicitly.
- Use the existing test cycle to compare the same batch twice, a late correction and a small full reference. Report the first differing key and distinguish compiled SQL from executed evidence.
