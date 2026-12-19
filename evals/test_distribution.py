"""Integration checks limited to disposable projects inside this workspace."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import shutil
import uuid
import unittest
from unittest.mock import patch
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from install import install, warn_conflicts
from validate import assemble, catalog, digest, validate, validate_sources, quality
import bindings

build = runpy.run_path(str(ROOT / "tools/build-release.py"))["build"]


class Structure(unittest.TestCase):
    def setUp(self):
        self.files = assemble("core")

    def test_unknown_reference(self):
        self.files["dev-context/SKILL.md"] += b"\n[missing](references/gone.md)"
        with self.assertRaisesRegex(ValueError, "Invalid reference"):
            validate(self.files)

    def test_release_uses_exact_pinned_spans(self):
        raw = build("core", [])[1]
        with ZipFile(io.BytesIO(raw)) as archive:
            mapping = json.loads(archive.read("manifest.json"))["bindings"]
            self.assertFalse(any("/assets/" in p for p in archive.namelist()))
            self.assertEqual(len(mapping), sum(map(len, bindings.registry().values())))
            for path, record in mapping.items():
                if record["source"] == "project":
                    continue
                origin = record.get("derived_from", record)
                repo, source = origin["source"].split("/", 1)
                original = bindings.blob(ROOT / "upstream" / repo, origin["commit"], source)
                self.assertEqual(digest(original), record["original_sha256"])
                if record["source"] == "custom":
                    self.assertEqual(origin["commit"], record["commit"])
                    continue
                lines = original.decode().splitlines()
                spans = []
                for pair in record["lines"].split(","):
                    nums = list(map(int, pair.split("-")))
                    spans.append("\n".join(lines[nums[0]-1:nums[-1]]))
                expected = ("\n\n".join(spans) + "\n").encode()
                actual = archive.read("skills/" + path)
                self.assertEqual(record["sha256"], digest(expected))
                self.assertIn(expected, actual)
                self.assertNotIn(b"<!-- source -->", actual)
                if path.endswith("/SKILL.md"):
                    continue
                self.assertEqual(expected, actual)

    def test_reject_source_drift_and_invalid_ranges(self):
        for ranges in ["0", "1-3", "1,1", "2-1", "1,"]:
            with self.subTest(ranges=ranges), self.assertRaises(ValueError):
                bindings.excerpt("a\nb", ranges)
        with patch.object(bindings, "blob", return_value=b"unreviewed\n" * 400):
            with self.assertRaisesRegex(ValueError, "Unreviewed source"):
                build("core", [])

    def test_omissions_remove_provenance(self):
        raw = build("core", ["dev-workflow", "dev-planning"])[1]
        with ZipFile(io.BytesIO(raw)) as archive:
            mapping = json.loads(archive.read("manifest.json"))["bindings"]
            self.assertFalse(any(k.startswith(("dev-workflow/", "dev-planning/")) for k in mapping))

    def test_corrupted_sources(self):
        records = bindings.verify()
        for key in ("dev-context/references/map.md", "dev-review/references/diff.md"):
            with self.assertRaises(ValueError):
                validate_sources({**self.files, key: b"changed"}, records)
        with self.assertRaises(ValueError):
            validate({**self.files, "dev-review/assets/../SKILL.md": b"hidden"})

    def test_router_conflicts(self):
        with self.assertRaisesRegex(ValueError, "Duplicate routing key"):
            bindings.unique_keys([("run", {}), ("run", {})])
        for field, error in [("role", "Single fallback"), ("when", "Duplicate")]:
            rules = bindings.registry()
            routes = rules["dev-context"]
            routes["resume"][field] = routes["map"][field]
            with patch.object(bindings.json, "loads", return_value=rules):
                with self.assertRaisesRegex(ValueError, error):
                    bindings.registry()

    def test_route_policy(self):
        records = bindings.verify()
        run = "dev-testing/SKILL.md"
        self.assertEqual(records[run]["role"], "primary")
        self.assertIn(records[run]["inline"].encode(), self.files[run])
        self.assertNotIn("dev-testing/references/run.md", self.files)
        for key, data in self.files.items():
            if "/references/" in key:
                self.assertNotIn(b"npm install", data)
                self.assertNotIn(b"Commit as the plan", data)
        records[run]["role"] = "support"
        with self.assertRaisesRegex(ValueError, "Router mismatch"):
            validate_sources(self.files, records)

    def test_quality_gate(self):
        for sample in ["a\nb\nc:", "too short\nagain", "### 3. Bad\nline\nline",
                       "### Step 1: x\ntext\n### Step 3: y", "**1. A**\nx\n**3. C**",
                       "one\ntwo\ntask-done", "one\ntwo\nthe brief", "one\ntwo\nmutation check"]:
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                quality("sample", sample)
        quality("good", "### 1. OK\n```\n### 4. example\n```\n### 2. OK")

    def test_inventory_and_extensions(self):
        inventory = bindings.inventory()
        self.assertEqual(sum(map(len, inventory.values())), 41)
        self.assertIn("brainstorming", inventory["superpowers"])
        files = assemble("data-engineering")
        for owner in ("dev-review", "dev-testing", "dev-implementation"):
            self.assertIn(owner + "/references/data-engineering.md", files)
            self.assertIn(b"(references/data-engineering.md)", files[owner + "/SKILL.md"])

    def test_cycle(self):
        self.files["dev-testing/SKILL.md"] += b"\ndev-implementation"
        with self.assertRaisesRegex(ValueError, "cycle"):
            validate(self.files)

    def test_duplicate_workflow(self):
        key = "dev-context/SKILL.md"
        self.files[key] = self.files[key].split(b"\n---\n")[0] + b"\n---\n" + (
            self.files["dev-review/SKILL.md"].split(b"\n---\n")[1])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            validate(self.files)

    def test_frontmatter_and_paths(self):
        key = "dev-context/SKILL.md"
        for bad in (b"---\nname: wrong\n---", b"C:\\private", b"/home/user/file",
                    b"../upstream/skills", b"[docs](../secret)", b"TODO"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                validate({**self.files, key: bad if bad.startswith(b"---") else self.files[key] + b"\n" + bad})

    def test_optional_and_required(self):
        files = assemble("frontend", ["dev-workflow", "dev-planning"])
        self.assertEqual(len(validate(files)), 6)
        with self.assertRaisesRegex(ValueError, "Missing dependency"):
            assemble("core", ["dev-planning"])
        with self.assertRaisesRegex(ValueError, "optional"):
            assemble("core", ["dev-testing"])

    def test_reproducible_profiles(self):
        for profile, extras in catalog()["profiles"].items():
            name, raw = build(profile, [])
            self.assertEqual((name, raw), build(profile, []))
            with ZipFile(io.BytesIO(raw)) as archive:
                actual = set(archive.namelist())
                self.assertEqual(actual, {"skills/" + key for key in assemble(profile)}
                                 | {"manifest.json", "NOTICE.txt"})
                bound = json.loads(archive.read("manifest.json"))["bindings"]
                selected = {Path(k).stem for k in actual if "dev-implementation/references/" in k
                            and k.removeprefix("skills/") not in bound}
                self.assertEqual(selected, set(extras))


class Distribution(unittest.TestCase):
    def setUp(self):
        # Inherit workspace ACLs. Windows applies an owner-only ACL to mkdtemp.
        self.root = ROOT / (".test-skills-" + uuid.uuid4().hex)
        self.root.mkdir()
        self.addCleanup(self.clean_fixture)
        self.project = self.root / "project"
        self.project.mkdir()
        self.package = self.root / "release.zip"
        self.package.write_bytes(build("full-stack", [])[1])
        self.target = self.project / ".agents/skills"
        self.rules = self.project / "AGENTS.md"
        self.rules.write_bytes(b"private rules")
        mute = contextlib.redirect_stdout(io.StringIO())
        mute.__enter__()
        self.addCleanup(mute.__exit__, None, None, None)
        self.errors = io.StringIO()
        errors = contextlib.redirect_stderr(self.errors)
        errors.__enter__()
        self.addCleanup(errors.__exit__, None, None, None)

    def clean_fixture(self):
        self.assertEqual(self.root.resolve().parent, ROOT)
        self.assertRegex(self.root.name, r"^\.test-skills-[0-9a-f]{32}$")
        shutil.rmtree(self.root)

    def tearDown(self):
        self.assertEqual(self.rules.read_bytes(), b"private rules")

    def run_install(self, **kwargs):
        install(self.package, self.project, **kwargs)

    def test_preview_nonmutating(self):
        self.run_install()
        self.assertEqual(list(self.project.iterdir()), [self.rules])

    def test_keep_existing_guide_with_routing(self):
        self.run_install(apply=True, with_routing=True)
        marked = self.rules.read_bytes()
        self.assertTrue(marked.startswith(b"private rules"))
        self.assertEqual(marked.count(b"custom-dev:routing:start"), 1)
        self.rules.write_bytes(marked + b"more rules\n")
        self.run_install(check=True, with_routing=True)
        self.run_install(apply=True, uninstall=True)
        self.assertEqual(self.rules.read_bytes(), b"private rules\n\nmore rules\n")
        self.rules.write_bytes(b"private rules")

    def test_windows_rules(self):
        for agent, filename in (("claude", "CLAUDE.md"), ("codex", "AGENTS.md")):
            guide = self.project / filename
            guide.write_bytes(b"custom\r\nrules\r\n")
            self.run_install(agent=agent, apply=True, with_routing=True)
            self.assertIn(b"routing:start -->\r\n", guide.read_bytes())
            self.run_install(agent=agent, check=True, with_routing=True)
            self.run_install(agent=agent, uninstall=True, apply=True)
            self.assertEqual(guide.read_bytes(), b"custom\r\nrules\r\n")
        self.rules.write_bytes(b"private rules")

    def test_upgrade_then_uninstall(self):
        self.run_install(apply=True, with_routing=True)
        private = self.target / "private/SKILL.md"
        private.parent.mkdir()
        private.write_bytes(b"mine")
        key = self.target / "dev-testing/references/data-engineering.md"
        self.package.write_bytes(build("data-engineering", ["dev-workflow"])[1])
        self.run_install(upgrade=True)
        self.assertFalse(key.exists())
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertTrue(key.exists())
        self.assertFalse((self.target / "dev-workflow").exists())
        self.assertNotIn(b"dev-workflow", self.rules.read_bytes())
        install(None, self.project, uninstall=True)
        self.assertTrue(key.exists())
        install(None, self.project, apply=True, uninstall=True)
        self.assertEqual(list(self.target.iterdir()), [private.parent])
        self.assertEqual(private.read_bytes(), b"mine")

    def test_marker_drift(self):
        self.run_install(apply=True, with_routing=True)
        self.rules.write_bytes(self.rules.read_bytes().replace(b"dev-review", b"changed"))
        for mode in (dict(uninstall=True, apply=True), dict(check=True, with_routing=True)):
            with self.assertRaisesRegex(ValueError, "markers"):
                self.run_install(**mode)
        self.assertTrue((self.target / ".custom-dev.json").exists())
        self.rules.write_bytes(b"private rules")

    def test_reject_bad_receipt(self):
        self.run_install(apply=True)
        path = self.target / ".custom-dev.json"
        receipt = json.loads(path.read_bytes())
        receipt["files"]["skills/../../AGENTS.md"] = digest(b"private rules")
        path.write_bytes((json.dumps(receipt, sort_keys=True, indent=2) + "\n").encode())
        with self.assertRaisesRegex(ValueError, "Unsafe receipt"):
            install(None, self.project, uninstall=True, apply=True)

    def test_upgrade_local_previous_release(self):
        previous = ROOT / "dist/custom-dev-0.3.0-core.zip"
        if not previous.exists():
            self.skipTest("Optional 0.3.0 ZIP absent")
        install(previous, self.project, apply=True)
        self.assertTrue((self.target / "dev-testing/assets").exists())
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True)
        self.assertFalse(list(self.target.glob("dev-*/assets")))
        self.assertTrue((self.target / "dev-review/references/backend.md").is_file())

    def test_upgrade_rollback(self):
        self.run_install(apply=True)
        old = self.package.read_bytes()
        self.package.write_bytes(build("data-engineering", [])[1])
        real = Path.open

        def fail(path, mode="r", *args, **kwargs):
            if mode == "xb" and path.name == "data-engineering.md":
                raise OSError("simulated failure")
            return real(path, mode, *args, **kwargs)

        with patch.object(Path, "open", fail), self.assertRaises(OSError):
            self.run_install(upgrade=True, apply=True)
        self.package.write_bytes(old)
        self.run_install(check=True)

    def test_opt_in_guide_and_existing_installation(self):
        guide = self.project / "CLAUDE.md"
        self.package.write_bytes(build("core", ["dev-workflow", "dev-planning"])[1])
        self.run_install(agent="claude", with_routing=True)
        self.assertFalse(guide.exists())
        self.run_install(agent="claude", apply=True)
        self.assertFalse(guide.exists())
        self.run_install(agent="claude", with_routing=True, apply=True)
        rule = guide.read_text(encoding="utf-8")
        self.assertIn(".claude/skills/", rule)
        self.assertIn("dev-testing", rule)
        self.assertNotIn("dev-planning", rule)
        self.assertNotIn("dev-workflow", rule)
        self.run_install(agent="claude", with_routing=True, check=True)

    def test_warn_only_about_overlap(self):
        entry = self.root / ".agents/skills/using-superpowers/SKILL.md"
        entry.parent.mkdir(parents=True)
        entry.write_bytes(b"private content")
        warn_conflicts(self.project, self.root)
        self.assertIn("using-superpowers", self.errors.getvalue())
        self.assertNotIn("private content", self.errors.getvalue())
        self.assertEqual(entry.read_bytes(), b"private content")

    def test_private_skill_preserved_and_no_partial_install(self):
        folder = self.target / "dev-workflow"
        folder.mkdir(parents=True)
        private = folder / "SKILL.md"
        private.write_bytes(b"mine")
        with self.assertRaisesRegex(ValueError, "private skill"):
            self.run_install(apply=True)
        self.assertEqual(list(self.target.iterdir()), [folder])
        self.assertEqual(private.read_bytes(), b"mine")

    def test_layouts_idempotence_and_check(self):
        for agent, dest in (("codex", ".agents"), ("antigravity", ".agents"), ("cursor", ".agents"),
                            ("claude", ".claude"), ("cursor-native", ".cursor")):
            with self.subTest(agent=agent):
                self.run_install(apply=True, agent=agent)
                folder = self.project / dest / "skills"
                self.assertEqual(len(list(folder.glob("dev-*/SKILL.md"))), 8)
                self.run_install(check=True, agent=agent)
                self.assertTrue((folder / "dev-implementation/references/backend.md").is_file())
                self.assertFalse((folder / "dev-implementation/references/devops.md").exists())

    def test_detect_drift(self):
        self.run_install(apply=True)
        edited = self.target / "dev-review/SKILL.md"
        edited.write_bytes(b"local edit")
        for mode in ({"check": True}, {"apply": True}, {"upgrade": True, "apply": True},
                     {"uninstall": True, "apply": True}):
            with self.assertRaisesRegex(ValueError, "drift"):
                self.run_install(**mode)
        self.assertEqual(edited.read_bytes(), b"local edit")

    def test_wrong_digest_and_other_profile(self):
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.run_install(apply=True, expected="0" * 64)
        self.assertFalse(self.target.exists())
        self.run_install(apply=True, expected=digest(self.package.read_bytes()))
        self.package.write_bytes(build("core", [])[1])
        with self.assertRaises(ValueError):
            self.run_install(apply=True)
        self.assertTrue((self.target / "dev-implementation/references/frontend.md").exists())

    def test_reject_tampered_zip_or_traversal_even_with_updated_manifest(self):
        raw = self.package.read_bytes()
        for key in ("skills/dev-review/SKILL.md", "skills/dev-review/../../escape.md", "tools/run.py"):
            with ZipFile(io.BytesIO(raw)) as archive:
                items = {n: archive.read(n) for n in archive.namelist()}
            items[key] = b"tampered"
            if "SKILL" not in key:
                manifest = json.loads(items["manifest.json"])
                manifest["files"][key] = digest(items[key])
                items["manifest.json"] = json.dumps(manifest).encode()
            with ZipFile(self.package, "w") as archive:
                for name, data in items.items():
                    info = ZipInfo(name)
                    info.external_attr = 0o100644 << 16
                    archive.writestr(info, data)
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.run_install(apply=True)
            self.assertFalse(self.target.exists())

    def test_refuse_link(self):
        real = Path.is_junction
        with patch.object(Path, "is_junction", lambda p: p == self.target.parent or real(p)):
            with self.assertRaisesRegex(ValueError, "Linked"):
                self.run_install(apply=True)
        self.assertFalse(self.target.exists())

    def test_rollback_io_failure(self):
        real = Path.open

        def fail_one(path, mode="r", *args, **kwargs):
            if mode == "xb" and path.parent.name == "dev-testing":
                raise OSError("simulated full disk")
            return real(path, mode, *args, **kwargs)

        with patch.object(Path, "open", fail_one), self.assertRaisesRegex(OSError, "full disk"):
            self.run_install(apply=True)
        self.assertFalse(self.target.parent.exists())
