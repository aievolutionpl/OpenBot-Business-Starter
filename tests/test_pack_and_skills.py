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
PACK_IDS = ["brief", "frame", "craft", "stack", "launch"]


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
    def test_web_studio_pack(self):
        packs = MANIFEST["optionalPacks"]
        self.assertEqual([p["id"] for p in packs], ["web-studio"])
        pack = packs[0]
        self.assertEqual([a["id"] for a in pack["agents"]], PACK_IDS)
        core = {a["id"] for a in MANIFEST["agents"]}
        avatars = set()
        for role in pack["agents"]:
            rid = role["id"]
            self.assertNotIn(rid, core)
            self.assertNotIn(rid, MANIFEST["channelMembers"])
            self.assertFalse(role["inChannel"])
            self.assertEqual(role["card"], f"packs/web-studio/agents/{rid}.md")
            for lang in ("en", "pl"):
                self.assertTrue(card_path(role, lang).is_file(), f"{rid} card {lang}")
                self.assertTrue(playbook_path(role, lang).is_file(), f"{rid} playbook {lang}")
            self.assertTrue(role["i18n"]["pl"]["description"].startswith(role["marker"]))
            data = (PACKAGE / role["avatar"]).read_bytes()
            self.assertTrue(data.startswith(b"\x89PNG"))
            self.assertLess(len(data), 512 * 1024)
            avatars.add(data)
        self.assertEqual(len(avatars), 5)
        # Pack cards must not land in agents/, or the dashboard would list them as active agents.
        for rid in PACK_IDS:
            self.assertFalse((PACKAGE / "workspace" / "agents" / f"{rid}.md").exists())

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
               "sales-outreach", "competitor-analysis", "inbox-triage", "brand-kit"]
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


if __name__ == "__main__":
    unittest.main()
