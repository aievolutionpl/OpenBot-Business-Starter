"""Optional Web Studio pack, playbook consistency and the web check scripts."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
SKILLS = PACKAGE / "workspace-skills"
PACKS = {
    "web-studio": ["brief", "frame", "craft", "stack", "launch"],
    "business-ops": ["care", "ledger", "metric", "talent", "local"],
}


def all_roles():
    roles = list(MANIFEST["agents"])
    for pack in MANIFEST.get("optionalPacks", []):
        roles += pack["agents"]
    return roles


def card_path(role, lang):
    rel = role.get("card", f"agents/{role['id']}.md")
    return PACKAGE / ("workspace" if lang == "en" else "locales/pl/workspace") / rel


def playbook_path(role, lang):
    rel = f"skills/jarvis-{role['id']}/SKILL.md"
    return PACKAGE / (rel if lang == "en" else f"locales/pl/{rel}")


def run(script, *args):
    return subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True, encoding="utf-8")


class PackTest(unittest.TestCase):
    def test_optional_packs(self):
        packs = MANIFEST["optionalPacks"]
        self.assertEqual([p["id"] for p in packs], list(PACKS))
        core = {a["id"] for a in MANIFEST["agents"]}
        avatars = {(PACKAGE / a["avatar"]).read_bytes() for a in MANIFEST["agents"]}
        for pack in packs:
            ids = PACKS[pack["id"]]
            self.assertEqual([a["id"] for a in pack["agents"]], ids)
            for lang in ("en", "pl"):
                base = PACKAGE / ("workspace" if lang == "en" else "locales/pl/workspace")
                self.assertTrue((base / pack["guide"]).is_file(), f"{pack['id']} guide {lang}")
            for role in pack["agents"]:
                rid = role["id"]
                self.assertNotIn(rid, core)
                self.assertNotIn(rid, MANIFEST["channelMembers"])
                self.assertFalse(role["inChannel"])
                self.assertEqual(role["card"], f"packs/{pack['id']}/agents/{rid}.md")
                for lang in ("en", "pl"):
                    self.assertTrue(card_path(role, lang).is_file(), f"{rid} card {lang}")
                    self.assertTrue(playbook_path(role, lang).is_file(), f"{rid} playbook {lang}")
                self.assertTrue(role["i18n"]["pl"]["description"].startswith(role["marker"]))
                data = (PACKAGE / role["avatar"]).read_bytes()
                self.assertTrue(data.startswith(b"\x89PNG"))
                self.assertLess(len(data), 512 * 1024)
                self.assertEqual(data[16:20], data[20:24], f"{rid}: portrait is not square")
                self.assertNotIn(data, avatars, f"{rid}: portrait reused")
                avatars.add(data)
                # Pack cards must not land in agents/, or the dashboard would list them as active agents.
                self.assertFalse((PACKAGE / "workspace" / "agents" / f"{rid}.md").exists())

    def test_every_card_has_a_character(self):
        for role in all_roles():
            for lang, label in (("en", "Character"), ("pl", "Charakter")):
                card = card_path(role, lang).read_text(encoding="utf-8")
                row = re.search(rf"^\| \*\*{label}\*\* \| (.+) \|$", card, re.M)
                self.assertIsNotNone(row, f"{role['id']} {lang}: character row")
                self.assertGreater(len(row.group(1)), 40, f"{role['id']} {lang}: character too short")

    def test_catalog_matches_manifest(self):
        catalog = json.loads((PACKAGE / "workspace" / "packs" / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual({p["id"]: [a["id"] for a in p["agents"]] for p in catalog["packs"]}, PACKS)
        for pack in catalog["packs"]:
            self.assertTrue(pack["fits"], pack["id"])
            for agent in pack["agents"]:
                self.assertGreaterEqual(len(agent["fits"]), 5, agent["id"])
                self.assertEqual(set(agent["name"]), {"en", "pl"})
                self.assertEqual(set(agent["does"]), {"en", "pl"})
                self.assertEqual(len(agent["fits"]), len(set(agent["fits"])), agent["id"])

    def test_cards_and_playbooks_match_manifest(self):
        for role in all_roles():
            rec = role["recommendedSkills"]
            self.assertGreaterEqual(len(rec), 5, role["id"])
            for skill in rec:
                self.assertTrue((SKILLS / skill / "SKILL.md").is_file(), f"{role['id']}: {skill}")
            for lang, label, table in (("en", "Skills", "## Which skill when"), ("pl", "Skile", "## Który skill kiedy")):
                card = card_path(role, lang).read_text(encoding="utf-8")
                row = re.search(rf"^\| \*\*{label}\*\* \| (.*) \|$", card, re.M)
                self.assertIsNotNone(row, f"{role['id']} {lang} card row")
                self.assertEqual(re.findall(r"`([^`]+)`", row.group(1)), sorted(rec), f"{role['id']} {lang} card")
                book = playbook_path(role, lang).read_text(encoding="utf-8")
                self.assertIn(table, book, f"{role['id']} {lang} playbook table")
                section = book.split(table, 1)[1].split("\n## ", 1)[0]
                self.assertEqual(re.findall(r"^\| `([^`]+)` \|", section, re.M), rec, f"{role['id']} {lang} table")

    def test_new_skills_have_standard_sections(self):
        new = ["web-discovery-brief", "client-proposal", "web-sitemap-wireframe", "web-cms-commerce", "web-accessibility",
               "web-performance", "web-launch-checklist", "security-review-lite", "client-handover", "conversion-copy",
               "sales-outreach", "competitor-analysis", "inbox-triage", "brand-kit",
               "business-numbers", "customer-care", "hiring-kit", "local-presence"]
        for name in new:
            text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith(f"---\nname: {name}\n"), name)
            for heading in ("## Done when", "## Never"):
                self.assertIn(heading, text, f"{name}: {heading}")


class WebChecksTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def site(self, name, html, extra=None):
        folder = self.root / name
        folder.mkdir()
        (folder / "index.html").write_text(html, encoding="utf-8")
        for rel, data in (extra or {}).items():
            (folder / rel).write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        return folder

    GOOD = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Acme Bakery - fresh bread daily</title>
<meta name="description" content="Fresh sourdough and pastries baked every morning in the city centre. Order online for pickup.">
<link rel="canonical" href="https://acme-bakery.test/"><meta property="og:title" content="Acme Bakery">
<meta property="og:description" content="Fresh bread daily"><meta property="og:image" content="https://acme-bakery.test/og.png">
<link rel="icon" href="favicon.ico"></head><body><main><h1>Fresh bread every morning</h1>
<img src="hero.webp" alt="Loaves on a shelf" width="800" height="400">
<h2>Order</h2><form><label for="e">Email</label><input id="e" type="email"><button type="submit">Order now</button></form>
<a href="menu.html">See the full menu</a></main></body></html>"""

    def test_good_site_passes_all_checks(self):
        site = self.site("good", self.GOOD, {"hero.webp": b"RIFF" + b"0" * 1000, "favicon.ico": b"\0" * 10,
                                             "robots.txt": "User-agent: *\nAllow: /\n", "sitemap.xml": "<urlset/>",
                                             "404.html": "<html lang=en><title>Not found</title></html>"})
        for skill, script, word in (("web-accessibility", "a11y_check.py", "PASS"), ("web-performance", "perf_budget.py", "PASS"),
                                    ("web-launch-checklist", "launch_check.py", "READY"), ("security-review-lite", "secrets_scan.py", "CLEAN")):
            result = run(SKILLS / skill / "scripts" / script, site)
            self.assertEqual(result.returncode, 0, f"{script}: {result.stdout}{result.stderr}")
            self.assertIn(word, result.stdout, script)

    def test_bad_site_is_blocked(self):
        bad = """<html><head><meta name="viewport" content="user-scalable=no"><title>Hi</title>
<meta name="robots" content="noindex"><script src="app.js"></script></head><body>
<img src="big.png"><h3>Lorem ipsum</h3><a href="#">click here</a><input type="text"><button></button></body></html>"""
        key = "AKIA" + "ABCDEFGHIJKLMNOP"
        site = self.site("bad", bad, {"big.png": b"\x89PNG" + b"0" * (300 * 1024), "app.js": "", ".env": f"AWS_KEY={key}\n"})
        for skill, script, word in (("web-accessibility", "a11y_check.py", "FAIL"), ("web-performance", "perf_budget.py", "FAIL"),
                                    ("web-launch-checklist", "launch_check.py", "NOT READY"), ("security-review-lite", "secrets_scan.py", "REVIEW NEEDED")):
            result = run(SKILLS / skill / "scripts" / script, site)
            self.assertEqual(result.returncode, 1, f"{script}: {result.stdout}{result.stderr}")
            self.assertIn(word, result.stdout, script)
        self.assertNotIn(key, run(SKILLS / "security-review-lite" / "scripts" / "secrets_scan.py", site).stdout)


class BusinessNumbersTest(unittest.TestCase):
    SCRIPT = SKILLS / "business-numbers" / "scripts" / "numbers.py"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def csv(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_polish_money_export(self):
        path = self.csv("bank.csv", "Data;Kategoria;Typ;Kwota\n2026-01-05;Sprzedaż;przychód;12 500,00\n"
                                    "2026-01-10;Czynsz;koszt;3 000,00\n14.02.2026;Sprzedaż;przychód;14 100,00\n"
                                    "2026-02-15;Reklama;;-2 000\n2026-04-01;Sprzedaż;przychód;9 000\nbad;row;x;y\n")
        res = run(self.SCRIPT, path, "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["mode"], "money")
        jan, feb = data["months"][0], data["months"][1]
        self.assertEqual((jan["revenue"], jan["costs"], jan["profit"]), (12500.0, 3000.0, 9500.0))
        self.assertEqual((feb["revenue"], feb["costs"]), (14100.0, 2000.0))
        self.assertEqual(feb["revenue_change_pct"], 12.8)
        self.assertEqual(data["totals"]["profit"], 30600.0)
        self.assertEqual(data["top_costs"][0]["category"], "Czynsz")
        self.assertEqual((data["skipped_rows"], data["missing_months"]), (1, ["2026-03"]))

    def test_month_year_dates(self):
        path = self.csv("short.csv", "date,type,amount\n03.2026,income,100\n04/2026,cost,40\n")
        res = run(self.SCRIPT, path, "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual([m["month"] for m in json.loads(res.stdout)["months"]], ["2026-03", "2026-04"])

    def test_short_row_and_nan_do_not_break_the_summary(self):
        path = self.csv("semi.csv", "date;amount\n2026-01-01;100\nbroken\n2026-01-02;200\n2026-01-03;NaN\n")
        res = run(self.SCRIPT, path, "--json")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertNotIn("NaN", res.stdout)
        data = json.loads(res.stdout)
        self.assertEqual((data["totals"]["revenue"], data["skipped_rows"]), (300.0, 2))

    def test_no_change_across_a_missing_month(self):
        path = self.csv("gap.csv", "date,type,amount\n2026-01-05,income,100\n2026-03-05,income,150\n"
                                   "2026-04-05,income,300\n")
        money = json.loads(run(self.SCRIPT, path, "--json").stdout)
        self.assertEqual([m["revenue_change_pct"] for m in money["months"]], [None, None, 100.0])
        self.assertEqual(money["missing_months"], ["2026-02"])
        kpi = self.csv("kgap.csv", "month,visits\n2025-12,100\n2026-01,200\n2026-03,300\n")
        rows = json.loads(run(self.SCRIPT, kpi, "--kpi", "--json").stdout)["months"]
        self.assertEqual([m["visits_change_pct"] for m in rows], [None, 100.0, None])

    def test_kpi_missing_value_is_not_zero(self):
        path = self.csv("gap.csv", "month,visits,orders\n2026-01,1000,10\n2026-02,1000,N/A\n")
        res = run(self.SCRIPT, path, "--kpi", "--ratio", "orders/visits", "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        feb = data["months"][1]
        self.assertEqual((feb["orders"], feb["orders_change_pct"], feb["orders/visits %"]), (None, None, None))
        self.assertEqual(data["missing_values"], [{"month": "2026-02", "metric": "orders", "cells": 1}])

    def test_kpi_mode_with_conversion_rate(self):
        path = self.csv("kpi.csv", "date,visits,orders\n2026-01-01,1000,10\n2026-01-15,1000,10\n2026-02-01,1600,24\n")
        res = run(self.SCRIPT, path, "--kpi", "--ratio", "orders/visits", "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual([m["orders/visits %"] for m in data["months"]], [1.0, 1.5])
        self.assertEqual(data["months"][1]["visits_change_pct"], -20.0)
        text = run(self.SCRIPT, path, "--kpi").stdout
        self.assertIn("data checks: clean", text)

    def test_unusable_file(self):
        self.assertEqual(run(self.SCRIPT, self.csv("empty.csv", "date,amount\nnope,1\n")).returncode, 1)
        self.assertEqual(run(self.SCRIPT, self.root / "missing.csv").returncode, 2)


if __name__ == "__main__":
    unittest.main()
