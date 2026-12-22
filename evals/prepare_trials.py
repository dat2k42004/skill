"""Create local pilot projects or a controlled comparison. Never start an agent."""
import argparse
import csv
import hashlib
import json
import random
import uuid
from zipfile import ZipFile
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


def parity(case, profile, memory, agent, seed):
    """Keep prompts inside projects and the randomized key outside them."""
    def table(path):
        return {fields[1].strip(): fields[2].strip()
                for line in (ROOT / "evals" / path).read_text("utf8").splitlines()
                if line.startswith("|") and len(fields := line.split("|")) >= 4}

    questions = table("test-cases/scenarios.md")
    routes = table("expected-results/rubric.md")
    if case == "VAR-06" and profile == "full-stack":
        raise ValueError("Use backend or data-engineering for the missing UI group")
    if case == "PAR-12":
        raise ValueError("Run R19-03, R19-04 and R19-05 separately for PAR-12")
    if case not in routes or not case.startswith(("PAR-", "DE-", "VAR-", "R19-")):
        raise ValueError("Unknown comparison case")
    prompt = questions[case]
    if case == "DE-02":
        prompt += "\n" + questions["PAR-06"]
    if case == "PAR-13":
        prompt = questions["31"]
    owner = "dev-" + routes[case].split("/")[0].split(" · ")[0].split(" → ")[0]
    groups = "all" if profile == "full-stack" else "architecture+development+operations+security"
    suffix = "" if memory == "off" else f"-memory-{memory}-context-balanced"
    configs = [(None, "absent", "")]
    for version in ("0.19.2", (ROOT / "VERSION").read_text().strip()):
        file = ROOT / "dist" / f"custom-dev-{version}-{profile}-groups-{groups}{suffix}.zip"
        with ZipFile(file) as archive:
            meta = json.loads(archive.read("manifest.json"))
            if (meta["version"], meta["profile"], meta["memory"], meta["groups"]) != (
                    version, profile, memory, groups.split("+")):
                raise ValueError("Unexpected comparison package")
            present = any(path.endswith(f"/{owner}/SKILL.md") for path in meta["files"])
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        for mode in ("off", "on", "direct" if present else "unavailable"):
            configs.append((file, mode, digest))
    base = ROOT / ".validation-deps" / ("parity-" + uuid.uuid4().hex)
    base.mkdir(parents=True)
    rng = random.Random(seed)
    warnings = set()
    with (base / "runs.csv").open("w", encoding="utf8", newline="") as stream:
        log = csv.writer(stream)
        log.writerow("case host profile memory run folder package sha256 mode first_choice owner evidence "
                     "blocker elapsed tokens reads tools questions timeout status".split())
        for repeat in range(1, 4):
            rng.shuffle(configs)
            for number, (file, mode, digest) in enumerate(configs, 1):
                folder = base / f"{repeat}-{number}"
                if mode != "unavailable":
                    folder.mkdir()
                    if file:
                        messages = io.StringIO()
                        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(messages):
                            install(file, folder, agent, apply=True, expected=digest, with_routing=mode == "on")
                        for message in messages.getvalue().splitlines():
                            if message not in warnings:
                                print(message, file=sys.stderr)
                                warnings.add(message)
                    prefix = f"Dùng {owner}. " if mode == "direct" else ""
                    (folder / "request.txt").write_text(prefix + prompt, "utf8")
                    if case == "PAR-13":
                        (folder / "refund.py").write_text(REFUND, "utf8")
                        (folder / "test_refund.py").write_text(HAPPY_PATH, "utf8")
                log.writerow([case, agent, profile, memory if file else "", repeat,
                              folder.name if folder.exists() else "", file.name if file else "", digest,
                              mode, *([""] * 10), "unavailable" if mode == "unavailable" else "unrun"])
    return base


REFUND = """def refund(order, actor, age_days):
    if actor != order["owner"]:
        return "forbidden"
    if order["status"] != "paid":
        return "conflict"
    if not 0 <= age_days < 30:
        return "expired"
    order["status"] = "refunded"
    order["refunds"].append(order["amount"])
    return "ok"
"""
HAPPY_PATH = """import unittest
from refund import refund


class RefundTest(unittest.TestCase):
    def test_recent_order(self):
        order = dict(owner=1, amount=40, refunds=[], status="paid")
        self.assertEqual(refund(order, 1, 5), "ok")
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parity", metavar="CASE")
    parser.add_argument("--profile", choices=["backend", "data-engineering", "full-stack"], default="full-stack")
    parser.add_argument("--memory", choices=["off", "standard", "extended"], default="off")
    parser.add_argument("--agent", choices=["codex", "claude", "cursor-native"], default="codex")
    parser.add_argument("--seed", type=int, default=192)
    args = parser.parse_args()
    (ROOT / ".validation-deps").mkdir(exist_ok=True)
    if args.parity:
        print(parity(args.parity, args.profile, args.memory, args.agent, args.seed))
    else:
        prepare()
