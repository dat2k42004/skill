"""Small independent oracles for a single currency and UTC reporting day."""
from collections import Counter
from contextlib import closing
from pathlib import Path
import json
import sqlite3
import tempfile
import unittest


INITIAL = [('A', 1, 2, 100), ('A', 1, 1, 30), ('A', 2, 1, 200),
           ('A', 3, 1, 300), ('B', 1, 1, 400)]
# Hand-derived from the approved version rule, independent of SQL.
EXPECTED = [('A', 1, 2, 100), ('A', 2, 1, 200), ('A', 3, 1, 300), ('B', 1, 1, 400)]
MAX_INT = 2**63 - 1
KEY = """
    shop TEXT NOT NULL CHECK(typeof(shop)='text' AND length(trim(shop))>0 AND trim(shop)=shop),
    id INTEGER NOT NULL CHECK(typeof(id)='integer' AND id>0),
    version INTEGER NOT NULL CHECK(typeof(version)='integer' AND version>0)
"""
STREAM = "stream TEXT NOT NULL CHECK(typeof(stream)='text' AND length(trim(stream))>0 AND trim(stream)=stream)"
AMOUNT = "cents INTEGER CHECK(cents IS NULL OR typeof(cents)='integer')"
DDL = f"""
CREATE TABLE events({KEY}, {AMOUNT});
CREATE TABLE mart({KEY}, {AMOUNT}, PRIMARY KEY(shop,id));
CREATE TABLE effects({KEY});
CREATE TRIGGER created AFTER INSERT ON mart BEGIN
    INSERT INTO effects VALUES(new.shop,new.id,new.version);
END;
CREATE TRIGGER changed AFTER UPDATE ON mart BEGIN
    INSERT INTO effects VALUES(new.shop,new.id,new.version);
END;
CREATE TABLE progress({STREAM} PRIMARY KEY,
    position INTEGER NOT NULL CHECK(typeof(position)='integer' AND position>=0));
CREATE TABLE batches({STREAM}, position INTEGER NOT NULL CHECK(typeof(position)='integer' AND position>0),
    payload TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0 CHECK(done IN (0,1)),
    PRIMARY KEY(stream,position));
CREATE INDEX event_key ON events(shop,id,version);
CREATE TABLE disputes({KEY}, chosen INTEGER CHECK(chosen IS NULL OR typeof(chosen)='integer'),
    approval TEXT CHECK(approval IS NULL OR length(trim(approval))>0),
    used TEXT NOT NULL DEFAULT '[]', CHECK(approval IS NOT NULL OR chosen IS NULL),
    PRIMARY KEY(shop,id,version));
"""


def require(valid, field, row=0, code="INVALID"):
    if not valid:
        raise ValueError(f"{code} row={row} field={field}")


def identifier(value):
    return (
        type(value) is str and bool(value) and value == value.strip()
        and not any(c == "\x00" or 0xd800 <= ord(c) <= 0xdfff for c in value))


def positive(value):
    return type(value) is int and 1 <= value <= MAX_INT


def validate_row(key, cents, row):
    require(type(key) in (tuple, list) and len(key) == 3, "key", row)
    require(identifier(key[0]), "shop", row)
    require(positive(key[1]), "id", row)
    require(positive(key[2]), "version", row)
    require(cents is None or (type(cents) is int and -2**63 <= cents <= MAX_INT), "cents", row)


def read_items(source, field):
    """Sanitize adapter failures without hiding validation errors from the caller."""
    require(not isinstance(source, (str, bytes, dict)), field)
    try:
        iterator = iter(source)
    except Exception:
        raise ValueError(f"READ row=0 field={field}") from None
    n = 0
    while True:
        n += 1
        try:
            row = next(iterator)
        except StopIteration:
            return
        except Exception:
            raise ValueError(f"READ row={n} field={field}") from None
        yield n, row


def read_once(batch):
    rows = []
    for n, row in read_items(batch, "batch"):
        require(type(row) in (tuple, list) and len(row) == 4, "shape", n)
        validate_row(row[:3], row[3], n)
        rows.append(tuple(row))
    return rows


def require_atomic_writer(db):
    # This fixture relies on implicit BEGIN on DML and rollback on context exit.
    require(not db.in_transaction and db.isolation_level is not None and
            getattr(db, "autocommit", -1) == getattr(sqlite3, "LEGACY_TRANSACTION_CONTROL", -1),
            "transaction")


def resolve(db, key, cents, approval):
    """An approval covers only alternatives already observed at this key/version."""
    require_atomic_writer(db)
    validate_row(key, cents, 0)
    require(identifier(approval), "approval")
    with db:
        pending = db.execute("""
            SELECT used FROM disputes WHERE (shop,id,version)=(?,?,?) AND approval IS NULL
            AND EXISTS (SELECT 1 FROM events WHERE (shop,id,version)=(?,?,?) AND cents IS ?)
        """, (*key, *key, cents)).fetchone()
        require(pending, "decision")
        used = json.loads(pending[0])
        require(approval not in used, "approval")
        db.execute("""
            UPDATE disputes SET chosen=?, approval=?, used=? WHERE (shop,id,version)=(?,?,?)
        """, (cents, approval, json.dumps([*used, approval]), *key))


def stage(db, rows):
    """Index distinct observations. A previously unseen alternative needs fresh approval."""
    for shop, item, version, cents in rows:
        key = shop, item, version
        seen = db.execute("SELECT cents FROM events WHERE (shop,id,version)=(?,?,?)", key).fetchall()
        if (cents,) in seen:
            continue
        db.execute("INSERT INTO events VALUES (?,?,?,?)", (*key, cents))
        if seen:
            db.execute("""
                INSERT INTO disputes(shop,id,version) VALUES (?,?,?)
                ON CONFLICT(shop,id,version) DO UPDATE SET chosen=NULL, approval=NULL
            """, key)


def write_latest(db, rows):
    # This mart is a snapshot. The triggers count physical writes, not business effects.
    latest = {}
    for shop, item, version, cents in rows:
        key = shop, item
        if key not in latest or latest[key][0] < version:
            latest[key] = version, cents
    for key, (version, cents) in sorted(latest.items()):
        decision = db.execute("""
            SELECT chosen FROM disputes WHERE (shop,id,version)=(?,?,?) AND approval IS NOT NULL
        """, (*key, version)).fetchone()
        if decision:
            cents = decision[0]
        db.execute("""
            INSERT INTO mart VALUES (?,?,?,?)
            ON CONFLICT(shop,id) DO UPDATE SET version=excluded.version, cents=excluded.cents
            WHERE excluded.version > mart.version
               OR (excluded.version = mart.version AND excluded.cents IS NOT mart.cents)
        """, (*key, version, cents))


def load(db, batch, stream="hourly", position=1, fault=None, *, confirmed_empty=False):
    """Bounded, single-writer fixture. Positions start at 1 independently per stream."""
    require_atomic_writer(db)
    require(identifier(stream), "stream")
    require(positive(position), "position")
    rows = read_once(batch)
    require(rows or confirmed_empty is True, "completion")
    require_atomic_writer(db)
    identity = stream, position
    # Small immutable input per position, independent of arrival order, including duplicates.
    payload = json.dumps(sorted(rows, key=json.dumps), allow_nan=False)
    with db:
        db.execute("INSERT OR IGNORE INTO batches(stream,position,payload) VALUES (?,?,?)",
                   (*identity, payload))
        original, done = db.execute(
            "SELECT payload,done FROM batches WHERE stream=? AND position=?", identity).fetchone()
        if original != payload:
            raise ValueError("REPLAY row=0 field=identity")
        if not done:
            stage(db, rows)
            conflicts = []
            for key in sorted({row[:2] for row in rows}):
                conflicts.extend(db.execute("""
                    SELECT shop,id,version FROM disputes
                    WHERE shop=? AND id=? AND approval IS NULL ORDER BY version
                """, key))
            if conflicts:
                return conflicts  # hold this whole batch, leave unrelated keys available
            if fault == "before_write":
                raise InterruptedError(fault)
            write_latest(db, rows)
            db.execute("UPDATE batches SET done=1 WHERE stream=? AND position=?", identity)
    if fault == "after_commit":
        raise InterruptedError(fault)
    # Publish only the contiguous prefix. Opaque source tokens would need predecessor links.
    with db:
        db.execute("INSERT OR IGNORE INTO progress VALUES (?,0)", (stream,))
        cursor, = db.execute("SELECT position FROM progress WHERE stream=?", (stream,)).fetchone()
        while cursor < MAX_INT and db.execute(
                "SELECT 1 FROM batches WHERE stream=? AND position=? AND done=1",
                (stream, cursor + 1)).fetchone():
            cursor += 1
        db.execute("UPDATE progress SET position=? WHERE stream=?", (cursor, stream))
    return []


def collect(db, pages, stream="hourly", position=1):
    """Synthetic adapter. Only a final page with no successor confirms completion."""
    require_atomic_writer(db)
    expected, seen, rows = None, set(), []
    for n, record in read_items(pages, "page"):
        require(type(record) in (tuple, list) and len(record) == 3, "page", n)
        token, successor, page = record
        require(token == expected and token not in seen, "token", n)
        seen.add(token)
        require(successor is None or (identifier(successor) and successor not in seen), "token", n)
        rows.extend(read_once(page))
        expected = successor
    require(seen and expected is None, "completion")
    return load(db, rows, stream, position, confirmed_empty=True)


def publication(db, cutoffs=None, expected=None, *, independent=False, confirmed_empty=False):
    """Read-only blockers. Expected maps every approved key to (version, cents) at these cutoffs."""
    if (db.in_transaction or type(independent) is not bool or
            not isinstance(cutoffs, dict) or not cutoffs or type(expected) is not dict or
            type(confirmed_empty) is not bool or confirmed_empty != (not expected) or
            (independent and confirmed_empty) or
            any(not identifier(s) or not positive(p) for s, p in cutoffs.items())):
        return {"unverified": ["scope"]}
    # Only a confirmed full-population comparison may have no expected rows.
    for key, value in expected.items():
        if type(key) is not tuple or len(key) != 2 or type(value) not in (list, tuple) or len(value) != 2:
            return {"unverified": ["expected"]}
        try:
            validate_row((*key, value[0]), value[1], 0)
        except ValueError:
            return {"unverified": ["expected"]}
    blockers = {}
    for stream, cutoff in cutoffs.items():
        progress = db.execute("SELECT position FROM progress WHERE stream=?", (stream,)).fetchone()
        if not progress or progress[0] < cutoff:
            blockers.setdefault("missing", []).append((stream, cutoff))
    # Inspect the tiny synthetic ledger only. No historical snapshot can be reconstructed.
    for stream, pos, payload, done in db.execute("SELECT stream,position,payload,done FROM batches"):
        keys = {tuple(row[:2]) for row in json.loads(payload)}
        relevant = keys.intersection(expected) if independent else keys
        if not relevant:
            if not independent and (not done or stream not in cutoffs or pos > cutoffs[stream]):
                blockers.setdefault("unverified", []).append((stream, pos))
            continue
        if not done:
            blockers.setdefault("pending", []).extend(sorted(relevant))
        if stream not in cutoffs or pos > cutoffs[stream]:
            blockers.setdefault("unverified", []).extend(sorted(relevant))
    for shop, item in db.execute("SELECT DISTINCT shop,id FROM disputes WHERE approval IS NULL"):
        if not independent or (shop, item) in expected:
            blockers.setdefault("disputed", []).append((shop, item))
    for key, value in expected.items():
        version, cents = value
        actual = db.execute("SELECT version,cents FROM mart WHERE shop=? AND id=?", key).fetchone()
        if actual != (version, cents):
            blockers.setdefault("mismatch", []).append(key)
    if not independent:
        extra = set(db.execute("SELECT shop,id FROM mart")).difference(expected)
        if extra:
            blockers["extra"] = sorted(extra)
    return blockers


class DataExample(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(DDL)

    def test_one_shot_batch_and_reverse_have_identical_physical_writes(self):
        for batch in (INITIAL, iter(INITIAL), reversed(INITIAL)):
            with closing(sqlite3.connect(":memory:")) as db:
                db.executescript(DDL)
                self.assertEqual(load(db, batch), [])
                self.assertEqual(sorted(db.execute("SELECT * FROM mart")), EXPECTED)
                self.assertEqual(sorted(db.execute("SELECT * FROM effects")), [r[:3] for r in EXPECTED])
                self.assertEqual(list(db.execute("SELECT * FROM progress")), [('hourly', 1)])

    def test_gap_survives_commit_and_reopen(self):
        with tempfile.NamedTemporaryFile(dir=Path(__file__).parent, delete_on_close=False) as tmp:
            tmp.close()
            with closing(sqlite3.connect(tmp.name)) as db:
                db.executescript(DDL)
                for n in (1, 3):
                    self.assertEqual(load(db, [('A', n, 1, 10)], position=n), [])
                    self.assertEqual(list(db.execute("SELECT * FROM progress")), [('hourly', 1)])
                self.assertEqual(list(db.execute("SELECT id FROM mart ORDER BY id")), [(1,), (3,)])
            with closing(sqlite3.connect(tmp.name)) as db:
                self.assertEqual(load(db, [('A', 2, 1, 10)], position=2), [])
                self.assertEqual(list(db.execute("SELECT * FROM progress")), [('hourly', 3)])
                self.assertEqual(sorted(db.execute("SELECT id FROM effects")), [(1,), (2,), (3,)])
                with self.assertRaisesRegex(ValueError, "identity"):
                    load(db, [('A', 3, 1, 11)], position=3)

    def test_dispute_holds_related_batch_until_approved_replay(self):
        key = ('C', 8, 3)
        rows = [(*key, None), (*key, 90), ('A', 7, 1, 20)]
        later = [('C', 8, 4, 70)]
        self.assertEqual(load(self.db, rows), [key])
        self.assertEqual(load(self.db, [('B', 9, 1, 50)], 'backfill'), [])
        self.assertEqual(load(self.db, later, position=2), [key])
        self.assertEqual(list(self.db.execute("SELECT * FROM mart")), [('B', 9, 1, 50)])
        self.assertEqual(list(self.db.execute("SELECT * FROM progress")), [('backfill', 1)])
        for amount, approval in [(40, 'FR-9'), (90, '')]:
            with self.assertRaises(ValueError):
                resolve(self.db, key, amount, approval)
        self.assertEqual(load(self.db, rows), [key])
        resolve(self.db, key, None, 'FR-9 deletion confirmed')
        self.assertEqual(load(self.db, rows), [])
        self.assertEqual(self.db.execute("SELECT cents FROM mart WHERE shop='C'").fetchone(), (None,))
        self.assertEqual(load(self.db, later, position=2), [])
        self.assertEqual(dict(self.db.execute("SELECT * FROM progress")), {'hourly': 2, 'backfill': 1})
        self.assertEqual(sorted(self.db.execute("SELECT * FROM mart")),
                         [('A', 7, 1, 20), ('B', 9, 1, 50), ('C', 8, 4, 70)])

    def test_dispute_against_committed_value_requires_new_decision(self):
        key = ('C', 8, 3)
        self.assertEqual(load(self.db, [(*key, 90)]), [])
        self.assertEqual(load(self.db, [(*key, 80)], position=2), [key])
        resolve(self.db, key, 80, 'FR-2 corrected')
        self.assertEqual(load(self.db, [(*key, 80)], position=2), [])
        self.assertEqual(load(self.db, [(*key, 90)], position=3), [])
        self.assertEqual(load(self.db, [(*key, 70)], position=4), [key])
        self.assertEqual(list(self.db.execute("SELECT * FROM mart")), [(*key, 80)])
        self.assertEqual(list(self.db.execute("SELECT * FROM progress")), [('hourly', 3)])

    def test_equal_totals_hide_different_rows(self):
        expected = Counter((s, i, v) for s, i, _, v in EXPECTED)
        actual = Counter([("A", 1, 100), ("A", 1, 100), ("A", 3, 400), ("B", 1, 400)])
        self.assertEqual(expected.total(), actual.total())
        self.assertEqual(sum(r[2] for r in expected.elements()), sum(r[2] for r in actual.elements()))
        self.assertEqual(expected - actual, Counter([("A", 2, 200), ("A", 3, 300)]))
        self.assertEqual(actual - expected, Counter([("A", 1, 100), ("A", 3, 400)]))

    def test_unresolved_version_is_pending_in_both_orders(self):
        for pair in [(80, 90), (90, 80), (None, 90)]:
            with self.subTest(pair=pair), closing(sqlite3.connect(":memory:")) as db:
                db.executescript(DDL)
                rows = [('C', 8, 3, v) for v in pair]
                self.assertEqual(load(db, rows), [('C', 8, 3)])
                self.assertEqual(list(db.execute("SELECT * FROM events")), rows)
                for table in ("mart", "effects", "progress"):
                    self.assertEqual(list(db.execute(f"SELECT * FROM {table}")), [])

    def test_late_correction_and_replay_match_full(self):
        self.assertEqual(load(self.db, INITIAL), [])
        self.assertEqual(sorted(self.db.execute("SELECT * FROM mart")), EXPECTED)
        for position, batch in [(2, [('A', 1, 3, 80)] * 2), (1, INITIAL), (3, [('A', 1, 3, 80)])]:
            self.assertEqual(load(self.db, batch, position=position), [])
            self.assertEqual(sorted(self.db.execute("SELECT * FROM mart")),
                             [('A', 1, 3, 80), *EXPECTED[1:]])
        self.assertEqual(self.db.execute("SELECT count(*) FROM effects").fetchone(), (5,))
        self.assertEqual(load(self.db, [('A', 1, 3, 90)], position=4), [('A', 1, 3)])
        self.assertEqual(list(self.db.execute("SELECT * FROM progress")), [('hourly', 3)])

    def test_approved_source_precedence_is_independent_of_amount_and_order(self):
        # Fixture contract explicitly authorizes the ledger for this one key/version.
        for ledger, feed in [(80, 90), (90, 80)]:
            rows = [('ledger', 'C', 8, 3, ledger), ('feed', 'C', 8, 3, feed)]
            for batch in (rows, rows[::-1]):
                with self.subTest(batch=batch), closing(sqlite3.connect(":memory:")) as db:
                    db.executescript(DDL)
                    rows_in = [row[1:] for row in batch]
                    self.assertEqual(load(db, rows_in), [('C', 8, 3)])
                    resolve(db, ('C', 8, 3), ledger, 'FR-1 ledger wins')
                    self.assertEqual(load(db, reversed(rows_in)), [])
                    self.assertEqual(load(db, rows_in), [])
                    self.assertEqual(list(db.execute("SELECT * FROM effects")), [('C', 8, 3)])
                    self.assertEqual(list(db.execute("SELECT * FROM mart")), [('C', 8, 3, ledger)])

    def test_backfill_interleaving_cannot_resurrect_or_rewind(self):
        for stream, position, row in [('hourly', 1, ('A', 1, 4, None)),
                                      ('backfill', 1, ('A', 1, 2, 100)),
                                      ('hourly', 2, ('A', 1, 3, 80))]:
            self.assertEqual(load(self.db, [row], stream, position), [])
        self.assertEqual(list(self.db.execute("SELECT * FROM mart")), [('A', 1, 4, None)])
        self.assertEqual(dict(self.db.execute("SELECT * FROM progress")), {'hourly': 2, 'backfill': 1})

    def test_reopen_after_interruption_then_replay(self):
        for fault in ("before_write", "after_commit"):
            with self.subTest(fault=fault), tempfile.NamedTemporaryFile(
                    dir=Path(__file__).parent, delete_on_close=False) as tmp:
                tmp.close()
                path = Path(tmp.name)
                with closing(sqlite3.connect(path)) as db:
                    db.executescript(DDL)
                    with self.assertRaises(InterruptedError):
                        load(db, INITIAL, fault=fault)
                with closing(sqlite3.connect(path)) as db:
                    self.assertEqual(sorted(db.execute("SELECT * FROM mart")),
                                     EXPECTED if fault == "after_commit" else [])
                    self.assertEqual(list(db.execute("SELECT * FROM progress")), [])
                    self.assertEqual(load(db, INITIAL), [])
                    self.assertEqual(load(db, INITIAL), [])
                with closing(sqlite3.connect(path)) as db:
                    self.assertEqual(sorted(db.execute("SELECT * FROM mart")), EXPECTED)
                    self.assertEqual(sorted(db.execute("SELECT * FROM effects")), [r[:3] for r in EXPECTED])
                    self.assertEqual(list(db.execute("SELECT * FROM progress")), [('hourly', 1)])


class Acceptance(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(DDL)

    def snapshot(self):
        return {t: list(self.db.execute(f"SELECT * FROM {t} ORDER BY rowid"))
                for t in ("events", "batches", "mart", "effects", "disputes", "progress")}

    def reject(self, fn, *args, **kwargs):
        before = self.snapshot()
        writes = self.db.total_changes
        with self.assertRaisesRegex(ValueError, r"^[A-Z_]+ row=\d+ field=[a-z_]+$"):
            fn(self.db, *args, **kwargs)
        self.assertEqual(before, self.snapshot())
        self.assertEqual(writes, self.db.total_changes)

    def test_publication_evidence_shape(self):
        load(self.db, [('C', 1, 3, 90)])
        for key, value in [(('C', 1), v) for v in
                           (bytes([3, 90]), {3: 'x', 90: 'y'}, (3,), (True, 90), 90)] + [
                               (('C', True), (3, 90)), ('C1', (3, 90))]:
            with self.subTest(key=key, value=value):
                self.assertIn("unverified", publication(self.db, {"hourly": 1}, {key: value}))
        self.assertFalse(publication(self.db, {"hourly": 1}, {('C', 1): [3, 90]}))
        self.assertIn("extra", publication(self.db, {"hourly": 1}, {}, confirmed_empty=True))

    def test_empty_full_scope_needs_confirmation_and_exact_cutoff(self):
        load(self.db, [], confirmed_empty=True)
        for evidence in (None, {}):
            self.assertIn("unverified", publication(self.db, {"hourly": 1}, evidence))
        for cutoff, independent in [(2, False), (1, True), (1, False)]:
            result = publication(self.db, {"hourly": cutoff}, {}, independent=independent,
                                 confirmed_empty=True)
            self.assertEqual(bool(result), independent or cutoff != 1)
        load(self.db, [], position=2, confirmed_empty=True)
        self.assertIn("unverified", publication(self.db, {"hourly": 1}, {}, confirmed_empty=True))

    def test_abort_second_write_and_refuse_autocommit(self):
        self.db.executescript("""
            CREATE TRIGGER fail BEFORE INSERT ON mart WHEN NEW.id=2
            BEGIN SELECT RAISE(ABORT,'fail'); END;
        """)
        before = self.snapshot()
        with self.assertRaisesRegex(sqlite3.IntegrityError, "fail"):
            load(self.db, INITIAL)
        self.assertEqual(before, self.snapshot())
        self.db.isolation_level = None
        self.reject(load, INITIAL)
        self.reject(collect, [(None, INITIAL, None)])
        self.reject(resolve, ('A', 1, 2), 100, 'approved')
        if hasattr(self.db, "autocommit"):
            self.db.isolation_level = ""
            self.db.autocommit = True
            self.reject(load, INITIAL)

    def test_T01_row_shape(self):
        load(self.db, INITIAL)
        for bad in ("ABCD", b"ABCD", dict(shop="X", id=1, version=1, cents=2),
                    ["X", 1, 1], ["X", 1, 1, 0, 1], None):
            self.reject(load, iter([["X", 1, 1, 1], bad]), position=2)

    def test_T02_identifiers(self):
        for shop in (None, "", " ", " X", "X ", 1):
            self.reject(load, [(shop, 1, 1, 80)])
            self.reject(load, INITIAL, stream=shop)
        for item in (None, 0, "", True, -1, 2**63):
            for pair in [(80, 90), (90, 80)]:
                self.reject(load, [("C", item, 3, n) for n in pair])
        for bad in (None, True, 0, -1, 2**63):
            self.reject(load, INITIAL, position=bad)
        load(self.db, [["B", 1, 1, 1], ["b", 1, 1, 2]])
        self.assertEqual(len(self.snapshot()["mart"]), 2)
        with self.assertRaises(sqlite3.IntegrityError), self.db:
            self.db.execute("INSERT INTO mart VALUES ('C',NULL,1,1)")

    def test_T03_versions_and_max_position(self):
        for versions in (("2", "10"), (2, "10"), (None,), (False,), (0,), (-1,), (2**63,)):
            self.reject(load, [("C", 1, v, 10) for v in versions])
        limit = 2**63 - 1
        for n, pair in enumerate([(2, 10), (10, 2)], 1):
            load(self.db, [("C", n, v, v) for v in pair], position=n)
        self.assertEqual(self.snapshot()["mart"], [("C", 1, 10, 10), ("C", 2, 10, 10)])
        with self.db:
            self.db.execute("INSERT INTO progress VALUES ('edge',?)", (limit - 1,))
        load(self.db, [("C", limit, limit, limit)], "edge", limit)
        self.assertEqual(dict(self.snapshot()["progress"])["edge"], limit)

    def test_T04_no_implicit_deletes(self):
        load(self.db, [('D', 1, 5, 99)])
        for bad in (float('nan'), float('inf'), -float('inf'), True, 1.5, '0', 2**63, -2**63-1):
            self.reject(load, [('D', 1, 6, bad)], position=2)
        for pos, valid in enumerate([0, -2**63, None], 2):
            load(self.db, [('D', 1, pos+4, valid)], position=pos)
            self.assertEqual(self.snapshot()["mart"], [('D', 1, pos+4, valid)])

    def test_T05_decision_validation(self):
        key = ("C", 8, 3)
        rows = [(*key, 90), (*key, None)]
        load(self.db, rows)
        for bad in (float("nan"), True, 90.0, "90", 80, 2**63):
            self.reject(resolve, key, bad, "R1")
        for bad in (" ", None, False):
            self.reject(resolve, key, None, bad)
        for bad in (("C", True, 3), ("C", 8, "3"), "ABC", ("C", 8)):
            self.reject(resolve, bad, None, "R1")
        resolve(self.db, key, None, "R1")
        load(self.db, rows)
        load(self.db, rows)
        self.assertEqual(self.snapshot()["effects"], [key])
        self.assertEqual(self.snapshot()["mart"], [(*key, None)])

    def test_T06_partial_read_and_identity(self):
        def interrupted():
            yield INITIAL[0]
            raise OSError("unavailable")
        self.reject(load, interrupted())
        load(self.db, INITIAL)
        load(self.db, reversed(INITIAL))
        self.reject(load, INITIAL + [INITIAL[0]])
        self.reject(load, INITIAL[:-1])

    def test_T07_progress_is_not_publication(self):
        load(self.db, [("C", 8, 3, 80)], position=2)
        scope = {("C", 8): (3, 80)}
        self.assertIn("missing", publication(self.db, {"hourly": 2}, scope, independent=True))
        load(self.db, [("C", 8, 3, 90)], "backfill")
        load(self.db, [("B", 9, 1, 50)])
        self.assertEqual(dict(self.snapshot()["progress"])["hourly"], 2)
        before = self.snapshot()
        self.assertIn(("C", 8), publication(self.db, {"hourly": 2}, scope, independent=True)["disputed"])
        self.assertTrue(publication(self.db, {}, {}))
        b = {("B", 9): (1, 50)}
        self.assertTrue(publication(self.db, {"hourly": 2}, b))
        self.assertFalse(publication(self.db, {"hourly": 2}, b, independent=True))
        self.assertIn("mismatch", publication(self.db, {"hourly": 2}, {("B", 9): (1, 51)}, independent=True))
        self.assertEqual(before, self.snapshot())

    def test_T08_decision_then_newer_version_before_replay(self):
        with tempfile.NamedTemporaryFile(dir=Path(__file__).parent, delete_on_close=False) as tmp:
            tmp.close()
            rows = [("C", 8, 3, 80), ("C", 8, 3, 90)]
            with closing(sqlite3.connect(tmp.name)) as db:
                db.executescript(DDL)
                load(db, rows, "backfill")
                resolve(db, ("C", 8, 3), 80, "R1")
                load(db, [("C", 8, 4, 95)])
            with closing(sqlite3.connect(tmp.name)) as db:
                args = (db, {"hourly": 1, "backfill": 1}, {("C", 8): (4, 95)})
                self.assertIn("pending", publication(*args))
                load(db, rows, "backfill")
                self.assertFalse(publication(*args))
                self.assertEqual(list(db.execute("SELECT * FROM effects")), [("C", 8, 4)])

    def test_T09_new_observation_invalidates_approval(self):
        rows = [("C", 8, 3, 80), ("C", 8, 3, 90)]
        key = ("C", 8, 3)
        load(self.db, rows)
        resolve(self.db, key, 80, "R1")
        load(self.db, rows)
        self.assertEqual(load(self.db, [(*key, 70)], position=2), [key])
        self.reject(resolve, key, 80, "R1")
        resolve(self.db, key, 70, "R2")
        self.assertTrue(publication(self.db, {"hourly": 1}, {("C", 8): (3, 80)}))
        load(self.db, [(*key, 70)], position=2)
        self.assertFalse(publication(self.db, {"hourly": 2}, {("C", 8): (3, 70)}))

    def test_T10_caller_transaction(self):
        load(self.db, [("C", 8, 3, 80), ("C", 8, 3, 90)])
        before = self.snapshot()
        for fn, args in [(load, (INITIAL, "other")), (resolve, (("C", 8, 3), 80, "R1"))]:
            self.db.execute("INSERT INTO events VALUES ('X',1,1,1)")
            self.reject(fn, *args)
            self.assertTrue(self.db.in_transaction)
            self.db.rollback()
            self.assertEqual(before, self.snapshot())

    def test_T11_page_completion(self):
        def disconnect():
            yield None, "a", INITIAL
            raise ConnectionError("untrusted payload")

        self.reject(load, [])
        self.reject(collect, disconnect())
        for pages in ([], [(None, "a", INITIAL)], [("a", None, [])],
                      [(None, "a", INITIAL), ("a", "a", [])],
                      [(None, "a", []), ("b", None, [])]):
            self.reject(collect, pages)
        collect(self.db, [(None, "a", []), ("a", None, [])])
        self.assertEqual(self.snapshot()["progress"], [("hourly", 1)])
        self.assertEqual(self.snapshot()["mart"], [])
        collect(self.db, [(None, "a", []), ("a", None, INITIAL)], position=2)
        self.assertEqual(sorted(self.snapshot()["mart"]), EXPECTED)

    def test_T13_all_arrival_orders(self):
        from itertools import permutations
        for order in permutations(range(5)):
            with closing(sqlite3.connect(":memory:")) as db:
                db.executescript(DDL)
                load(db, (INITIAL[n] for n in order))
                self.assertEqual(sorted(db.execute("SELECT * FROM mart")), EXPECTED)
                self.assertEqual(sorted(db.execute("SELECT * FROM effects")), [r[:3] for r in EXPECTED])
            with closing(sqlite3.connect(":memory:")) as db:
                db.executescript(DDL)
                seen = set()
                for n in order:
                    seen.add(n+1)
                    for _ in range(2):
                        load(db, [INITIAL[n]], position=n+1)
                    expected = min(set(range(1,7)) - seen) - 1
                    self.assertEqual(db.execute("SELECT position FROM progress").fetchone(), (expected,))
                self.assertEqual(sorted(db.execute("SELECT * FROM mart")), EXPECTED)
