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
        for brief in ("Dołączam swoją firmę do workspace", "Add our company to the workspace", "Nowy klient: Kłos"):
            res = self.tool(brief, "--json", script="tools/route.py")
            self.assertEqual(json.loads(res.stdout)["primary"], "workspace-client-onboarding", brief)
        res = self.tool("Dodaj post o firmie na Facebooka", "--json", script="tools/route.py")
        self.assertNotEqual(json.loads(res.stdout)["primary"], "workspace-client-onboarding")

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
        self.assertEqual(self.add("--no-task").returncode, 0)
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
