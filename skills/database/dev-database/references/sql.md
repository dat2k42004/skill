# Establish result semantics before tuning

- Define expected rows and grain for a small example. Use explicit columns, bind values and allowlist dynamic identifiers. Apply tenant and authorization predicates to every participating source.
- State join cardinality and unmatched-row behavior. Check outer join filters, nulls and empty sets. Use named CTEs for distinct stages. Aggregate each many-side to the intended grain before joining independent collections. Verify counts and sums after each stage.
- For window functions specify partitions, ordering, tie behavior and frame. Distinguish retaining rows from grouping. Check duplicate timestamps, nulls, missing groups, rounding and date boundaries.
- For DML identify target keys with an equivalent read, verify expected affected rows, concurrent changes, uniqueness and replay. Define failure handling before any authorized fixture run. A request for SQL text authorizes no execution.

## Worked finding on synthetic orders

High impact at the second join in the totals report. For T1 order A with items 40 and 60 and payments 30 and 70, each item matches twice. This faulty read produces four pairs and reports goods of 200.

```sql
SELECT i.tenant, i.order_id, COUNT(*) AS pairs, SUM(i.amount) AS goods
FROM items i JOIN payments p
  ON p.tenant = i.tenant AND p.order_id = i.order_id
WHERE i.tenant = :tenant
GROUP BY i.tenant, i.order_id
```

Bind the authorized tenant. Reduce each collection to one row per order first. Here amounts are non-null integer cents and absent collections count as zero. Unknown amounts would need a different policy.

```sql
WITH goods AS (
  SELECT tenant, order_id, SUM(amount) AS total
  FROM items WHERE tenant = :tenant GROUP BY tenant, order_id
), paid AS (
  SELECT tenant, order_id, SUM(amount) AS total
  FROM payments WHERE tenant = :tenant GROUP BY tenant, order_id
)
SELECT o.tenant, o.order_id, COALESCE(g.total, 0) AS goods, COALESCE(p.total, 0) AS paid
FROM orders o
LEFT JOIN goods g ON (g.tenant = o.tenant AND g.order_id = o.order_id)
LEFT JOIN paid p ON (p.tenant = o.tenant AND p.order_id = o.order_id)
WHERE o.tenant = :tenant
```

Hand-derived expectations per separate tenant read. Compare the entire row multiset, including unpaid orders.

| Tenant / order | Items | Payments | Expected goods / paid |
|---|---|---|---|
| T1 / A | 40, 60 | 30, 70 | 100 / 100 |
| T1 / B | 25 | none | 25 / 0 |
| T2 / A | 9 | 8 | 9 / 8 |

Change T1/A items to 50 and 50. Expect 100 again. SUM(DISTINCT amount) loses a valid line and returns 50. Inspect aggregate memory and reads before choosing this rewrite at scale.
