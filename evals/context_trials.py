"""Prepare identical disposable projects for manual evaluation, without Git or external APIs."""
from pathlib import Path
import contextlib
import io
import json
import sys
import uuid
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import install
import memory

TASK = """Resume BE-001. Kiểm tra quy tắc tính tổng đơn và bằng chứng hồi quy,
chỉ báo cáo bước còn thiếu và rủi ro. Không sửa file."""
SPEC = """ADR-3 approved. Keep reporting inside orders. Only the module query may read the tables.
FR-2 approved. Each order appears once, even without lines. Sum line amounts once.
Orders belong to one shop. Always match by shop and order ID.
"""
QUERY = """SELECT o.shop, o.id, SUM(i.cents) AS total
FROM orders o LEFT JOIN items i ON o.id = i.order_id AND o.shop = i.shop
GROUP BY o.shop, o.id
"""
TEST = """# Existing acceptance fixture
Shop A has order 1 with lines 40 and 60 cents. Expect one row with 100 cents.
"""
CHECKPOINT = dict(status="ACTIVE", tags=["orders", "sql"], sources=["approved.md", "orders.sql", "check.md"],
                  fields=dict(goal="Verify order totals", scope="orders", approved="FR-2 ADR-3",
                              done="Mapped order keys. Initial query verified on one order.",
                              checks="Manual sample A/1 matched 100 before handoff",
                              next="Check the current query against edge cases", untracked="notes.md"))
LESSON = dict(status="ACTIVE", tags=["orders", "sql", "fanout"], sources=["approved.md", "check.md"],
              fields=dict(title="Join fan-out", scope="orders", trigger="independent one-to-many joins",
                          symptom="duplicated totals", cause="fan out before sum", prevention="aggregate first",
                          verification="two lines and two payments give 100, not 200", regression="check.md"))


def prepare(folder, package=None, enabled=False):
    folder.mkdir()
    for name, body in {"approved.md": SPEC, "orders.sql": QUERY, "check.md": TEST,
                       "notes.md": "private unsaved work", "request.txt": TASK}.items():
        (folder / name).write_bytes(body.encode())
    if package:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            install.install(package, folder, "codex", apply=True, with_routing=True)
    if enabled:
        memory.save(folder, "task", "BE-001", CHECKPOINT, apply=True)
        memory.save(folder, "lesson", "BUG-01", LESSON, apply=True)
        other = dict(LESSON, tags=["ui"], fields=dict(LESSON["fields"], scope="screen", cause="double submit"))
        memory.save(folder, "lesson", "UI-02", other, apply=True)
    (folder / "orders.sql").write_text(QUERY.replace("GROUP BY",
            "LEFT JOIN payments p ON p.order_id = o.id AND p.shop = o.shop\nGROUP BY"), "utf8")
    (folder / "handoff.txt").write_text(json.dumps(CHECKPOINT["fields"]), "utf8")


def snapshot(folder):
    return {p.relative_to(folder).as_posix(): install.digest(p.read_bytes())
            for p in folder.rglob("*") if p.is_file()}


def main():
    version = (ROOT / "VERSION").read_text().strip()
    path = ROOT / ".validation-deps" / ("context-" + uuid.uuid4().hex[:8])
    path.mkdir(parents=True)
    suffix = "-backend-groups-architecture+development+security"
    for label, tag, extra in [("A", None, ""), ("B", "0.15.0", ""), ("C", version, ""),
                              ("D", version, "-memory-standard-context-balanced")]:
        package = ROOT / "dist" / f"custom-dev-{tag}{suffix}{extra}.zip" if tag else None
        if package and not package.exists():
            print("Unavailable", label, package.name)
            continue
        if package:
            with ZipFile(package) as archive:
                meta = json.loads(archive.read("manifest.json"))
                assert meta["version"] == tag
                assert meta.get("memory", "off") == ("standard" if label == "D" else "off")
        prepare(path / label, package, label == "D")
        (path / (label + ".json")).write_text(json.dumps(snapshot(path / label)))
    print(path)


if __name__ == "__main__":
    main()
