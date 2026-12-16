"""Client onboarding: tools/client.py folders, audit task, FACTS pointer, engine audit and subagent context."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
ENGINE = PACKAGE / "workspace-skills" / "company-brain-builder"
HAS_ENGINE_DEPS = all(importlib.util.find_spec(m) for m in ("jsonschema", "PIL"))


class ClientOnboardingTest(unittest.TestCase):
    lang = "en"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        result = subprocess.run([sys.executable, str(PACKAGE / "install_files.py"), "--shared", tmp.name, "--apply",
                                 "--summary-only", "--lang", self.lang], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.ws = Path(tmp.name) / "jarvis-workspace"

    def tool(self, *args, script="tools/client.py"):
        return subprocess.run([sys.executable, str(self.ws / script), *map(str, args)], cwd=self.ws,
                              capture_output=True, text=True, encoding="utf-8")

    def add(self, *extra):
        return self.tool("add", "Northgate Loaf", "--url", "northgate.example", "--competitor", "https://rival.example", *extra)

    def test_add_creates_folders_task_and_pointer(self):
        res = self.add()
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        folder = self.ws / "projects" / "northgate-loaf"
        for rel in ("client.json", "CLIENT.md", "CONTEXT.md", "brief.md", "reference/README.md", "assets/README.md",
                    "brain/output/AGENT_CONTEXT.md", "brain/output/approved_claims.json"):
            self.assertTrue((folder / rel).is_file(), rel)
        info = json.loads((folder / "client.json").read_text(encoding="utf-8"))
        self.assertEqual((info["stage"], info["url"], info["task"]), ("new", "https://northgate.example", "BRAIN-NORTHGATE-LOAF"))
        claims = json.loads((folder / "brain/output/approved_claims.json").read_text(encoding="utf-8"))
        self.assertEqual(claims["claims"], [])
        self.assertIn("BRAIN-NORTHGATE-LOAF", (self.ws / "TASKS.md").read_text(encoding="utf-8"))
        facts = (self.ws / "memory/FACTS.md").read_text(encoding="utf-8")
        self.assertIn("projects/northgate-loaf/brain/output/AGENT_CONTEXT.md", facts)
        self.assertLess(facts.index("clients:start"), facts.index("facts:start"))
        for script, args in (("tools/check.py", []), ("tools/fact.py", ["check"]), ("tools/task.py", ["check"]),
                             ("tools/client.py", ["check"])):
            res = self.tool(*args, script=script)
            self.assertEqual(res.returncode, 0, f"{script}: {res.stdout}{res.stderr}")
        # Adding a fact keeps the client pointers; client.py keeps the facts index.
        self.assertEqual(self.tool("add", "Opens at 9", "--source", "brief", "--scope", "hours", script="tools/fact.py").returncode, 0)
        facts = (self.ws / "memory/FACTS.md").read_text(encoding="utf-8")
        self.assertIn("Company brain for Northgate Loaf", facts)
        self.assertIn("Opens at 9", facts)

    def test_duplicates_are_refused(self):
        self.assertEqual(self.add().returncode, 0)
        again = self.tool("add", "Northgate Loaf", "--no-task")
        self.assertEqual(again.returncode, 1)
        self.assertIn("already exists", again.stderr)
        same_site = self.tool("add", "Other name", "--url", "https://www.northgate.example/about", "--no-task")
        self.assertEqual(same_site.returncode, 1)
        self.assertIn("already onboarded", same_site.stderr)
        for bad in (["add", "X", "--slug", "../evil"], ["add", "X", "--url", "javascript:alert(1)"], ["context", "../x"]):
            self.assertEqual(self.tool(*bad).returncode, 1, bad)

    def test_audit_waits_for_crawl_ok_and_falls_back_to_manual(self):
        self.assertEqual(self.add("--no-task").returncode, 0)
        waiting = self.tool("audit", "northgate-loaf")
        self.assertEqual(waiting.returncode, 3, waiting.stdout + waiting.stderr)
        self.assertIn("--crawl", waiting.stdout)
        empty = self.ws / "no-engine"
        empty.mkdir()
        manual = self.tool("--engine", empty, "audit", "northgate-loaf", "--crawl")
        self.assertEqual(manual.returncode, 2, manual.stdout + manual.stderr)
        self.assertIn("manual mode", manual.stdout)
        # A past approval must not grant permission to fetch again after a failure.
        retry = self.tool("--engine", empty, "audit", "northgate-loaf")
        self.assertEqual(retry.returncode, 3, retry.stdout + retry.stderr)
        self.assertIn("https://northgate.example", retry.stdout)
        self.assertIn("https://rival.example", retry.stdout)

    def test_context_lists_role_files_and_warns(self):
        self.assertEqual(self.add("--no-task").returncode, 0)
        (self.ws / "projects/northgate-loaf/reference/voice.md").write_text("# Voice\n", encoding="utf-8")
        res = self.tool("context", "northgate-loaf", "--role", "nova", "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["files"][:3], ["projects/northgate-loaf/CLIENT.md",
                                             "projects/northgate-loaf/brain/output/AGENT_CONTEXT.md",
                                             "projects/northgate-loaf/brain/output/approved_claims.json"])
        self.assertIn("projects/northgate-loaf/reference/voice.md", data["files"])
        self.assertTrue(all((self.ws / f).is_file() for f in data["files"]))
        self.assertTrue(any("public copy blocked" in w for w in data["warnings"]))
        self.assertEqual(self.tool("context", "northgate-loaf", "--role", "nobody").returncode, 1)
        self.assertEqual(self.tool("context", "missing-client").returncode, 1)

    def test_router_sends_onboarding_briefs(self):
        for brief in ("Dołączam swoją firmę do workspace", "Add our company to the workspace", "Nowy klient: Kłos",
                      "Dodaj firmę Kłos", "Dodaj nowego klienta", "Dodaj klienta", "Register a new client",
                      "Dodaj firme Klos", "Chcę dodać nową firmę", "Onboard a new client for marketing"):
            with self.subTest(brief=brief):
                skill = json.loads(self.tool(brief, "--json", script="tools/route.py").stdout)
                team = json.loads(self.tool(brief, script="tools/team_route.py").stdout)
                self.assertEqual(skill["next_skill"], "workspace-client-onboarding")
                self.assertTrue((self.ws / ".agents/skills" / skill["next_skill"] / "SKILL.md").is_file())
                self.assertEqual((team["primary"], team["reviewer"], team["needsReview"]), ("athena", "sentinel", False))
                self.assertEqual(team["candidates"][0], "athena")
        for brief in ("Dodaj post o firmie na Facebooka", "Onboarding a new employee", "Write a proposal for a new client",
                      "Przygotuj ofertę dla nowego klienta", "Nowy klient prosi o ofertę", "Dodaj klienta do CRM"):
            skill = json.loads(self.tool(brief, "--json", script="tools/route.py").stdout)
            self.assertNotEqual(skill["primary"], "workspace-client-onboarding", brief)
            team = json.loads(self.tool(brief, script="tools/team_route.py").stdout)
            self.assertNotEqual(team["primary"], "athena", brief)
            if "client" in brief or "klient" in brief:
                self.assertEqual(team["primary"], "vega", brief)
        mixed = "Dodaj firmę i sprawdź grafikę"
        self.assertEqual(json.loads(self.tool(mixed, "--json", script="tools/route.py").stdout)["status"], "ambiguous")
        team = json.loads(self.tool(mixed, script="tools/team_route.py").stdout)
        self.assertEqual((team["primary"], team["needsReview"]), ("jarvis", True))

    def test_conflicting_task_blocks_audit_until_repaired(self):
        tid = "BRAIN-NORTHGATE-LOAF"
        existing = self.tool("add", tid, "--owner", "VEGA", "--goal", "Other work", "--accept", "Proposal",
                             "--due", "2035-01-01", script="tools/task.py")
        self.assertEqual(existing.returncode, 0, existing.stderr)
        board = self.ws / "TASKS.md"
        original = board.read_bytes()
        folder = self.ws / "projects/northgate-loaf"
        # No network even on regression. The empty engine would report manual mode (exit 2).
        empty = self.ws / "empty"
        empty.mkdir()
        failed = self.tool("--engine", empty, "add", "Northgate Loaf", "--url", "northgate.example", "--crawl")
        self.assertEqual(failed.returncode, 1, failed.stdout + failed.stderr)
        self.assertIn(tid, failed.stderr)
        self.assertIn("already exists", failed.stderr)
        self.assertNotIn("manual mode", failed.stdout)
        self.assertTrue((folder / "CLIENT.md").is_file())
        card = folder / "client.json"
        info = json.loads(card.read_text(encoding="utf-8"))
        self.assertIsNone(info["task"])
        self.assertFalse(info["crawl_ok"])
        self.assertEqual(info["pending_task"]["id"], tid)
        self.assertEqual(self.tool("check").returncode, 1)
        context = json.loads(self.tool("context", info["slug"], "--role", "athena", "--json").stdout)
        self.assertIsNone(context["auditTask"])
        self.assertTrue(any(tid in line for line in context["warnings"]))
        retry = self.tool("--engine", empty, "audit", info["slug"], "--crawl")
        self.assertEqual(retry.returncode, 1)
        self.assertEqual(board.read_bytes(), original)

        # Resolve the collision on the pending card only, never taking over VEGA's task.
        fixed = tid + "-2"
        info["pending_task"]["id"] = fixed
        card.write_text(json.dumps(info), encoding="utf-8")
        for _ in range(2):
            waiting = self.tool("audit", info["slug"])
            self.assertEqual(waiting.returncode, 3, waiting.stdout + waiting.stderr)
        repaired = json.loads(card.read_text(encoding="utf-8"))
        self.assertEqual(repaired["task"], fixed)
        self.assertNotIn("pending_task", repaired)
        self.assertFalse(repaired["crawl_ok"])
        rows = board.read_text(encoding="utf-8")
        self.assertIn("Other work", rows)
        self.assertEqual(rows.count(f"| {fixed} |"), 1)
        self.assertEqual(self.tool("check").returncode, 0)

    def test_workspace_handoff_preserves_task_and_needs_independent_evidence(self):
        self.assertEqual(self.add().returncode, 0)
        tid = "BRAIN-NORTHGATE-LOAF"
        self.assertEqual(self.tool("audit", "northgate-loaf").returncode, 3)
        for role in ("athena", "sentinel"):
            data = json.loads(self.tool("context", "northgate-loaf", "--role", role, "--json").stdout)
            self.assertEqual((data["auditTask"], data["role"], data["stage"]), (tid, role, "new"))
            self.assertTrue(data["warnings"])
            self.assertTrue(all(path.startswith("projects/northgate-loaf/") for path in data["files"]))
        self.assertEqual(self.tool("set", tid, "--status", "done", script="tools/task.py").returncode, 1)
        self.assertEqual((self.ws / "TASKS.md").read_text(encoding="utf-8").count(f"| {tid} |"), 1)

    def test_team_fit_matches_needs_to_optional_agents(self):
        cases = (
            ("Bakery with two shops, lots of Google reviews, we are hiring a new employee and want to know our margin",
             {"local", "talent", "ledger"}),
            ("Piekarnia z dwoma punktami, dużo opinii w Mapach Google, szukamy nowego pracownika, chcemy znać marżę",
             {"local", "talent", "ledger"}),
            ("We are a small web agency building WordPress and Shopify stores for clients", {"stack"}),
            ("Obsługa klienta tonie w reklamacjach i zwrotach, potrzebujemy FAQ i chatbota", {"care"}),
            ("Weekly KPI dashboard: conversion rate and funnel from our shop analytics", {"metric"}),
            ("Mamy brief klienta i przekazanie projektu", {"brief"}),
            ("Potrzebuję ogłoszenie o pracę dla piekarza", {"talent"}),
        )
        for text, expected in cases:
            res = self.tool(text, "--json", script="tools/team_fit.py")
            self.assertEqual(res.returncode, 0, res.stderr)
            found = {a["id"] for a in json.loads(res.stdout)["agents"]}
            self.assertTrue(expected <= found, f"{text}: {found}")
        heard = json.loads(self.tool("Chcemy znać marżę", "--json", script="tools/team_fit.py").stdout)
        self.assertIn("marżę", heard["agents"][0]["matched"])  # the owner's own word, not "marze"
        agency = json.loads(self.tool("We are a web agency", "--json", script="tools/team_fit.py").stdout)
        self.assertEqual([p["id"] for p in agency["packs"]], ["web-studio"])
        plain = json.loads(self.tool("Write a post about our promotion", "--json", script="tools/team_fit.py").stdout)
        self.assertEqual((plain["agents"], plain["packs"]), ([], []))
        self.assertEqual(self.tool(script="tools/team_fit.py").returncode, 2)

    def test_add_with_about_saves_the_suggested_agents(self):
        res = self.add("--no-task", "--about", "Two bakeries, many Google reviews, hiring a baker")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        folder = self.ws / "projects/northgate-loaf"
        info = json.loads((folder / "client.json").read_text(encoding="utf-8"))
        self.assertIn("local", info["team_fit"]["agents"])
        self.assertIn("LOCAL", (folder / "CLIENT.md").read_text(encoding="utf-8"))
        agency = self.tool("add", "Pixel Works", "--no-task", "--about", "We are a web agency")
        self.assertEqual(agency.returncode, 0, agency.stdout + agency.stderr)
        card = (self.ws / "projects/pixel-works/CLIENT.md").read_text(encoding="utf-8")
        self.assertIn("packs/web-studio/README.md", card)
        self.assertNotIn("core team only", card)
        # The onboarding templates alone must not suggest anyone.
        self.assertEqual(self.tool("add", "Plain Co", "--no-task").returncode, 0)
        plain = json.loads((self.ws / "projects/plain-co/client.json").read_text(encoding="utf-8"))
        self.assertEqual(plain["team_fit"]["agents"], [])
        with (self.ws / "projects/plain-co/brief.md").open("a", encoding="utf-8") as brief:
            brief.write("- Goals for the next 90 days: answer every customer complaint within a day\n")
        refit = self.tool("fit", "plain-co", "--json")
        self.assertEqual(refit.returncode, 0, refit.stderr)
        self.assertIn("care", [a["id"] for a in json.loads(refit.stdout)["agents"]])
        care = json.loads(self.tool("context", "plain-co", "--role", "care", "--json").stdout)
        self.assertEqual(care["role"], "care")
        self.assertEqual(self.tool("check").returncode, 0)

    @unittest.skipUnless(HAS_ENGINE_DEPS, "company-brain engine needs jsonschema and Pillow")
    def test_audit_builds_the_brain_with_the_engine(self):
        self.assertEqual(self.add().returncode, 0)
        folder = self.ws / "projects/northgate-loaf"
        shutil.copyfile(ENGINE / "examples/demo.json", folder / "brain/company_brain.json")
        res = self.tool("audit", "northgate-loaf")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        info = json.loads((folder / "client.json").read_text(encoding="utf-8"))
        self.assertIn(info["stage"], ("draft", "ready"))
        self.assertIsInstance(info["score"], int)
        for name in ("AGENT_CONTEXT.md", "COMPANY_BRAIN.md", "CONTENT_PLAYBOOK.md", "brand_tokens.json", "brandbook.html", "audit.json"):
            self.assertTrue((folder / "brain/output" / name).is_file(), name)
        self.assertIn(f"{info['score']}/100", (folder / "CLIENT.md").read_text(encoding="utf-8"))
        pixel = json.loads(self.tool("context", "northgate-loaf", "--role", "pixel", "--json").stdout)
        self.assertIn("projects/northgate-loaf/brain/output/brand_tokens.json", pixel["files"])
        self.assertTrue(any("brand_guidelines" in f for f in pixel["files"]))
        # Exercise the local handoff and evidence gate with the bundled fixture.
        qa = json.loads(self.tool("context", "northgate-loaf", "--role", "sentinel", "--json").stdout)
        tid = qa["auditTask"]
        self.assertEqual(tid, info["task"])
        self.assertEqual(qa["stage"], info["stage"])
        self.assertIn("projects/northgate-loaf/brain/output/COMPANY_BRAIN.md", qa["files"])
        self.assertNotIn("projects/northgate-loaf/brain/company_brain.json", qa["files"])
        self.assertEqual(self.tool("set", tid, "--status", "review", script="tools/task.py").returncode, 0)
        receipt = self.tool(tid, "--file", "projects/northgate-loaf/brain/output/audit.json",
                            "--file", "projects/northgate-loaf/brain/output/approved_claims.json", script="tools/receipt.py")
        self.assertEqual(receipt.returncode, 0, receipt.stderr)
        self.assertEqual(self.tool("set", tid, "--status", "done", script="tools/task.py").returncode, 1)
        (self.ws / "evidence" / tid / "verify.md").write_text("pass: local fixture\n", encoding="utf-8")
        self.assertEqual(self.tool("set", tid, "--status", "done", script="tools/task.py").returncode, 0)
        self.assertEqual(self.tool("check", script="tools/task.py").returncode, 0)
        for script, args in (("tools/check.py", []), ("tools/fact.py", ["check"]), ("tools/client.py", ["check"])):
            res = self.tool(*args, script=script)
            self.assertEqual(res.returncode, 0, f"{script}: {res.stdout}{res.stderr}")


class PolishClientOnboardingTest(ClientOnboardingTest):
    lang = "pl"

    def test_polish_card_and_board(self):
        self.assertEqual(self.add().returncode, 0)
        card = (self.ws / "projects/northgate-loaf/CLIENT.md").read_text(encoding="utf-8")
        self.assertIn("Karta klienta", card)
        self.assertIn("Audyt mózgu firmy", (self.ws / "TASKS.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
