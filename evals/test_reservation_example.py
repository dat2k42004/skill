"""Disposable SQLite example of the transaction and replay guides, not an agent test."""
from pathlib import Path
import sqlite3
import unittest
import uuid


def reserve(db, tenant, key, quantity, expected_version):
    """Caller owns commit. One SKU per tenant, quantity is the entire intent."""
    claimed = db.execute(
        "INSERT INTO receipt VALUES (?, ?, ?) ON CONFLICT(tenant, request) DO NOTHING",
        (tenant, key, quantity),
    ).rowcount
    if not claimed:
        previous, = db.execute("SELECT quantity FROM receipt WHERE tenant=? AND request=?",
                               (tenant, key)).fetchone()
        if previous != quantity:
            raise ValueError("different intent")
        return "replay"
    written = db.execute(
        "UPDATE stock SET remaining=remaining-?, version=version+1 "
        "WHERE tenant=? AND version=? AND remaining>=?",
        (quantity, tenant, expected_version, quantity),
    ).rowcount
    if not written:
        raise ValueError("conflict")
    return "reserved"


class ReservationExample(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / (".test-stock-" + uuid.uuid4().hex + ".sqlite")
        self.addCleanup(path.unlink, missing_ok=True)
        self.a = sqlite3.connect(path, timeout=0)
        self.addCleanup(self.a.close)
        self.b = sqlite3.connect(path, timeout=0)
        self.addCleanup(self.b.close)
        self.a.executescript("""
            CREATE TABLE stock(tenant TEXT PRIMARY KEY, remaining INTEGER NOT NULL CHECK(remaining>=0),
                               version INTEGER NOT NULL);
            CREATE TABLE receipt(tenant TEXT NOT NULL, request TEXT NOT NULL,
                                 quantity INTEGER NOT NULL CHECK(quantity>0), PRIMARY KEY(tenant, request));
            INSERT INTO stock VALUES ('A', 2, 0), ('B', 2, 0);
        """)

    def state(self):
        return self.b.execute(
            "SELECT remaining, version, (SELECT count(*) FROM receipt WHERE tenant='A') "
            "FROM stock WHERE tenant='A'").fetchone()

    def test_contending_duplicate_then_retry_after_lost_response(self):
        with self.a:
            self.assertEqual(reserve(self.a, "A", "r1", 1, 0), "reserved")
            with self.assertRaises(sqlite3.OperationalError) as busy, self.b:
                reserve(self.b, "A", "r1", 1, 0)
            self.assertEqual(busy.exception.sqlite_errorcode, sqlite3.SQLITE_BUSY)
        with self.b:
            self.assertEqual(reserve(self.b, "A", "r1", 1, 0), "replay")
        self.assertEqual(self.state(), (1, 1, 1))

    def test_stale_writer_cannot_overwrite_or_leave_a_claim(self):
        _, stale, _ = self.state()
        with self.a:
            reserve(self.a, "A", "r1", 1, stale)
        with self.assertRaisesRegex(ValueError, "conflict"), self.b:
            reserve(self.b, "A", "r2", 1, stale)
        self.assertEqual(self.state(), (1, 1, 1))
        with self.b:
            self.assertEqual(reserve(self.b, "A", "r2", 1, 1), "reserved")
        self.assertEqual(self.state(), (0, 2, 2))

    def test_mid_transaction_failure_rolls_back_claim_and_stock(self):
        with self.assertRaisesRegex(RuntimeError, "interrupted"), self.a:
            reserve(self.a, "A", "r1", 1, 0)
            raise RuntimeError("interrupted before commit")
        self.assertEqual(self.state(), (2, 0, 0))

    def test_key_scope_and_payload_mismatch(self):
        with self.a:
            reserve(self.a, "A", "r1", 1, 0)
        with self.assertRaisesRegex(ValueError, "different intent"), self.b:
            reserve(self.b, "A", "r1", 2, 0)
        with self.b:
            self.assertEqual(reserve(self.b, "B", "r1", 2, 0), "reserved")
        self.assertEqual(self.state(), (1, 1, 1))
        self.assertEqual(self.a.execute("SELECT remaining FROM stock WHERE tenant='B'").fetchone(), (0,))
