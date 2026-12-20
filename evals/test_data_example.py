"""Synthetic data checks for grain, replay and reconciliation. No model evaluation."""
from collections import Counter
import sqlite3
import unittest


class DataExample(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE events(shop TEXT, id INTEGER, version INTEGER, cents INTEGER);
            INSERT INTO events VALUES ('A',1,2,100), ('A',1,1,30), ('A',2,1,200),
                                      ('A',3,1,300), ('B',1,1,400);
            CREATE VIEW expected AS
                WITH ranked AS (
                    SELECT *, ROW_NUMBER() OVER (
                        PARTITION BY shop, id ORDER BY version DESC
                    ) AS n FROM events
                ) SELECT shop, id, version, cents FROM ranked WHERE n=1;
            CREATE TABLE mart(shop TEXT, id INTEGER, version INTEGER, cents INTEGER,
                              PRIMARY KEY(shop,id));
        """)

    def test_equal_totals_hide_different_rows(self):
        # One fixed UTC day and currency. Compare multiplicities before joining keys.
        expected = Counter(self.db.execute("SELECT shop,id,cents FROM expected"))
        actual = Counter([("A",1,100), ("A",1,100), ("A",3,400), ("B",1,400)])
        self.assertEqual(expected.total(), actual.total())
        self.assertEqual(sum(r[2] for r in expected.elements()), sum(r[2] for r in actual.elements()))
        self.assertEqual(expected - actual, Counter([("A",2,200), ("A",3,300)]))
        self.assertEqual(actual - expected, Counter([("A",1,100), ("A",3,400)]))

    def test_late_correction_and_replay_match_full(self):
        def merge(batch):
            self.db.executemany("""
                INSERT INTO mart VALUES (?,?,?,?)
                ON CONFLICT(shop,id) DO UPDATE SET version=excluded.version, cents=excluded.cents
                WHERE excluded.version > mart.version
            """, batch)
            self.assertEqual(sorted(self.db.execute("SELECT * FROM mart")),
                             sorted(self.db.execute("SELECT * FROM expected")))

        initial = list(self.db.execute("SELECT * FROM events"))
        merge(initial)
        correction = [("A", 1, 3, 80)]
        self.db.executemany("INSERT INTO events VALUES (?,?,?,?)", correction)
        merge(correction)
        merge(correction)
        merge(initial)
        self.assertEqual(list(self.db.execute("SELECT shop,cents FROM mart WHERE id=1 ORDER BY shop")),
                         [("A", 80), ("B", 400)])
