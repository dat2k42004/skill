"""Create five disposable, local pilot projects. No agent or dbt runs automatically."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from install import install


def prepare():
    base = Path(tempfile.mkdtemp(prefix="pilot-", dir=ROOT / ".validation-deps"))
    version = (ROOT / "VERSION").read_text().strip()
    cases = (ROOT / "evals/test-cases/scenarios.md").read_text("utf8").splitlines()
    for case in ("03", "04", "06", "07", "09"):
        project = base / case
        project.mkdir()
        profile = "data-engineering" if case == "09" else "core"
        package = ROOT / "dist" / f"custom-dev-{version}-{profile}.zip"
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            install(package, project, "codex", apply=True, with_routing=True)
        task = next(row.split("|")[2] for row in cases if row.startswith(f"|{case}|"))
        if case == "06":
            task = task.split("Dùng hàm")[0] + "Dùng credit.py và unittest với trạng thái mới."
        (project / "request.txt").write_text(task, "utf8")
    (base / "04/order.py").write_text('class Order:\n    def __init__(self):\n        self.status = "pending"\n')
    (base / "04/inventory.py").write_text("class Inventory:\n    def reserve(self, order):\n        raise NotImplementedError\n")
    template = (ROOT / "evals/test_credit_example.py").read_text()
    (base / "06/credit.py").write_text("def credit" + template.split("def baseline")[1].split("def proposed")[0])
    (base / "07/billing").mkdir()
    (base / "07/billing/pay.py").write_text("from inventory.internal import stock\ndef can_pay(sku, qty): return stock[sku] >= qty\n")
    data = base / "09"
    (data / "models").mkdir()
    (data / "seeds").mkdir()
    (data / "dbt_project.yml").write_text("name: pilot\nversion: '1.0.0'\nprofile: pilot\n")
    (data / "profiles.yml").write_text("pilot:\n  target: test\n  outputs:\n    test:\n      type: duckdb\n      path: test.duckdb\n      threads: 1\n")
    (data / "seeds/orders.csv").write_text("order_id,shop_id,day,amount,updated_at\n1,1,2026-01-02,50,2026-01-02 12:00:00\n2,1,2026-01-03,80,2026-01-03 12:00:00\n")
    (data / "models/orders_daily.sql").write_text(
        "{{ config(materialized='incremental') }}\nselect day, shop_id, sum(amount) as amount "
        "from {{ ref('orders') }} group by day, shop_id\n")
    print(base)


if __name__ == "__main__":
    (ROOT / ".validation-deps").mkdir(exist_ok=True)
    prepare()
