"""Integration checks limited to disposable projects inside this workspace."""
import contextlib
import io
import json
import re
from pathlib import Path
import runpy
import sys
import shutil
import sqlite3
import uuid
import unittest
from unittest.mock import patch
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from install import install, warn_conflicts
from validate import GROUPS, grouped_path, skill_index, selection, assemble, catalog, digest, validate, validate_sources, quality
import bindings
import project as launcher

build = runpy.run_path(str(ROOT / "tools/build-release.py"))["build"]


class Structure(unittest.TestCase):
    def setUp(self):
        self.files = assemble("core", groups=["all"])

    def test_unknown_reference(self):
        self.files["dev-context/SKILL.md"] += b"\n[missing](references/gone.md)"
        with self.assertRaisesRegex(ValueError, "Invalid reference"):
            validate(self.files)

    def test_authoring_groups_map_to_logical_compiler_keys(self):
        index = (ROOT / "skills/README.md").read_text("utf8")
        for group, names in GROUPS.items():
            for name in names:
                path = f"{group}/{name}/SKILL.md"
                self.assertTrue((ROOT / "skills" / path).is_file())
                self.assertIn(f"]({path})", index)
                self.assertIn(f"{name}/SKILL.md", self.files)
                self.assertNotIn(path, self.files)

    def test_launcher_arguments(self):
        argv = "install --project ../example --agents codex antigravity claude --groups".split()
        for dev, expected in [("fe", "frontend"), ("be", "backend"), ("full-stack", "full-stack")]:
            args = launcher.parse_args(argv + ["development", "--dev", dev])
            self.assertEqual(args.dev, expected)
            self.assertEqual(len(args.agents), 2)
        self.assertEqual(launcher.parse_args(argv + ["security"]).dev, "core")
        for extra in [[], ["development"], ["all"], ["analysis", "--dev", "be"],
                      ["analysis", "--agents", "cursor-native", "codex"]]:
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                launcher.parse_args(argv + extra)

    def test_blank_or_invalid_launcher_settings(self):
        base = ["configured-install", "PROJECT=../sample app", "AGENTS=codex", "MODE=preview",
                "SKILL_GROUPS=analysis", "ROUTING=", "RECONFIGURE=", "DEV="]
        self.assertFalse(launcher.parse_args(launcher.configured_args(base)).apply)
        for invalid in ("PROJECT=", "AGENTS=", "MODE=", "MODE=write", "SKILL_GROUPS=",
                        "ROUTING=maybe", "RECONFIGURE=true", "AGENTS=codex --apply"):
            args = [invalid if x.partition("=")[0] == invalid.partition("=")[0] else x for x in base]
            with self.assertRaises(ValueError):
                launcher.configured_args(args)

    def test_reject_launcher_code_edits(self):
        with patch.object(launcher, "git", side_effect=[" M install.sh", "PROJECT=''"]):
            with self.assertRaisesRegex(ValueError, "Only edit"):
                launcher.check_local_settings()

    def test_pull_requires_clean_main(self):
        for branch, dirty in [("topic", ""), ("main", " M tools/install.py")]:
            with patch.object(launcher, "git", side_effect=[str(ROOT), branch, dirty]) as git:
                with self.assertRaises(ValueError):
                    launcher.pull()
                self.assertFalse(any(call.args[0] == "pull" for call in git.call_args_list))

    def test_release_uses_exact_pinned_spans(self):
        raw = build("core", [], ["all"])[1]
        with ZipFile(io.BytesIO(raw)) as archive:
            mapping = json.loads(archive.read("manifest.json"))["bindings"]
            self.assertFalse(any("/assets/" in p for p in archive.namelist()))
            self.assertEqual(len(mapping), sum(map(len, bindings.registry().values())))
            rows = list(bindings.matrix(bindings.verify()))[2:]
            self.assertEqual(len(rows), len(mapping))
            for row in rows:
                for link in re.findall(r"\]\(([^)]+)\)", row):
                    self.assertTrue((ROOT / "authoring" / link).is_file(), link)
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
        original = bindings.blob

        def drift(repo, commit, path):
            return original(repo, commit, path) if path == "LICENSE" else b"unreviewed\n" * 400

        with patch.object(bindings, "blob", return_value=b"changed license"):
            with self.assertRaisesRegex(ValueError, "License mismatch"):
                build("core", [])
        with patch.object(bindings, "blob", side_effect=drift):
            with self.assertRaisesRegex(ValueError, "Unreviewed source"):
                build("core", [])

    def test_omissions_remove_provenance(self):
        raw = build("core", ["dev-workflow", "dev-planning"])[1]
        with ZipFile(io.BytesIO(raw)) as archive:
            mapping = json.loads(archive.read("manifest.json"))["bindings"]
            self.assertFalse(any(k.startswith(("development/dev-workflow/", "development/dev-planning/")) for k in mapping))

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

    def test_backend_security_baseline_and_specialists(self):
        routes = bindings.registry()["dev-security"]
        self.assertEqual([k for k, r in routes.items() if r["role"] != "support"], ["baseline"])
        origins = {
            "baseline": "security-and-hardening", "model": "threat-model-analyst",
            "identity": "auth-implementation-patterns", "ownership": "security-and-hardening",
            "validation": "api-and-interface-design", "sql": "sql-code-review",
            "api": "security-and-hardening", "session": "auth-implementation-patterns",
            "secrets": "secrets-management", "data": "security-and-hardening",
            "db-permissions": "sql-code-review", "testing": "security-requirement-extraction",
            "dependencies": "dependency-upgrade",
        }
        self.assertEqual(routes.keys(), origins.keys())
        with ZipFile(io.BytesIO(build("core", [], ["security"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            self.assertEqual({p.split("/")[1] for p in meta["bindings"]}, {"dev-security"})
            for key, origin in origins.items():
                path = f"security/dev-security/references/{key}.md"
                record = meta["bindings"][path]
                self.assertIn("/" + origin + "/", record["derived_from"]["source"])
                self.assertEqual(digest(archive.read("skills/" + path)), record["sha256"])
            self.assertIn(b".custom-dev/standards.md", archive.read("skills/security/dev-security/SKILL.md"))
        self.assertIn("dev-release/references/deploy.md", assemble("core", groups=["operations"]))

    def test_backend_security_is_available_on_direct_calls_only_when_selected(self):
        readers = {"dev-database", "dev-workflow", "dev-solution", "dev-planning", "dev-implementation",
                   "dev-debugging", "dev-testing", "dev-review"}
        for profile, groups in (("backend", ["development"]), ("full-stack", ["architecture", "development"]),
                                ("core", ["architecture"])):
            base = assemble(profile, groups=groups)
            secured = assemble(profile, groups=[*groups, "security"])
            graph = validate(secured)
            self.assertEqual(graph["dev-security"], set())
            self.assertEqual({n for n, deps in graph.items() if "dev-security" in deps}, readers & graph.keys())
            for name in readers & graph.keys():
                key = name + "/SKILL.md"
                self.assertNotIn(b"dev-security", base[key])
                self.assertEqual(secured[key].count(b"dev-security"), 1)
        self.assertEqual(self.files["dev-implementation/SKILL.md"].count(b"dev-testing"), 1)

    def test_review_checklists_share_one_diff_and_verification(self):
        routes = bindings.registry()["dev-review"]
        self.assertEqual([(k, r["role"]) for k, r in routes.items() if r["role"] != "support"],
                         [("feedback", "primary"), ("acceptance", "primary"), ("diff", "default")])
        origins = {"business": "code-review", "architecture": "code-review-and-quality",
                   "code": "code-review-and-quality", "database": "sql-code-review",
                   "tests": "test-gap-audit", "security": "security-and-hardening",
                   "performance": "performance-optimization", "independent": "requesting-code-review"}
        self.assertEqual({k for k, r in routes.items() if r["role"] == "support"}, origins.keys())
        self.assertEqual(routes["acceptance"]["source"],
                         "superpowers/skills/verification-before-completion/SKILL.md")
        with ZipFile(io.BytesIO(build("backend", [], ["development"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            entry = archive.read("skills/development/dev-review/SKILL.md")
            for key, source in origins.items():
                relative = f"references/{key}.md"
                self.assertEqual(entry.count(f"({relative})".encode()), 1)
                path = "development/dev-review/" + relative
                record = meta["bindings"][path]
                self.assertIn("/" + source + "/", record["derived_from"]["source"])
                self.assertEqual(digest(archive.read("skills/" + path)), record["sha256"])
            self.assertIn("code-review", meta["upstream_skills"]["mattpocock-skills"])
            self.assertIn("sql-code-review", meta["upstream_skills"]["github-awesome-copilot"])
            self.assertIn(b".custom-dev/standards.md", entry)
        self.assertEqual(validate(assemble("core", groups=["development"]))["dev-review"], set())
        with ZipFile(io.BytesIO(build("core", [], ["analysis"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            self.assertFalse(any(k.startswith("development/dev-review/") for k in meta["bindings"]))
            self.assertNotIn("code-review", meta["upstream_skills"]["mattpocock-skills"])

    def test_review_routing_preserves_historical_versions(self):
        names = selection(["all"])
        old = launcher.install.routing_rule("codex", names, version=(0, 12, 0))
        current = launcher.install.routing_rule("codex", names)
        self.assertIn(b"code review or acceptance -> dev-review", old)
        self.assertIn(b"diff review", current)
        self.assertIn(b"proposed architecture", current)
        self.assertNotIn(b"dev-review", launcher.install.routing_rule("codex", selection(["architecture"])))

    def test_qa_triage_is_self_contained_and_scoped(self):
        routes = bindings.registry()["dev-qa-triage"]
        expected = {"verdict": "triage", "report": "bug-reproduction-brief",
                    "reproduce": "diagnosing-bugs", "impact": "incident-runbook-templates",
                    "pushback": "receiving-code-review"}
        self.assertEqual(routes.keys(), expected.keys())
        files = assemble("core", groups=["analysis"])
        self.assertEqual(validate(files)["dev-qa-triage"], set())
        with ZipFile(io.BytesIO(build("core", [], ["analysis"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            for key, origin in expected.items():
                path = f"analysis/dev-qa-triage/references/{key}.md"
                record = meta["bindings"][path]
                self.assertEqual(record["role"], "default" if key == "verdict" else "support")
                self.assertIn("/" + origin + "/", record["derived_from"]["source"])
                self.assertEqual(digest(archive.read("skills/" + path)), record["sha256"])
        with ZipFile(io.BytesIO(build("backend", [], ["development"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            self.assertFalse(any(k.startswith("analysis/dev-qa-triage/") for k in meta["bindings"]))
            self.assertNotIn("bug-reproduction-brief", meta["upstream_skills"]["github-awesome-copilot"])

    def test_debugging_routes_keep_one_investigation(self):
        routes = bindings.registry()["dev-debugging"]
        self.assertEqual([(k, r["role"]) for k, r in routes.items() if r["role"] != "support"],
                         [("intermittent", "primary"), ("localize", "primary"), ("investigate", "default")])
        self.assertEqual(routes["investigate"]["source"], "superpowers/skills/systematic-debugging/SKILL.md")
        expected = {
            "feedback": "diagnosing-bugs", "debug-api": "api-and-interface-design",
            "debug-database": "sql-optimization-patterns", "debug-concurrency": "java-hibernate-jpa",
            "debug-performance": "sql-optimization-patterns", "debug-integration": "systematic-debugging",
            "debug-regression": "diagnosing-bugs", "java-debugging": "java-debugging",
            "java-diagnostics": "java-diagnostics", "java-hibernate-jpa": "java-hibernate-jpa",
        }
        for key, source in expected.items():
            with self.subTest(key=key):
                self.assertIn(key, routes)
                self.assertEqual(routes[key]["role"], "support")
                self.assertIn("/" + source + "/", routes[key]["derived_from"]["source"])
        self.assertEqual(validate(self.files)["dev-debugging"],
                         {"dev-testing", "dev-code-standards", "dev-security", "dev-database"})
        self.assertEqual(sum(v.count(b"dev-testing") for k, v in self.files.items()
                             if k.startswith("dev-debugging/")), 1)

    def test_debugging_distribution_and_provenance(self):
        with ZipFile(io.BytesIO(build("backend", [], ["development"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            self.assertIn("diagnosing-bugs", meta["upstream_skills"]["mattpocock-skills"])
            self.assertIn("java-diagnostics", meta["upstream_skills"]["github-awesome-copilot"])
            entry = archive.read("skills/development/dev-debugging/SKILL.md")
            for name in ("api", "database", "concurrency", "performance", "integration", "regression"):
                ref = f"references/debug-{name}.md"
                self.assertEqual(entry.count(f"({ref})".encode()), 1)
                path = "development/dev-debugging/" + ref
                self.assertEqual(digest(archive.read("skills/" + path)), meta["bindings"][path]["sha256"])
        with ZipFile(io.BytesIO(build("core", [], ["analysis"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            self.assertFalse(any(k.startswith("development/dev-debugging/") for k in meta["bindings"]))
            # Triage also uses the reproduction guidance, without installing debugging.
            self.assertIn("diagnosing-bugs", meta["upstream_skills"]["mattpocock-skills"])
            self.assertNotIn("java-diagnostics", meta["upstream_skills"]["github-awesome-copilot"])

    def test_single_testing_cycle_and_read_only_modes(self):
        routes = bindings.registry()["dev-testing"]
        self.assertEqual([(key, r["role"]) for key, r in routes.items() if r["role"] != "support"],
                         [("run", "primary"), ("audit", "primary"), ("strategy", "primary"),
                          ("cycle", "default")])
        self.assertEqual(routes["cycle"]["source"], "superpowers/skills/test-driven-development/SKILL.md")
        entry = self.files["dev-testing/SKILL.md"]
        self.assertEqual(entry.count(b"(references/cycle.md)"), 1)
        self.assertIn(b"Only cycle owns", entry)
        self.assertIn(b"Make no edits", routes["run"]["inline"].encode())
        self.assertIn(b"read-only", self.files["dev-testing/references/audit.md"])
        for owner in ("dev-implementation", "dev-debugging"):
            self.assertEqual(self.files[owner + "/SKILL.md"].count(b"dev-testing"), 1)
        for path, content in self.files.items():
            if path.startswith("dev-testing/references/"):
                self.assertNotIn(b"STOP and Start Over", content)
                for phase in (b"### RED", b"### GREEN", b"### REFACTOR"):
                    self.assertEqual(content.count(phase), int(path.endswith("/cycle.md")), path)

    def test_testing_aids_in_release(self):
        expected = {
            "audit": "test-gap-audit", "requirements": "spec-driven-development",
            "partitions": "breakdown-test", "decisions": "breakdown-test", "states": "breakdown-test",
            "journey": "e2e-testing-patterns",
            "unit": "tdd", "integration": "test-driven-development", "contract": "api-and-interface-design",
            "transaction": "java-hibernate-jpa", "data": "data-quality-frameworks",
            "regression": "test-driven-development", "python": "python-testing-patterns",
            "containers": "java-testcontainers", "spring": "spring-boot-testing",
        }
        with ZipFile(io.BytesIO(build("backend", [], ["development"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            for key, origin in expected.items():
                path = f"development/dev-testing/references/{key}.md"
                record = meta["bindings"][path]
                self.assertEqual(record["role"], "primary" if key == "audit" else "support")
                self.assertIn("/" + origin + "/", record["derived_from"]["source"])
                self.assertEqual(digest(archive.read("skills/" + path)), record["sha256"])
            self.assertIn("test-gap-audit", meta["upstream_skills"]["github-awesome-copilot"])
            self.assertIn("tdd", meta["upstream_skills"]["mattpocock-skills"])
            self.assertIn(b".custom-dev/standards.md", archive.read("skills/development/dev-testing/SKILL.md"))
        with ZipFile(io.BytesIO(build("core", [], ["analysis"])[1])) as archive:
            self.assertFalse(any(p.startswith("skills/development/dev-testing/") for p in archive.namelist()))
            meta = json.loads(archive.read("manifest.json"))
            self.assertNotIn("test-gap-audit", meta["upstream_skills"]["github-awesome-copilot"])

    def test_implementation_guides_and_stack_selection(self):
        routes = bindings.registry()["dev-implementation"]
        self.assertEqual([k for k, r in routes.items() if r["role"] != "support"],
                         ["refactor", "execute", "increment"])
        self.assertEqual(routes["increment"]["role"], "default")
        expected = {
            "increment": "incremental-implementation", "execute": "executing-plans",
            "refactor": "code-simplification", "api": "source-driven-development",
            "mapping": "spec-driven-development", "service": "architecture-patterns",
            "queries": "sql-optimization-patterns", "migration": "database-migration",
            "events": "architecture-patterns",
            "transaction": "java-hibernate-jpa", "replay": "api-and-interface-design",
            "contract": "api-design-principles", "failure": "python-error-handling",
            "python": "python-design-patterns", "minimal": "aspnet-minimal-api-openapi",
            "ef": "ef-core", "spring": "java-springboot", "jpa": "java-hibernate-jpa",
        }
        self.assertEqual(routes.keys(), expected.keys())
        files = assemble("backend", groups=["development"])
        entry = files["dev-implementation/SKILL.md"]
        self.assertIn(b"verified stack only", entry)
        self.assertIn(b"No unapproved dependencies", entry)
        self.assertEqual(entry.count(b"dev-testing"), 1)
        self.assertIn(b"[checklist](references/backend.md)", entry)
        for key, name in expected.items():
            rule = routes[key]
            self.assertIn("/" + name + "/", rule.get("derived_from", rule)["source"])
            self.assertEqual(entry.count(f"(references/{key}.md)".encode()), 1)
        self.assertNotIn("dev-solution/SKILL.md", files)

    def test_implementation_aids_do_not_leak_into_a_different_group(self):
        with ZipFile(io.BytesIO(build("core", [], ["analysis"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            self.assertFalse(any(k.startswith("development/dev-implementation/") for k in meta["bindings"]))
            self.assertNotIn("ef-core", meta["upstream_skills"]["github-awesome-copilot"])
            self.assertNotIn("python-error-handling", meta["upstream_skills"]["wshobson-agents"])

    def test_standards_discovery_and_reader_scopes(self):
        path = bindings.STANDARDS_PATH.encode()
        owner = "dev-code-standards/"
        self.assertEqual({Path(k).stem for k in self.files if k.startswith(owner + "references/")},
                         {"standard", "layout", "record", "refresh", "audit"})
        for status in (b"MUST", b"INFERRED", b"PROPOSED", b"STALE"):
            self.assertIn(status, self.files[owner + "SKILL.md"])
            self.assertIn(status, launcher.install.STANDARDS_SEED)
        self.assertIn(path, self.files[owner + "SKILL.md"])
        self.assertIn(path, self.files[owner + "references/record.md"])
        for header in launcher.install.STANDARDS_SEED.splitlines()[-2:]:
            self.assertIn(header, self.files[owner + "references/record.md"])
        for name in ("context", "workflow", "planning", "solution", "implementation", "debugging",
                     "testing", "review"):
            entry = self.files[f"dev-{name}/SKILL.md"]
            self.assertEqual(entry.count(path), 1)
        limited = assemble("backend", groups=["development"])
        self.assertIn(path, limited["dev-implementation/SKILL.md"])
        self.assertNotIn(b"dev-code-standards", limited["dev-implementation/SKILL.md"])
        self.assertIn(b"dev-code-standards", self.files["dev-implementation/SKILL.md"])
        self.assertNotIn(b"learn and save", self.files["dev-review/SKILL.md"])
        self.assertNotIn(b"learn and save", self.files["dev-planning/SKILL.md"])

    def test_solution_approval_precedes_every_branch(self):
        files = assemble("core", groups=["architecture"])
        self.assertEqual(set(validate(files)), {"dev-solution", "dev-code-standards"})
        text = files["dev-solution/SKILL.md"].decode()
        guard, routes = text.split("First matching branch wins")
        for invariant in ("Approved design takes precedence", "compare only permitted variants",
                          "explicit approval", "Keep unapproved changes out of executable steps"):
            self.assertIn(invariant, guard)
        self.assertNotIn("<!-- routes -->", guard)
        self.assertLess(routes.index("impact.md"), routes.index("migration.md"))
        self.assertIn("Default [System shape", routes)
        self.assertNotIn("dev-solution/SKILL.md", assemble("backend", groups=["development"]))

    def test_solution_source_ownership(self):
        raw = build("core", [], ["architecture"])[1]
        with ZipFile(io.BytesIO(raw)) as archive:
            meta = json.loads(archive.read("manifest.json"))
        routes = {v["key"]: v for k, v in meta["bindings"].items() if k.startswith("architecture/dev-solution/")}
        expected = {"boundary": "architecture-patterns", "module": "codebase-design",
                    "improve": "improve-codebase-architecture", "map": "architecture-blueprint-generator",
                    "api": "api-and-interface-design", "web": "api-design-principles",
                    "impact": "sql-object-impact-analysis", "migration": "deprecation-and-migration",
                    "quality": "slo-implementation", "transaction": "java-hibernate-jpa",
                    "database": "sql-code-review", "ingestion": "airflow-dag-patterns"}
        self.assertEqual(routes.keys(), expected.keys())
        self.assertEqual({k for k, r in routes.items() if r["role"] == "support"}, {"map", "web"})
        for key, source in expected.items():
            origin = routes[key]["derived_from"]["source"]
            self.assertIn("/" + source + "/", origin)
            self.assertIn(source, meta["upstream_skills"][origin.split("/")[0]])
        self.assertNotIn("references", meta["upstream_skills"]["github-awesome-copilot"])

    def test_quality_gate(self):
        for sample in ["a\nb\nc:", "too short\nagain", "### 3. Bad\nline\nline",
                       "### Step 1: x\ntext\n### Step 3: y", "**1. A**\nx\n**3. C**",
                       "one\ntwo\ntask-done", "one\ntwo\nthe brief", "one\ntwo\nmutation check"]:
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                quality("sample", sample)
        quality("good", "### 1. OK\n```\n### 4. example\n```\n### 2. OK")

    def test_tracked_preflight_reports_untracked_inputs(self):
        from validate import check_tracked
        with patch("subprocess.check_output", return_value="") as git:
            check_tracked()
            self.assertIn("ls-files", git.call_args.args[0])
            self.assertIn("VERSION", git.call_args.args[0])
            self.assertIn("NOTICE.txt", git.call_args.args[0])
            self.assertNotIn("--exclude-standard", git.call_args.args[0])
        with self.assertRaisesRegex(ValueError, "Missing required inputs"):
            check_tracked(ROOT / "VERSION")
        missing = "extensions/data-testing.md\0evals/test_delivery_example.py\0"
        with patch("subprocess.check_output", return_value=missing), self.assertRaises(ValueError) as error:
            check_tracked()
        for name in missing.rstrip("\0").split("\0"):
            self.assertIn(name, str(error.exception))

    def test_database_profile_selection_and_routing(self):
        readers = {"dev-workflow", "dev-planning", "dev-solution", "dev-implementation",
                   "dev-testing", "dev-debugging", "dev-review"}
        for profile in catalog()["profiles"]:
            files = assemble(profile, groups=["development"])
            expected = profile in {"backend", "full-stack", "data-engineering"}
            self.assertEqual("dev-database/SKILL.md" in files, expected)
            self.assertEqual(set(validate(files)), selection(["development"], profile=profile))
            self.assertEqual("dev-database/SKILL.md" in assemble(profile), expected)
            self.assertNotIn("dev-database/SKILL.md", assemble(profile, groups=["security"]))
            self.assertEqual(sum(p.endswith("/" + profile + ".md") for p in files),
                             1 if profile in {"backend", "data-engineering"} else
                             3 if profile in {"frontend", "devops"} else 0)
        self.assertEqual(selection(["database"]), {"dev-database"})
        graph = validate(self.files)
        self.assertEqual(graph["dev-database"], {"dev-security"})
        self.assertEqual({k for k, edges in graph.items() if "dev-database" in edges}, readers)
        for owner in readers:
            self.assertEqual(self.files[owner + "/SKILL.md"].count(b"dev-database"), 1)
        self.assertEqual(assemble("backend", groups=["development"]),
                         assemble("backend", groups=["database", "development"]))
        self.assertNotIn("dev-database", selection(["all"], version=(0, 14, 0)))
        self.assertNotIn("dev-database", selection(["development"], profile="backend", version=(0, 14, 0)))

    def test_database_guides_and_scope(self):
        with ZipFile(io.BytesIO(build("core", [], ["database"])[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            records = meta["bindings"]
            self.assertEqual({k.split("/")[1] for k in records}, {"dev-database"})
            self.assertEqual({r["key"] for r in records.values()}, {
                "design", "sql", "optimize", "transaction", "migration", "orm", "model",
                "transform", "quality", "reconcile", "impact", "postgres-review", "postgres-plan", "jpa",
                "dataset", "dbt"})
            self.assertTrue(all(r["source"] == "custom" for r in records.values()))
            self.assertEqual(set(meta["upstream_skills"]["github-awesome-copilot"]), {
                "java-hibernate-jpa", "postgresql-code-review", "postgresql-optimization",
                "sql-code-review", "sql-object-impact-analysis", "sql-server-table-reconciliation"})
            self.assertEqual(set(meta["upstream_skills"]["wshobson-agents"]), {
                "postgresql-table-design", "data-quality-frameworks", "dbt-transformation-patterns",
                "sql-optimization-patterns", "database-migration"})
        for profile in ("core", "data-engineering"):
            files = assemble(profile)
            for owner in ("dev-implementation", "dev-testing", "dev-planning", "dev-debugging"):
                guard = files[owner + "/SKILL.md"].split(b"First matching branch")[0]
                self.assertIn(b"explicit", guard)
                self.assertIn(b"migration", guard)
            self.assertNotIn(b"Route an approved schema change through", files["dev-implementation/references/queries.md"])
        entry = self.files["dev-database/SKILL.md"].split(b"First matching branch")[0]
        for guard in (b"explicit", b"migration", b"baseline", b"disposable"):
            self.assertIn(guard, entry)

    def test_inventory_and_extensions(self):
        inventory = bindings.inventory()
        self.assertEqual(len(inventory), 6)
        self.assertIn("grilling", inventory["mattpocock-skills"])
        self.assertIn("architecture-patterns", inventory["wshobson-agents"])
        self.assertIn("threat-model-analyst", inventory["github-awesome-copilot"])
        self.assertIn("ui-ux-pro-max", inventory["nextlevelbuilder-ui-ux-pro-max-skill"])
        self.assertIn("brainstorming", inventory["superpowers"])
        files = assemble("data-engineering")
        self.assertIn("dev-implementation/references/data-engineering.md", files)
        for owner in ("dev-review", "dev-testing", "dev-implementation"):
            self.assertIn(b"dev-database", files[owner + "/SKILL.md"])

    def test_data_profile_is_scoped_to_four_owners(self):
        compiled = bindings.verify()
        owners = {"implementation": "data-engineering", "testing": "data-testing",
                  "review": "data-review", "debugging": "data-debugging"}
        changed = {f"dev-{k}/SKILL.md" for k in owners}
        changed.update(f"dev-{k}/references/{v}.md" for k, v in owners.items())
        changed.add("dev-implementation/references/backend.md")
        for groups in [["development"], ["architecture", "development", "security", "operations"], ["all"]]:
            for memory in ("off", "standard", "extended"):
                with self.subTest(groups=groups, memory=memory):
                    be, data = (assemble(p, groups=groups, memory=memory, compiled=compiled)
                                for p in ("backend", "data-engineering"))
                    self.assertEqual({k for k in be.keys() | data.keys() if be.get(k) != data.get(k)}, changed)
                    for owner, extra in owners.items():
                        self.assertIn(f"(references/{extra}.md)".encode(), data[f"dev-{owner}/SKILL.md"])
                    self.assertIn(b"Stay read-only", data["dev-review/references/data-review.md"])
                    self.assertIn(b"No job invocation", data["dev-debugging/references/data-debugging.md"])
                    self.assertIn(b"without running", data["dev-testing/references/data-testing.md"])

    def test_ingestion_vs_release_and_sensitive_data(self):
        for groups in [["database"], ["database", "security"], ["all"]]:
            files = assemble("core", groups=groups)
            graph = validate(files)
            db = files["dev-database/SKILL.md"]
            self.assertIn(b"PII", db)
            if groups == ["database"]:
                self.assertIn(b"Keep affected work read-only", db)
                self.assertEqual(graph["dev-database"], set())
            else:
                self.assertEqual(graph["dev-database"], {"dev-security"})
                self.assertIn(b"synthetic markers", files["dev-security/references/data.md"])
        rule = launcher.install.routing_rule("codex", set(graph))
        self.assertIn(b"software CI/CD pipeline, deployment or rollback -> dev-release", rule)
        self.assertIn(b"ingestion DAG or recovery design", rule)
        self.assertIn(b"ETL transforms or reconciliation -> dev-database", rule)
        self.assertIn(b"bounded replay", files["dev-implementation/SKILL.md"])
        self.assertIn(b"deterministic builds", files["dev-implementation/SKILL.md"])

    def test_group_closure_and_rules(self):
        principles = (ROOT / "authoring/engineering-principles.md").read_text("utf8").strip().encode()
        for group in [*GROUPS, "all"]:
            files = assemble("full-stack", groups=[group])
            self.assertEqual(set(validate(files)), selection([group], profile="full-stack"))
            for path in files:
                if path.endswith("/SKILL.md"):
                    self.assertEqual(files[path].count(principles), 1)
        self.assertEqual(len(selection(["all"])), 18)
        self.assertIn("dev-context", selection(["development"]))
        self.assertEqual(selection(["security"]), {"dev-security"})
        self.assertEqual(build("core", [], ["ui-ux", "analysis"]), build("core", [], ["analysis", "ui-ux"]))
        for bad in [["all", "security"], ["analysis", "analysis"], ["other"]]:
            with self.assertRaises(ValueError):
                selection(bad)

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
                self.assertEqual(actual, {"skills/" + grouped_path(key) for key in assemble(profile)}
                                 | {"manifest.json", "NOTICE.txt", "skills/index.md"})
                bound = json.loads(archive.read("manifest.json"))["bindings"]
                selected = {k.removeprefix("skills/") for k in actual if "/references/" in k
                            and k.removeprefix("skills/") not in bound}
                self.assertEqual(selected, {grouped_path(f"{owner}/references/{extra}.md")
                                            for extra in extras for owner in catalog()["targets"][extra]})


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

    def simulate_old_receipt(self, version, **overrides):
        # Recreate a flat installation inside this fixture, including its old marker.
        receipt = self.target / ".custom-dev.json"
        meta = json.loads(receipt.read_bytes())
        meta.update(version=version, **overrides)
        parts = tuple(map(int, version.split(".")))
        names = selection(meta["groups"], meta["omitted"], profile=meta["profile"], version=parts)
        for name in names:
            src, dst = self.target / grouped_path(name), self.target / name
            self.assertTrue(all(p.resolve().is_relative_to(self.root.resolve()) for p in (src, dst)))
            src.rename(dst)
            if not any(src.parent.iterdir()):
                src.parent.rmdir()
        meta["bindings"] = {k.split("/", 1)[1]: v for k, v in meta["bindings"].items()}
        meta["files"] = {re.sub(r"^skills/[^/]+/", "skills/", k): v for k, v in meta["files"].items()}
        index = self.target / "index.md"
        if parts < (0, 17, 0):
            del meta["files"]["skills/index.md"]
            index.unlink()
        else:
            entries = {n + "/SKILL.md": (self.target / n / "SKILL.md").read_bytes() for n in names}
            body = skill_index(entries, meta["profile"], meta["memory"], meta["context"], grouped=False)
            index.write_bytes(body)
            meta["files"]["skills/index.md"] = digest(body)
        receipt.write_bytes((json.dumps(meta, sort_keys=True, indent=2) + "\n").encode())
        previous = launcher.install.routing_rule("codex", names, version=parts)
        self.rules.write_bytes(b"private rules\n\n" + previous)

    def test_preview_nonmutating(self):
        self.run_install()
        self.assertEqual(list(self.project.iterdir()), [self.rules])

    def test_role_cases_have_installed_paths_with_and_without_routing(self):
        # Check path reachability only. This cannot measure model selection.
        cases = (ROOT / "evals/test-cases/scenarios.md").read_text("utf8")
        rubric = (ROOT / "evals/expected-results/rubric.md").read_text("utf8")
        expected = [f"R19-{n:02}" for n in range(1, 34)]
        routes = {}
        for line in rubric.splitlines():
            if line.startswith("| R19-"):
                case, route = (field.strip() for field in line.split("|")[1:3])
                if case in expected:
                    self.assertEqual(cases.count(f"| {case} |"), 1)
                    routes[case] = route.split(" · ")
        self.assertCountEqual(routes, expected)
        groups = ["all"]
        for memory in ("off", "standard"):
            self.package.write_bytes(build("data-engineering", [], groups, memory)[1])
            for routing in (False, True):
                project = self.root / f"{memory}-{routing}"
                project.mkdir()
                install(self.package, project, apply=True, with_routing=routing)
                target = project / ".agents/skills"
                index = (target / "index.md").read_text("utf8")
                links = dict(re.findall(r"\[(dev-[\w-]+)\]\(([^)]+)\)", index))
                guide = project / "AGENTS.md"
                self.assertEqual(guide.exists(), routing)
                rule = guide.read_text("utf8") if routing else ""
                for case, (owner, aids) in routes.items():
                    with self.subTest(case=case, routing=routing, memory=memory):
                        if owner == "planning → handover":
                            self.assertIn("dev-planning", links)
                            owner = "handover"
                        name = "dev-" + owner
                        if routing:
                            self.assertIn("-> " + name, rule)
                        entry = target / links[name]
                        self.assertEqual(entry, target / grouped_path(name) / "SKILL.md")
                        for aid in aids.split(" + "):
                            ref = f"references/{aid}.md"
                            self.assertIn(f"({ref})", entry.read_text("utf8"))
                            self.assertTrue((entry.parent / ref).is_file())
                ingestion = (target / "architecture/dev-solution/references/ingestion.md").read_text("utf8")
                self.assertNotRegex(ingestion, r"(?i)seven.day|7.day|hourly")
                for term in ("one-time import", "opaque tokens", "predecessor", "conflict boundary"):
                    self.assertIn(term, ingestion)

    def test_parity_paths_on_installed_profiles(self):
        # Check actual files and ownership hints, never infer agent behavior here.
        prompts = (ROOT / "evals/test-cases/scenarios.md").read_text("utf8")
        answers = (ROOT / "evals/expected-results/rubric.md").read_text("utf8")
        cases = [f"{prefix}-{n:02}" for prefix, count in (("PAR", 14), ("DE", 11), ("VAR", 7))
                 for n in range(1, count + 1)]
        paths = re.findall(r"^\| ((?:PAR|DE|VAR)-\d+) \| ([\w-]+)/([\w-]+) \|", answers, re.M)
        self.assertCountEqual([key for key, _, _ in paths], cases)
        for key in cases:
            self.assertEqual(prompts.count(f"| {key} |"), 1)
        groups = ["architecture", "development", "operations", "security"]
        for profile in ("backend", "data-engineering", "full-stack"):
            for memory in ("off", "standard", "extended"):
                selected = ["all"] if profile == "full-stack" else groups
                self.package.write_bytes(build(profile, [], selected, memory)[1])
                for routing in (False, True):
                    project = self.root / f"{profile}-{memory}-{routing}"
                    project.mkdir()
                    install(self.package, project, apply=True, with_routing=routing)
                    target = project / ".agents/skills"
                    index = (target / "index.md").read_text("utf8")
                    links = dict(re.findall(r"\[(dev-[\w-]+)\]\(([^)]+)\)", index))
                    self.assertEqual(len(links), 18 if profile == "full-stack" else 14)
                    rule = project / "AGENTS.md"
                    self.assertEqual(rule.exists(), routing)
                    routing_text = rule.read_text("utf8") if routing else ""
                    for key, owner, branch in paths:
                        name = "dev-" + owner
                        with self.subTest(profile=profile, memory=memory, routing=routing, case=key):
                            if owner == "ui-ux" and profile != "full-stack":
                                self.assertNotIn(name, links)
                                self.assertNotIn("-> " + name, routing_text)
                                continue
                            if routing:
                                self.assertIn("-> " + name, routing_text)
                            entry = target / links[name]
                            text = entry.read_text("utf8")
                            if branch == "route":
                                self.assertIn("Never re-enter", text)
                                continue
                            ref = f"references/{branch}.md"
                            self.assertIn(f"({ref})", text)
                            self.assertTrue((entry.parent / ref).is_file())

    def test_parity_upgrade_from_frozen_package(self):
        groups = ["architecture", "development", "operations", "security"]
        old = ROOT / "dist" / ("custom-dev-0.19.2-data-engineering-groups-" + "+".join(groups) + ".zip")
        if not old.is_file():
            self.skipTest("Frozen 0.19.2 ZIP unavailable")
        self.assertEqual(digest(old.read_bytes()), "c6ddef3b7c97f3c020d44a99bc0f929b5671b465dc25dbb80631079c37d5bfc9")
        self.package.write_bytes(build("data-engineering", [], groups)[1])
        install(old, self.project, apply=True)
        sql = self.target / "database/dev-database/references/sql.md"
        self.assertNotIn("WITH goods AS", sql.read_text("utf8"))
        install(self.package, self.project, upgrade=True, apply=True)
        self.assertIn("WITH goods AS", sql.read_text("utf8"))
        install(self.package, self.project, check=True)

    def test_packaged_totals_and_tenant_keys(self):
        # Only reviewed custom examples, only an isolated in-memory database.
        registry = json.loads((ROOT / "routing/registry.json").read_text("utf8"))
        def sql_blocks(archive, branch):
            self.assertEqual(registry["dev-database"][branch]["source"], "custom")
            path = "skills/database/dev-database/references/" + branch + ".md"
            return re.findall(r"```sql\n(.*?)\n```", archive.read(path).decode(), re.S)

        with ZipFile(self.package) as archive:
            ddl, = sql_blocks(archive, "design")
            faulty, corrected = sql_blocks(archive, "sql")
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA temp_store=MEMORY")
        def isolated(action, *args):
            if action in (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH, sqlite3.SQLITE_PRAGMA):
                return sqlite3.SQLITE_DENY
            return sqlite3.SQLITE_OK
        db.set_authorizer(isolated)
        db.executescript(ddl)
        db.execute("CREATE TABLE payments(tenant TEXT, order_id TEXT, amount INTEGER)")
        db.executemany("INSERT INTO orders VALUES (?,?)", [("T1", "A"), ("T1", "B")])
        item = "INSERT INTO items VALUES (?,?,?,?)"
        db.execute(item, ("T1", "A", 1, 40))
        for row in [("T2", "A", 1, 9), ("T1", "A", 1, 20), ("T1", "A", None, 30)]:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(item, row)
        db.executemany("INSERT INTO orders VALUES (?,?)", [("T2", "A"), ("T3", "X"), ("T3", "Y")])
        db.executemany(item, [("T1", "A", 2, 60), ("T1", "B", 1, 25), ("T2", "A", 1, 9),
                              ("T3", "X", 1, 25), ("T3", "X", 2, 25), ("T3", "X", 3, 50)])
        db.executemany("INSERT INTO payments VALUES (?,?,?)", [
            ("T1", "A", 30), ("T1", "A", 70), ("T2", "A", 8), ("T3", "X", 45), ("T3", "X", 55)])
        def read(query, tenant):
            return list(db.execute(query, {"tenant": tenant}))
        expected = [("T1", "A", 100, 100), ("T1", "B", 25, 0)]
        self.assertEqual(read(faulty, "T1"), [("T1", "A", 4, 200)])
        self.assertCountEqual(read(corrected, "T1"), expected)
        self.assertEqual(read(corrected, "T2"), [("T2", "A", 9, 8)])
        self.assertEqual(read(faulty, "T3"), [("T3", "X", 6, 200)])
        self.assertCountEqual(read(corrected, "T3"), [("T3", "X", 100, 100), ("T3", "Y", 0, 0)])
        db.execute("UPDATE items SET amount=50 WHERE tenant='T1' AND order_id='A'")
        self.assertCountEqual(read(corrected, "T1"), expected)
        self.assertEqual(db.execute("SELECT SUM(DISTINCT amount) FROM items "
                                    "WHERE tenant='T1' AND order_id='A'").fetchone(), (50,))

    def test_data_candidate_contains_role_guards(self):
        groups = ["architecture", "development", "operations", "security"]
        required = {
            "dev-solution/ingestion": ("empty intermediate page", "publication readiness", "unapplied decisions"),
            "dev-database/dataset": ("non-finite", "explicit delete", "adjudication"),
            "dev-database/quality": ("source completion", "without raw payload"),
            "dev-database/transform": ("caller transaction ownership", "fresh approval"),
            "dev-testing/data-testing": ("non-finite", "zero", "adjudication", "without running"),
            "dev-review/data-review": ("read-only", "same-cutoff", "cannot approve publication"),
            "dev-debugging/data-debugging": ("parser", "hypothesis", "no job invocation"),
        }
        with ZipFile(io.BytesIO(build("data-engineering", [], groups)[1])) as archive:
            meta = json.loads(archive.read("manifest.json"))
            for path in archive.namelist():
                if path not in {"manifest.json", "NOTICE.txt", "skills/index.md"}:
                    self.assertRegex(path, r"^skills/[a-z-]+/dev-[a-z-]+/(SKILL|references/[a-z0-9-]+)\.md$")
            for key, phrases in required.items():
                owner, ref = key.split("/")
                relative = f"references/{ref}.md"
                path = grouped_path(f"{owner}/{relative}")
                guide = archive.read("skills/" + path)
                self.assertEqual(digest(guide), meta["files"]["skills/" + path])
                self.assertIn(relative.encode(), archive.read("skills/" + grouped_path(owner) + "/SKILL.md"))
                self.assertEqual(path in meta["bindings"], not ref.startswith("data-"))
                for phrase in phrases:
                    self.assertIn(phrase, guide.decode().lower(), key)

    def test_T15_upgrade_0191_three_targets(self):
        groups = ["architecture", "development", "operations", "security"]
        old = ROOT / "dist" / ("custom-dev-0.19.1-data-engineering-groups-" + "+".join(groups) + ".zip")
        if not old.is_file():
            self.skipTest("Real 0.19.1 candidate ZIP unavailable")
        self.assertEqual(digest(old.read_bytes()), "014edde38e2ef7d7594e4eabc17bee3ba238119a5b8f1f325beef80c1477f580")
        candidate = build("data-engineering", [], groups)
        self.assertEqual(candidate, build("data-engineering", [], groups))
        self.package.write_bytes(candidate[1])
        fallback = self.root / "alternate.zip"
        fallback.write_bytes(build("backend", [], ["development"], "extended")[1])
        for agent in ("codex", "claude", "cursor-native"):
            project = self.root / agent
            project.mkdir()
            target = launcher.install.skill_target(project, agent)
            rule = project / ("CLAUDE.md" if agent == "claude" else "AGENTS.md")
            private = target / "development/user-owned/SKILL.md"
            private.parent.mkdir(parents=True)
            (project / ".custom-dev").mkdir()
            for path in (rule, private, project / bindings.STANDARDS_PATH, project / ".custom-dev/index.md"):
                path.write_bytes(b"local")

            def snapshot():
                return {p: p.read_bytes() for p in project.rglob("*") if p.is_file()}

            initial = snapshot()
            install(old, project, agent, apply=True, with_routing=True)
            before = snapshot()
            install(self.package, project, agent, upgrade=True)
            self.assertEqual(before, snapshot())
            original = Path.open

            def fail(path, mode="r", *args, **kwargs):
                if mode == "xb" and path.name == "data-review.md":
                    raise OSError("injected failure")
                return original(path, mode, *args, **kwargs)

            with patch.object(Path, "open", fail), self.assertRaisesRegex(OSError, "injected"):
                install(self.package, project, agent, upgrade=True, apply=True)
            self.assertEqual(before, snapshot())
            install(old, project, agent, check=True, with_routing=True)
            for archive in (self.package, fallback):
                install(archive, project, agent, upgrade=True, apply=True)
                install(archive, project, agent, check=True, with_routing=True)
            install(None, project, agent, uninstall=True, apply=True)
            self.assertEqual(initial, snapshot())

    def test_index_matches_packaged_skills_and_configuration(self):
        for profile, groups, omit, memory in [
            ("core", ["database"], [], "off"),
            ("core", ["database"], [], "standard"),
            ("backend", ["development"], ["dev-workflow", "dev-planning"], "off"),
            ("full-stack", ["all"], [], "extended"),
        ]:
            with self.subTest(profile=profile, memory=memory):
                raw = build(profile, omit, groups, memory, "lean")[1]
                with ZipFile(io.BytesIO(raw)) as archive:
                    body = archive.read("skills/index.md")
                    meta = json.loads(archive.read("manifest.json"))
                    self.assertEqual(meta["files"]["skills/index.md"], digest(body))
                    text = body.decode()
                    for setting in (profile, memory, "lean"):
                        self.assertIn(setting, text)
                    links = re.findall(r"\[(dev-[\w-]+)\]\(([^)]+)\)", text)
                    names = selection(groups, omit, profile=profile, memory=memory)
                    self.assertCountEqual(links, [(n, bindings.GROUP_OF[n] + "/" + n + "/SKILL.md") for n in names])
                    self.assertEqual(set(re.findall(r"\bdev-[a-z0-9-]+", text)), names)
                    for name, link in links:
                        entry = archive.read("skills/" + link).decode()
                        if name != "dev-context" or memory != "off":
                            self.assertIn(json.loads(entry.splitlines()[2].split(": ", 1)[1]), text)

    def test_index_upgrade_and_reconfigure_keep_memory_separate(self):
        memory_index = self.project / ".custom-dev/index.md"
        memory_index.parent.mkdir()
        memory_index.write_bytes(b"private memory")
        index = self.target / "index.md"
        old = ROOT / "dist/custom-dev-0.16.0-core.zip"
        if old.is_file():
            install(old, self.project, apply=True, with_routing=True)
        else:
            self.run_install(apply=True, with_routing=True)
            self.simulate_old_receipt("0.16.0")
        self.assertFalse(index.exists())
        self.assertNotIn(b"skills/index.md", self.rules.read_bytes())
        self.run_install(upgrade=True)
        self.assertFalse(index.exists())
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertIn(b".agents/skills/index.md", self.rules.read_bytes())
        self.assertIn(b"dev-implementation", index.read_bytes())
        self.package.write_bytes(build("core", [], ["security"])[1])
        self.run_install(upgrade=True, apply=True)
        self.assertNotIn(b"dev-implementation", index.read_bytes())
        self.assertIn(b"security/dev-security/SKILL.md", index.read_bytes())
        self.run_install(uninstall=True, apply=True)
        self.assertFalse(index.exists())
        self.assertEqual(memory_index.read_bytes(), b"private memory")

    def test_upgrade_flat_index_and_preserve_private_sibling(self):
        old = ROOT / "dist/custom-dev-0.17.0-backend-groups-development+security.zip"
        self.package.write_bytes(build("backend", [], ["development", "security"])[1])
        if old.is_file():
            install(old, self.project, apply=True, with_routing=True)
        else:
            self.run_install(apply=True, with_routing=True)
            self.simulate_old_receipt("0.17.0")
        index = self.target / "index.md"
        private = self.target / "development/local/SKILL.md"
        private.parent.mkdir(parents=True)
        private.write_bytes(b"private")
        flat = self.target / "dev-review"
        grouped = self.target / "development/dev-review"
        self.run_install(upgrade=True)
        self.assertIn(b"](dev-review/SKILL.md)", index.read_bytes())
        self.assertTrue((flat / "SKILL.md").is_file())
        self.assertFalse(grouped.exists())
        grouped.mkdir()
        with self.assertRaisesRegex(ValueError, "private skill"):
            self.run_install(upgrade=True, apply=True)
        grouped.rmdir()
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertIn(b"](development/dev-review/SKILL.md)", index.read_bytes())
        self.assertFalse(list(self.target.glob("dev-*")))
        self.assertTrue((grouped / "SKILL.md").is_file())
        self.run_install(uninstall=True, apply=True)
        self.assertFalse(grouped.exists())
        self.assertFalse((self.target / "security").exists())
        self.assertEqual(private.read_bytes(), b"private")

    def test_grouped_upgrade_rollback(self):
        self.run_install(apply=True, with_routing=True)
        self.simulate_old_receipt("0.17.0")
        before = launcher.install.installed(self.target)
        rule = self.rules.read_bytes()
        original = Path.open

        def fail_index(path, mode="r", *args, **kwargs):
            if mode == "xb" and path == self.target / "index.md":
                raise OSError("simulated disk failure")
            return original(path, mode, *args, **kwargs)

        with patch.object(Path, "open", fail_index), self.assertRaisesRegex(OSError, "disk failure"):
            self.run_install(upgrade=True, apply=True)
        self.assertEqual(launcher.install.installed(self.target), before)
        self.assertFalse((self.target / "development").exists())
        self.assertEqual(self.rules.read_bytes(), rule)
        install(None, self.project, uninstall=True, apply=True)

    def test_grouped_018_upgrade_role_change_and_rollback(self):
        old = ROOT / "dist/custom-dev-0.18.0-full-stack-groups-all-memory-extended-context-thorough.zip"
        if old.is_file():
            install(old, self.project, apply=True, with_routing=True)
        else:
            self.package.write_bytes(build("full-stack", [], ["all"], "extended", "thorough")[1])
            self.run_install(apply=True, with_routing=True)
            receipt = self.target / ".custom-dev.json"
            meta = json.loads(receipt.read_bytes())
            meta["version"] = "0.18.0"
            receipt.write_bytes((json.dumps(meta, sort_keys=True, indent=2) + "\n").encode())
            self.rules.write_bytes(b"private rules\n\n" + launcher.install.routing_rule(
                "codex", selection(["all"]), version=(0, 18, 0), memory="extended", context="thorough"))
        private = self.target / "development/local/SKILL.md"
        private.parent.mkdir()
        memory = self.project / ".custom-dev/index.md"
        standards = self.project / bindings.STANDARDS_PATH
        for path in (private, memory, standards):
            path.write_bytes(b"preserve")
        before = launcher.install.installed(self.target)
        rule = self.rules.read_bytes()
        self.assertIn(b"pipeline permissions", rule)
        self.package.write_bytes(build("data-engineering", [], ["all"], "standard")[1])
        self.run_install(upgrade=True)
        self.assertEqual(launcher.install.installed(self.target), before)
        original = Path.open

        def fail_review(path, mode="r", *args, **kwargs):
            if mode == "xb" and path.name == "data-review.md":
                raise OSError("interrupted")
            return original(path, mode, *args, **kwargs)

        with patch.object(Path, "open", fail_review), self.assertRaisesRegex(OSError, "interrupted"):
            self.run_install(upgrade=True, apply=True)
        self.assertEqual(launcher.install.installed(self.target), before)
        self.assertEqual(self.rules.read_bytes(), rule)
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertIn(b"ingestion DAG", self.rules.read_bytes())
        self.assertIn(b"CI/CD", (self.target / "index.md").read_bytes())
        review = self.target / "development/dev-review/references/data-review.md"
        self.assertTrue(review.is_file())
        self.package.write_bytes(build("backend", [], ["development"])[1])
        self.run_install(upgrade=True, apply=True)
        self.assertFalse(review.exists())
        self.run_install(uninstall=True, apply=True)
        for path in (private, memory, standards):
            self.assertEqual(path.read_bytes(), b"preserve")

    def test_index_private_collision_and_local_drift(self):
        self.target.mkdir(parents=True)
        path = self.target / "index.md"
        path.write_bytes(b"private")
        with self.assertRaisesRegex(ValueError, "Existing file"):
            self.run_install(apply=True)
        self.assertEqual(list(self.target.iterdir()), [path])
        self.assertEqual(path.read_bytes(), b"private")
        path.unlink()
        self.run_install(apply=True)
        self.assertTrue(path.is_file())
        path.write_bytes(b"local edits")
        for flags in [dict(check=True), dict(upgrade=True, apply=True), dict(uninstall=True, apply=True)]:
            with self.assertRaisesRegex(ValueError, "drift"):
                self.run_install(**flags)
            self.assertEqual(path.read_bytes(), b"local edits")

    def test_sibling_project_only(self):
        source = self.root / "skill"
        source.mkdir()
        self.assertEqual(launcher.sibling(Path("../project"), source), self.project)
        for path in [source, self.root, source / "missing", ROOT]:
            with self.assertRaises(ValueError):
                launcher.sibling(path, source)

    def test_multi_agent_upgrade_preserves_each_selection(self):
        selections = {"codex": ("frontend", ["development", "ui-ux"], ["dev-workflow"]),
                      "claude": ("core", ["analysis"], [])}
        def save(filename, data):
            path = self.root / filename
            path.write_bytes(data)
            return path

        with patch.object(launcher.runpy, "run_path", return_value={"build": build, "save": save}):
            launcher.deploy(self.project, selections, False, False)
            self.assertEqual(list(self.project.iterdir()), [self.rules])
            launcher.deploy(self.project, selections, True, False)
            before = {agent: launcher.previous(self.project, agent) for agent in selections}
            self.assertEqual(before, selections)
            launcher.deploy(self.project, before, True, True)
            self.assertTrue((self.target / "development/dev-testing/references/frontend.md").is_file())
            self.assertFalse((self.target / "development/dev-workflow").exists())
            self.assertFalse((self.project / ".claude/skills/development/dev-testing").exists())

    def test_drift_in_second_agent_prevents_first_write(self):
        self.run_install(agent="claude", apply=True)
        changed = self.project / ".claude/skills/development/dev-testing/SKILL.md"
        changed.write_bytes(b"private")
        self.run_install(apply=True)
        before = (self.target / ".custom-dev.json").read_bytes()
        self.package.write_bytes(build("core", [], ["security"])[1])
        with self.assertRaisesRegex(ValueError, "drift"):
            plans = [launcher.install.plan_install(self.package, self.project, agent, upgrade=True)
                     for agent in ("codex", "claude")]
            launcher.install.commit_plans(plans, self.project, True)
        self.assertEqual((self.target / ".custom-dev.json").read_bytes(), before)
        self.assertEqual(changed.read_bytes(), b"private")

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
        key = self.target / "development/dev-implementation/references/data-engineering.md"
        self.package.write_bytes(build("data-engineering", ["dev-workflow"])[1])
        self.run_install(upgrade=True)
        self.assertFalse(key.exists())
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertTrue(key.exists())
        self.assertFalse((self.target / "development/dev-workflow").exists())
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
        with self.assertRaisesRegex(ValueError, "Unsafe receipt|Invalid skill group"):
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
        self.assertTrue((self.target / "development/dev-implementation/references/backend.md").is_file())

    def test_shared_standards_survive_reconfigure_upgrade_and_uninstall(self):
        path = self.project / bindings.STANDARDS_PATH
        self.package.write_bytes(build("backend", [], ["architecture", "development"])[1])
        agents = ("codex", "claude")
        plans = [launcher.install.plan_install(self.package, self.project, agent, with_routing=True)
                 for agent in agents]
        launcher.install.commit_plans(plans, self.project, False)
        self.assertFalse(path.parent.exists())
        launcher.install.commit_plans(plans, self.project, True)
        self.assertEqual(path.read_bytes(), launcher.install.STANDARDS_SEED)
        learned = path.read_bytes() + b"| A1 | MUST | api/* | No raw writes | ADR-7 | import check |\n"
        path.write_bytes(learned)
        for guide in (self.rules, self.project / "CLAUDE.md"):
            self.assertEqual(guide.read_bytes().count(bindings.STANDARDS_PATH.encode()), 1)
        for agent in agents:
            self.run_install(check=True, agent=agent, with_routing=True)
        self.package.write_bytes(build("core", [], ["architecture"])[1])
        self.run_install(upgrade=True, agent="claude", apply=True)
        self.run_install(uninstall=True, agent="claude", apply=True)
        self.package.write_bytes(build("frontend", [], ["development"])[1])
        self.run_install(upgrade=True, apply=True)
        self.assertFalse((self.target / "architecture/dev-code-standards").exists())
        self.assertNotIn(bindings.STANDARDS_PATH.encode(), self.rules.read_bytes())
        self.assertIn(bindings.STANDARDS_PATH.encode(), (self.target / "development/dev-review/SKILL.md").read_bytes())
        self.run_install(uninstall=True, apply=True)
        self.assertEqual(path.read_bytes(), learned)

    def test_standards_preexisting_file_and_separate_project(self):
        path = self.project / bindings.STANDARDS_PATH
        path.parent.mkdir()
        path.write_bytes(b"project-owned\r\n")
        self.package.write_bytes(build("core", [], ["architecture"])[1])
        self.run_install(apply=True)
        self.assertEqual(path.read_bytes(), b"project-owned\r\n")
        other = self.root / "other"
        other.mkdir()
        install(self.package, other, apply=True)
        self.assertEqual((other / bindings.STANDARDS_PATH).read_bytes(), launcher.install.STANDARDS_SEED)
        self.assertNotIn(b"project-owned", self.package.read_bytes())

    def test_standards_path_safety_and_rollback(self):
        path = self.project / bindings.STANDARDS_PATH
        self.package.write_bytes(build("core", [], ["architecture"])[1])
        real = Path.is_junction
        for link in (path, path.parent):
            with patch.object(Path, "is_junction", lambda p: p == link or real(p)):
                with self.assertRaisesRegex(ValueError, "Linked"):
                    self.run_install(apply=True)
        original = Path.open

        def fail_after_seed(file, mode="r", *args, **kwargs):
            if mode == "xb" and file.name == "SKILL.md":
                self.assertTrue(path.exists())
                raise OSError("simulated disk failure")
            return original(file, mode, *args, **kwargs)

        with patch.object(Path, "open", fail_after_seed), self.assertRaisesRegex(OSError, "disk failure"):
            self.run_install(apply=True)
        self.assertFalse(path.parent.exists())
        self.assertFalse(self.target.exists())

    def test_qa_routing_upgrade(self):
        self.package.write_bytes(build("core", [], ["analysis"])[1])
        self.run_install(apply=True, with_routing=True)
        self.simulate_old_receipt("0.11.0")
        self.assertIn(b"QA reports -> dev-qa-triage", self.rules.read_bytes())
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertIn(b"disputed defects -> dev-qa-triage", self.rules.read_bytes())
        self.assertNotIn(b"dev-debugging", self.rules.read_bytes())
        self.run_install(uninstall=True, apply=True)

    def test_solution_routing_upgrade_and_customization(self):
        old_zip = ROOT / "dist/custom-dev-0.6.0-full-stack-groups-all.zip"
        self.package.write_bytes(build("full-stack", [], ["all"])[1])
        if old_zip.is_file():
            install(old_zip, self.project, apply=True, with_routing=True)
        else:
            # Simulate the old "all" layout on a clean clone without historical ZIPs.
            self.package.write_bytes(build("core", [], sorted(set(GROUPS) - {"database"}))[1])
            self.run_install(apply=True)
            self.package.write_bytes(build("full-stack", [], ["all"])[1])
            self.simulate_old_receipt("0.6.0", groups=["all"])
        before = self.rules.read_bytes()
        self.assertIn(b"architecture options -> dev-solution", before)
        self.rules.write_bytes(before.replace(b"architecture options", b"private text"))
        with self.assertRaisesRegex(ValueError, "markers"):
            self.run_install(upgrade=True, apply=True)
        self.rules.write_bytes(before)
        self.run_install(upgrade=True, apply=True)
        self.run_install(check=True, with_routing=True)
        self.assertIn(b"change impact -> dev-solution", self.rules.read_bytes())
        self.assertTrue((self.target / "architecture/dev-solution/references/transaction.md").is_file())
        self.run_install(uninstall=True, apply=True)

    def test_database_auto_upgrade_and_profile_change(self):
        # Reproduce a pre-0.15 development receipt without the optional specialist.
        self.package.write_bytes(build("core", [], ["development"])[1])
        self.run_install(apply=True, with_routing=True)
        self.simulate_old_receipt("0.14.0", profile="data-engineering")
        profile, groups, omit = launcher.previous(self.project, "codex")
        for choice, expected in [(profile, True), ("frontend", False)]:
            self.package.write_bytes(build(choice, omit, groups)[1])
            self.run_install(upgrade=True, apply=True)
            self.run_install(check=True, with_routing=True)
            self.assertEqual((self.target / "database/dev-database/SKILL.md").exists(), expected)
            self.assertEqual(b"dev-database" in self.rules.read_bytes(), expected)
            self.assertEqual(launcher.previous(self.project, "codex"), (choice, groups, omit))
        self.run_install(uninstall=True, apply=True)

    def test_memory_policy_via_launcher_and_zip(self):
        base = ["configured-install", "PROJECT=../sample app", "AGENTS=codex", "MODE=preview",
                "SKILL_GROUPS=database", "MEMORY=standard", "CONTEXT=lean"]
        args = launcher.parse_args(launcher.configured_args(base))
        self.assertEqual((args.memory, args.context), ("standard", "lean"))
        for invalid in ["MEMORY=unknown", "CONTEXT=skip"]:
            with self.assertRaises(ValueError):
                launcher.configured_args(base + [invalid])
        self.assertEqual(set(validate(assemble("core", groups=["database"]))), {"dev-database"})
        for mode in ["standard", "extended"]:
            files = assemble("core", groups=["database"], memory=mode, context="lean")
            self.assertEqual(validate(files), {"dev-database": {"dev-context"}, "dev-context": set()})
            self.assertIn(b"matching object", files["dev-database/SKILL.md"])
            self.assertIn(b"Never execute", files["dev-context/SKILL.md"])
            self.assertEqual(b"fingerprints" in files["dev-context/SKILL.md"], mode == "extended")
            for name in ["lessons", "checkpoint", "memory", "record", "resume"]:
                self.assertIn(f"dev-context/references/{name}.md", files)
        with self.assertRaises(ValueError):
            assemble("core", memory="bogus")
        with self.assertRaises(ValueError):
            assemble("core", context="skip")

    def test_memory_off_enabled_reconfigure_and_uninstall(self):
        user = self.project / ".custom-dev"
        (user / "tasks").mkdir(parents=True)
        (user / "tasks/BE-01.md").write_bytes(b"private draft")
        (user / "standards.md").write_bytes(b"preserve standards")
        before = {p: p.read_bytes() for p in user.rglob("*") if p.is_file()}
        groups = ["database"]
        for n, (mode, context) in enumerate([("off", "balanced"), ("standard", "lean"),
                                             ("extended", "thorough"), ("off", "balanced")]):
            self.package.write_bytes(build("core", [], groups, mode, context)[1])
            self.run_install(upgrade=bool(n), with_routing=True)
            self.run_install(upgrade=bool(n), with_routing=True, apply=True)
            self.run_install(check=True, with_routing=True)
            self.assertEqual(launcher.previous(self.project, "codex", policy=True),
                             ("core", groups, [], mode, context))
            self.assertEqual(b"resume ID" in self.rules.read_bytes(), mode != "off")
            self.assertEqual((self.target / "analysis/dev-context").exists(), mode != "off")
            self.assertNotIn(b"private draft", self.package.read_bytes())
        self.run_install(uninstall=True, apply=True)
        self.assertEqual(before, {p: p.read_bytes() for p in user.rglob("*") if p.is_file()})

    def test_memory_update_preserves_per_target_selection(self):
        selections = {"codex": ("core", ["documentation"], [], "standard", "lean"),
                      "claude": ("core", ["database"], [], "extended", "thorough")}
        def save(filename, data):
            path = self.root / filename
            path.write_bytes(data)
            return path
        with patch.object(launcher.runpy, "run_path", return_value={"build": build, "save": save}):
            launcher.deploy(self.project, selections, True, False)
            self.assertFalse((self.project / ".custom-dev").exists())
            saved = {agent: launcher.previous(self.project, agent, policy=True) for agent in selections}
            launcher.deploy(self.project, saved, True, True)
            self.assertEqual(selections, saved)
            self.assertFalse((self.project / ".custom-dev").exists())

    def test_upgrade_group_selection(self):
        previous = ROOT / "dist/custom-dev-0.4.0-core.zip"
        if previous.exists():
            install(previous, self.project, apply=True, with_routing=True)
        else:
            self.run_install(apply=True, with_routing=True)
        for groups, expected in [(["all"], 18), (["security", "operations"], 3), ([], 9)]:
            self.package.write_bytes(build("backend", [], groups)[1])
            self.run_install(upgrade=True, apply=True)
            self.run_install(check=True, with_routing=True)
            self.assertEqual(len(list(self.target.glob("*/dev-*/SKILL.md"))), expected)
            self.assertEqual(b"dev-security" in self.rules.read_bytes(), bool(groups))
        self.run_install(uninstall=True, apply=True)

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
                self.assertEqual(len(list(folder.glob("*/dev-*/SKILL.md"))), 9)
                self.assertTrue((folder / "database/dev-database/SKILL.md").is_file())
                self.assertTrue((folder / "index.md").is_file())
                rule = launcher.install.package_rule(agent, launcher.install.installed(folder))
                self.assertIn(f"{dest}/skills/index.md".encode(), rule)
                self.run_install(check=True, agent=agent)
                self.assertTrue((folder / "development/dev-implementation/references/backend.md").is_file())
                self.assertFalse((folder / "development/dev-implementation/references/devops.md").exists())

    def test_detect_drift(self):
        self.run_install(apply=True)
        edited = self.target / "development/dev-review/SKILL.md"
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
        self.assertTrue((self.target / "development/dev-implementation/references/frontend.md").exists())

    def test_reject_tampered_zip_or_traversal_even_with_updated_manifest(self):
        raw = self.package.read_bytes()
        for key in ("skills/development/dev-review/SKILL.md", "skills/development/dev-review/../../escape.md",
                    "skills/analysis/dev-review/SKILL.md", "skills/dev-review/SKILL.md",
                    "skills/index.md", "tools/run.py"):
            with ZipFile(io.BytesIO(raw)) as archive:
                items = {n: archive.read(n) for n in archive.namelist()}
            items[key] = b"tampered"
            if key != "skills/development/dev-review/SKILL.md":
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
