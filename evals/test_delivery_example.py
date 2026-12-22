"""Synthetic delivery and data-boundary counterexamples. No live broker or project data."""
from contextlib import closing
import sqlite3
import unittest


class DeliveryExample(unittest.TestCase):
    def test_T14_ordered_consumer_and_late_account_response(self):
        # Synthetic contract: v1 and v2 are both required, per tenant and order.
        effects, held, cache = [], {}, {}
        active = "A"
        request = (active, 7)
        active = "B"
        for owner, version, payload in [("A", 2, 80), ("B", 1, 50), ("A", 1, 90), ("A", 2, 80)]:
            key = owner, 7
            last = cache.get(key, (0, None))[0]
            if version <= last:
                continue
            held[key, version] = payload
            while (key, last + 1) in held:
                last += 1
                cache[key] = last, held.pop((key, last))
                effects.append((owner, last, cache[key][1]))
        self.assertEqual(effects, [("B", 1, 50), ("A", 1, 90), ("A", 2, 80)])
        self.assertFalse(held)
        visible = cache[active, 7]
        if request[0] == active:
            visible = cache[request]
        self.assertEqual(visible, (1, 50))

    def test_order_commit_and_consumer_ack_loss(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.executescript("""
                CREATE TABLE orders(id INTEGER PRIMARY KEY);
                CREATE TABLE pending(event TEXT PRIMARY KEY, order_id INTEGER);
                CREATE TABLE seen(event TEXT PRIMARY KEY);
                CREATE TABLE effects(order_id INTEGER);
            """)

            def create(interrupt=False):
                with db:
                    db.execute("INSERT INTO orders VALUES (7)")
                    if interrupt:
                        raise InterruptedError
                    db.execute("INSERT INTO pending VALUES ('order-7',7)")

            with self.assertRaises(InterruptedError):
                create(True)
            self.assertEqual(list(db.execute("SELECT * FROM orders")), [])
            create()
            # Relay restarts after producer commit. No effect exists until delivery.
            self.assertEqual(list(db.execute("SELECT * FROM effects")), [])
            attempts = []
            for ack_lost in (True, False):
                event, order = db.execute("SELECT * FROM pending").fetchone()
                attempts.append(event)
                with db:
                    if db.execute("INSERT OR IGNORE INTO seen VALUES (?)", (event,)).rowcount:
                        db.execute("INSERT INTO effects VALUES (?)", (order,))
                if not ack_lost:
                    with db:
                        db.execute("DELETE FROM pending WHERE event=?", (event,))
            self.assertEqual(attempts, ["order-7", "order-7"])
            self.assertEqual(list(db.execute("SELECT * FROM effects")), [(7,)])
            self.assertEqual(list(db.execute("SELECT * FROM pending")), [])
            # Negative control: a broken handler repeats the effect despite one order.
            db.execute("INSERT INTO effects VALUES (7)")
            self.assertEqual(list(db.execute(
                "SELECT order_id FROM effects GROUP BY order_id HAVING COUNT(*)>1")), [(7,)])

    def test_same_type_and_optional_field_can_break_old_readers(self):
        # Fixed old consumer interprets values as whole units, with a closed field set.
        def old_reader(row):
            if set(row) != {"amount"} or type(row["amount"]) is not int:
                raise ValueError("unsupported wire shape")
            return row["amount"]

        self.assertEqual(old_reader({"amount": 80000}), 80000)
        self.assertNotEqual(old_reader({"amount": 80}), 80000)  # thousands
        with self.assertRaises(ValueError):
            old_reader({"amount": 80000, "note": None})

    def test_synthetic_markers_detect_leaks_per_surface(self):
        markers = {"A": "FAKE_A_017", "B": "FAKE_B_028"}
        allowed = {"staging-A": {"A"}, "export-A": {"A"}, "export-B": {"B"},
                   "log": set(), "reject": set()}

        def leaks(outputs):
            return {(surface, tenant) for surface, value in outputs.items()
                    for tenant, marker in markers.items()
                    if tenant not in allowed[surface] and marker in value}

        clean = {"staging-A": markers["A"], "export-A": markers["A"],
                 "export-B": markers["B"], "log": "batch 7", "reject": "invalid"}
        self.assertEqual(leaks(clean), set())
        for surface, tenants in allowed.items():
            for tenant in markers.keys() - tenants:
                self.assertEqual(leaks({**clean, surface: clean[surface] + markers[tenant]}),
                                 {(surface, tenant)})


class ParityExamples(unittest.TestCase):
    """Independent synthetic expectations, no runtime policy or live alerting."""

    def test_terminal_counts_and_release_gate(self):
        from fractions import Fraction
        # Last attempt per operation. A retry can turn a failed attempt into success.
        def measure(events, heartbeat=True):
            if events is None or not heartbeat:
                return "unverified"
            outcomes = dict(events)
            if not outcomes:
                return "no sample"
            return len(outcomes), Fraction(sum(not ok for ok in outcomes.values()), len(outcomes))

        def gate(sample, minutes=15, budget=1, compatible=True, approved=True):
            if not compatible or not approved or budget <= 0:
                return "block"
            if isinstance(sample, str) or minutes < 15 or sample[0] < 1000:
                return "wait"
            return "propose" if sample[1] < Fraction(1, 100) else "block"

        def attempts(failed, total=1200, retries=30):
            return ([(i, i >= failed + retries) for i in range(total)]
                    + [(i, True) for i in range(failed, failed + retries)])

        high = measure(attempts(12))
        low = measure(attempts(3))
        self.assertEqual(high, (1200, Fraction(1, 100)))
        self.assertEqual(low, (1200, Fraction(1, 400)))
        self.assertEqual(measure(attempts(5, 250, 17)), (250, Fraction(1, 50)))
        self.assertEqual(gate(high), "block")
        self.assertEqual(gate(low), "propose")
        for condition in (dict(budget=0), dict(approved=False), dict(compatible=False)):
            self.assertEqual(gate(low, **condition), "block")
        self.assertEqual(gate(low, minutes=14), "wait")
        self.assertEqual(gate(measure(attempts(0, 80))), "wait")
        self.assertEqual(measure(None), "unverified")
        self.assertEqual(measure([], False), "unverified")
        self.assertEqual(measure([]), "no sample")
        self.assertEqual(gate(measure(None)), "wait")

        # In-memory receiver. Alert on the terminal rate independently of release approval.
        inbox = {"orders": [], "other": []}
        active = set()
        for minute, events in [(15, high), (30, low), (45, measure(None)), (60, low)]:
            current = set()
            if events == "unverified":
                current.add("signal")
            elif events != "no sample" and events[0] >= 1000 and events[1] >= Fraction(1, 100):
                current.add("rate")
            for rule in sorted(current ^ active):
                inbox["orders"].append((minute, rule, "open" if rule in current else "resolved"))
            active = current
        self.assertEqual(inbox["other"], [])
        self.assertEqual(inbox["orders"], [(15, "rate", "open"), (30, "rate", "resolved"),
                                           (45, "signal", "open"), (60, "signal", "resolved")])

    def test_freshness_and_empty_partition_replay(self):
        def lag(event, loaded, published):
            return (loaded - event, None if published is None else published - loaded,
                    None if published is None else published - event)
        self.assertEqual(lag(540, 545, 580), (5, 35, 40))
        self.assertEqual(lag(540, 545, None), (5, None, None))
        target = {1: [("K", 40)], 2: []}
        snapshot = [(2, "K", 40)]
        for _ in range(2):
            for day in (1, 2):
                target[day] = [(key, cents) for date, key, cents in snapshot if day == date]
            self.assertEqual(target, {1: [], 2: [("K", 40)]})
            self.assertCountEqual([(d, *r) for d, rows in target.items() for r in rows], snapshot)

    def test_refund_failure_and_false_green(self):
        def exercise(eligible):
            ledger = {}
            results = []
            for key, age in [("a", 29), ("b", 30), ("c", 31), ("b", 30)]:
                if eligible(age):
                    ledger.setdefault(key, 40)
                results.append(ledger.get(key, 0))
            return results, ledger
        self.assertEqual(exercise(lambda day: day < 30)[0], [40, 0, 0, 0])
        self.assertEqual(exercise(lambda day: True)[0], [40, 40, 40, 40])
        self.assertEqual(exercise(lambda day: day <= 30), ([40, 40, 0, 40], {"a": 40, "b": 40}))
