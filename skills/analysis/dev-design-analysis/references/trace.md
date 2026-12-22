# Trace a scenario

Use one row per materially different outcome. Keep the source's identifiers and exact page, section, diagram message or schema field. Use “absent” for missing artifacts, “unreadable” for extraction gaps and “pending” for decisions. Never manufacture a link. Code and test columns may remain unmapped during analysis.

| FR and source | Use case and scenario | Actor, guard and observable result | Design and contract anchors | Code path and symbol | Test and evidence |
|---|---|---|---|---|---|
| Example FR-4 §2 | UC-2 alternative B | Non-owner denied, balance unchanged | Sequence message 3, API 403 | Transfer.authorize | denial test, not run |

For inconsistent sources record both facts, the exact input that distinguishes them, affected consumers, and the decision needed. Preserve unrelated confirmed rows. For diagrams verify direction, multiplicity and branch labels against the original rendering when text extraction loses them. Extend the same table through review.

For business measures pin row grain, currency, unit, time zone and recognition event. Compare an order placed before midnight and settled after midnight against the approved reporting day.
