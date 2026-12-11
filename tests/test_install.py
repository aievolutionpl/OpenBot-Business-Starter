import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote, urlsplit

PACKAGE = Path(__file__).resolve().parents[1]
INSTALLER = PACKAGE / "install_files.py"

SECRET_PATTERNS = {
    "private key": re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "AWS access key": re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(rb"\b(?:ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}"),
    "OpenAI or Anthropic key": re.compile(rb"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}"),
    "Slack token": re.compile(rb"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
    "Google API key": re.compile(rb"\bAIza[0-9A-Za-z_-]{35}\b"),
}
PRIVATE_MARKERS = [
    ("windows user path", re.compile(rb"[A-Za-z]:\\+" + rb"Users\\+[A-Za-z0-9._-]+")),
    ("unix user path", re.compile(rb"/(?:Us" + rb"ers|ho" + rb"me)/[a-z][a-z0-9._-]+/")),
    ("personal email", re.compile(rb"[a-z0-9._%+-]+@(?:gma" + rb"il|yahoo|outlook|hotmail|proton|wp|onet|o2)\.[a-z]{2,}", re.I)),
    ("openbot agent uuid", re.compile(rb"\bag" + rb"ent-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)),
]
TEXT_EXTENSIONS = {".md", ".py", ".json", ".mjs", ".js", ".html", ".css", ".yml", ".yaml", ".svg", ".txt"}


class InstallTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.shared = Path(scratch.name)
        self.workspace = self.shared / "jarvis-workspace"

    def run_installer(self, *args, success=True):
        completed = subprocess.run(
            [sys.executable, str(INSTALLER), *map(str, args)],
            capture_output=True,
            text=True,
        )
        if success:
            self.assertEqual(completed.returncode, 0, completed.stderr)
            return json.loads(completed.stdout)
        self.assertEqual(completed.returncode, 2, completed.stdout)
        return completed.stderr

    def test_package(self):
        result = self.run_installer("--summary-only")
        self.assertEqual(result["package"], "valid")
        self.assertEqual((result["roles"], result["imageTools"]), (14, 2))
        self.assertEqual(result["roleSkills"], 16)
        self.assertEqual(result["workspaceSkills"], 65)
        self.assertEqual(result["qualityScanners"], 3)
        self.assertEqual(result["avatars"], 26)
        self.assertEqual(result["optionalAgents"], 10)
        self.assertGreater(result["totalFiles"], 200)

        manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
        team = json.loads((PACKAGE / "workspace" / "team.json").read_text(encoding="utf-8"))
        registry = json.loads((PACKAGE / "workspace" / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(len(team["agents"]), 16)
        self.assertEqual(len(registry["agents"]), 16)
        by_id = {a["id"]: a for a in manifest["agents"]}
        for t in team["agents"]:
            m = by_id[t["id"]]
            for field in ("name", "title", "skill", "recommendedSkills", "inChannel", "kind"):
                self.assertEqual(t[field], m[field], f"Rozbieżność {t['id']}.{field}")
        self.assertEqual([r["id"] for r in registry["agents"]], [m["id"] for m in manifest["agents"]])

    def test_no_secrets_or_personal_data(self):
        findings = []
        for root, dirs, names in os.walk(PACKAGE):
            root_path = Path(root)
            dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", ".pytest_cache", "node_modules", "local"}]
            for name in names:
                path = root_path / name
                if path.suffix.lower() not in TEXT_EXTENSIONS and name not in {"LICENSE", ".gitignore"}:
                    continue
                data = path.read_bytes()
                for label, pattern in list(SECRET_PATTERNS.items()) + PRIVATE_MARKERS:
                    if pattern.search(data):
                        findings.append(f"{path.relative_to(PACKAGE).as_posix()}: {label}")
        self.assertEqual(findings, [], f"Wykryto niedozwolone dane: {findings}")

    def test_preview_install_and_repeat(self):
        preview = self.run_installer("--shared", self.shared)
        self.assertEqual(set(preview["files"].values()), {"missing"})
        self.assertFalse(self.workspace.exists())

        first = self.run_installer("--shared", self.shared, "--apply")
        self.assertEqual(set(first["files"].values()), {"created"})
        self.assertTrue((self.workspace / "appearance" / "Black Dots.mp4").is_file())
        self.assertTrue((self.workspace / ".agents" / "skills" / "humanizer-pl" / "SKILL.md").is_file())
        self.assertTrue((self.workspace / "skills" / "jarvis-jarvis" / "SKILL.md").is_file())
        self.assertTrue((self.workspace / "avatars" / "jarvis.png").is_file())

        second = self.run_installer("--shared", self.shared, "--apply")
        self.assertEqual(set(second["files"].values()), {"present"})

        with_claude = self.run_installer("--shared", self.shared, "--apply", "--claude", "--summary-only")
        skill_files = [f for f in (PACKAGE / "workspace-skills").rglob("*")
                       if f.is_file() and "__pycache__" not in f.parts and f.suffix not in {".pyc", ".pyo"}]
        self.assertEqual(with_claude["counts"]["created"], len(skill_files))
        self.assertTrue((self.workspace / ".claude" / "skills" / "humanizer-pl" / "SKILL.md").is_file())

    def test_preserve_edit_and_restore_missing_file(self):
        self.run_installer("--shared", self.shared, "--apply", "--summary-only")
        tasks = self.workspace / "TASKS.md"
        tasks.write_text("Mój wpis użytkownika", encoding="utf-8")
        (self.workspace / "output/README.md").unlink()
        (self.workspace / ".agents/skills/humanizer-pl/SKILL.md").unlink()

        result = self.run_installer("--shared", self.shared, "--apply")
        self.assertEqual(result["files"]["TASKS.md"], "preserved")
        self.assertEqual(result["files"]["output/README.md"], "created")
        self.assertEqual(result["files"][".agents/skills/humanizer-pl/SKILL.md"], "created")
        self.assertEqual(tasks.read_text(encoding="utf-8"), "Mój wpis użytkownika")

    def test_path_conflict_does_not_partially_install(self):
        self.workspace.mkdir()
        (self.workspace / "projects").write_text("owned", encoding="utf-8")
        self.run_installer("--shared", self.shared, "--apply", success=False)
        self.assertEqual(sorted(path.name for path in self.workspace.iterdir()), ["projects"])

    def test_concurrent_file_install(self):
        def install():
            return self.run_installer("--shared", self.shared, "--apply")

        with ThreadPoolExecutor(max_workers=2) as executor:
            results = list(executor.map(lambda _: install(), range(2)))
        for name in results[0]["files"]:
            statuses = {result["files"][name] for result in results}
            self.assertEqual(statuses, {"created", "present"})
        self.assertEqual(
            (self.workspace / "START_HERE.md").read_bytes(),
            (PACKAGE / "workspace" / "START_HERE.md").read_bytes(),
        )

    def test_installed_workspace_tools_work(self):
        self.run_installer("--shared", self.shared, "--apply", "--summary-only")
        english_video = (self.workspace / ".agents/skills/video-pro/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/hooks.md", english_video)
        self.assertNotRegex(english_video, "[ąęłśżź]")

        def run_tool(rel_cmd):
            return subprocess.run(
                [sys.executable, *[str(self.workspace / c) if i == 0 else c for i, c in enumerate(rel_cmd)]],
                cwd=self.workspace,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )

        check_res = run_tool(["tools/check.py"])
        self.assertEqual(check_res.returncode, 0, check_res.stdout + check_res.stderr)
        self.assertIn("every link and contract input resolves", check_res.stdout)

        task_res = run_tool(["tools/task.py", "check"])
        self.assertEqual(task_res.returncode, 0, task_res.stdout + task_res.stderr)
        self.assertIn("check ok", task_res.stdout)

        fact_res = run_tool(["tools/fact.py", "check"])
        self.assertEqual(fact_res.returncode, 0, fact_res.stdout + fact_res.stderr)
        self.assertIn("index matches 0 fact files", fact_res.stdout)

        rev_res = run_tool(["tools/review.py", "daily"])
        self.assertEqual(rev_res.returncode, 0, rev_res.stdout + rev_res.stderr)

        route_res = run_tool(["tools/route.py", "Napisz post na Facebooka", "--json"])
        self.assertEqual(route_res.returncode, 0, route_res.stderr)
        self.assertEqual(json.loads(route_res.stdout)["status"], "matched")

        team_3d = run_tool(["tools/team_route.py", "Zrób model 3D w Blenderze"])
        self.assertEqual(team_3d.returncode, 0, team_3d.stderr)
        self.assertEqual(json.loads(team_3d.stdout)["primary"], "design-3d")

        team_cp = run_tool(["tools/team_route.py", "Przygotuj brief SEO z Search Console"])
        self.assertEqual(team_cp.returncode, 0, team_cp.stderr)
        self.assertEqual(json.loads(team_cp.stdout)["primary"], "content-planner")

        slop_res = run_tool([
            ".agents/skills/humanizer-pl/scripts/slop_check.py",
            str(self.workspace / ".agents/skills/humanizer-pl/references/test-clean.md"),
        ])
        self.assertEqual(slop_res.returncode, 0, slop_res.stdout + slop_res.stderr)

        design_res = run_tool([
            ".agents/skills/design-anti-slop/scripts/design_slop_check.py",
            str(self.workspace / ".agents/skills/design-anti-slop/references/test-clean.html"),
        ])
        self.assertEqual(design_res.returncode, 0, design_res.stdout + design_res.stderr)

        if shutil.which("node"):
            dash_check = subprocess.run(
                [
                    "node",
                    "-e",
                    (
                        "import('./dashboard/lib/scanner.mjs').then(async ({scanWorkspace}) => {"
                        "const d = await scanWorkspace(process.cwd());"
                        "const withAvatars = d.agents.filter(a => a.avatar).length;"
                        "if (d.agents.length !== 16 || withAvatars !== 16) {"
                        "  console.error('Bad dashboard scan', d.agents.length, withAvatars);"
                        "  process.exit(1);"
                        "}"
                        "console.log('dashboard ok:', d.agents.length, withAvatars);"
                        "});"
                    ),
                ],
                cwd=self.workspace,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(dash_check.returncode, 0, dash_check.stdout + dash_check.stderr)

    def test_every_agent_gets_its_repository_portrait(self):
        """Each profile (16 core + 10 in two packs) gets the PNG from assets/avatars, installed byte for byte."""
        manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
        roles = list(manifest["agents"]) + [r for p in manifest.get("optionalPacks", []) for r in p["agents"]]
        self.assertEqual(len(roles), 26)
        for lang in ("en", "pl"):
            with self.subTest(lang=lang):
                shared = self.shared / lang
                shared.mkdir()
                self.run_installer("--shared", shared, "--apply", "--summary-only", "--lang", lang)
                ws = shared / "jarvis-workspace"
                for role in roles:
                    source = PACKAGE / role["avatar"]
                    installed = ws / "avatars" / f"{role['id']}.png"
                    self.assertTrue(installed.is_file(), f"{lang}: {installed}")
                    self.assertEqual(installed.read_bytes(), source.read_bytes(), role["id"])
                    head = installed.read_bytes()
                    self.assertTrue(head.startswith(b"\x89PNG"), role["id"])
                    self.assertEqual(head[16:20], head[20:24], f"{role['id']}: portrait is not square")
                team = json.loads((ws / "team.json").read_text(encoding="utf-8"))
                for agent in team["agents"]:
                    self.assertTrue((ws / agent["avatar"]).is_file(), f"{lang}: team.json avatar {agent['avatar']}")
        # The install guide sets each portrait right after create_agent, with a fallback path, and verifies it.
        for guide in ("INSTALL.md", "INSTALL.pl.md", "SKILL.md"):
            text = (PACKAGE / guide).read_text(encoding="utf-8")
            self.assertIn("avatars/<id>.png", text, guide)
            self.assertIn("<clone>/assets/avatars/<id>.png", text, guide)
        for guide in ("INSTALL.md", "INSTALL.pl.md"):
            text = (PACKAGE / guide).read_text(encoding="utf-8")
            self.assertIn("16/16", text, guide)
            self.assertIn("update_profile", text.split("create_agent", 2)[2][:600], guide)

    def test_team_route_english_briefs(self):
        self.run_installer("--shared", self.shared, "--apply", "--summary-only")
        tool = self.workspace / "tools" / "team_route.py"
        for brief, expected in (
            ("Build a website", "atlas"),
            ("Sort my inbox and meetings", "echo"),
            ("Write a sales proposal for a client", "vega"),
        ):
            res = subprocess.run([sys.executable, str(tool), brief], capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertEqual(json.loads(res.stdout)["primary"], expected, brief)
        polish = subprocess.run([sys.executable, str(tool), "Dam ci znać jutro"], capture_output=True, text=True, encoding="utf-8")
        self.assertNotIn("atlas", json.loads(polish.stdout)["candidates"])
        router = self.workspace / "tools" / "route.py"
        explicit = subprocess.run([sys.executable, str(router), "--skill", "web-performance", "--json"],
                                  capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(explicit.returncode, 0, explicit.stderr)
        self.assertEqual(json.loads(explicit.stdout)["route"], ["web-performance"])
        too_long = subprocess.run([sys.executable, str(tool), "a" * 5000], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(too_long.returncode, 2)
        self.assertIn("summarize it first", too_long.stderr)
        self.assertNotIn("Traceback", too_long.stderr)

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_dashboard_blocks_escapes_and_foreign_hosts(self):
        self.run_installer("--shared", self.shared, "--apply", "--summary-only")
        out = self.workspace / "output" / "T1"
        out.mkdir(parents=True)
        (out / "pic.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>', encoding="utf-8")
        secret = self.shared / "outside-secret.txt"
        secret.write_text("outside", encoding="utf-8")
        try:
            os.symlink(secret, out / "leak.txt")
            has_link = True
        except (OSError, NotImplementedError):
            has_link = False
        script = (
            "import('./dashboard/server.mjs').then(({createServer}) => {"
            "const http = require('node:http');"
            "const srv = createServer({ companyDir: process.cwd(), host: '127.0.0.1' });"
            "srv.listen(0, '127.0.0.1', async () => {"
            "  const port = srv.address().port;"
            "  const get = (p, host) => new Promise((ok, bad) => {"
            "    http.get({ port, host: '127.0.0.1', path: p, headers: { Host: host } }, (r) => {"
            "      let b = ''; r.on('data', (c) => b += c); r.on('end', () => ok({ s: r.statusCode, h: r.headers, b }));"
            "    }).on('error', bad);"
            "  });"
            "  const res = {"
            "    local: (await get('/api/workspace', 'localhost:' + port)).s,"
            "    foreign: (await get('/api/workspace', 'evil.example:' + port)).s,"
            "    svgCsp: (await get('/api/artifact?path=output/T1/pic.svg&raw=1', '127.0.0.1:' + port)).h['content-security-policy'] || '',"
            "    leak: (await get('/api/artifact?path=output/T1/leak.txt', '127.0.0.1:' + port)).s,"
            "  };"
            "  console.log(JSON.stringify(res)); srv.close();"
            "});});"
        )
        res = subprocess.run(
            ["node", "--input-type=commonjs", "-e", script],
            cwd=self.workspace, capture_output=True, text=True, encoding="utf-8", timeout=60,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout.strip().splitlines()[-1])
        self.assertEqual(data["local"], 200)
        self.assertEqual(data["foreign"], 421)
        self.assertIn("sandbox", data["svgCsp"])
        if has_link:
            self.assertEqual(data["leak"], 403)

    def test_readme_links_and_assets_exist(self):
        md_link = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
        html_ref = re.compile(r"""(?:src|href)=["']([^"']+)["']""")
        missing = []
        for doc_name in ("README.md", "README.pl.md", "INSTALL.md", "INSTALL.pl.md", "SKILL.md", "assets/appearance/README.md"):
            doc_path = PACKAGE / doc_name
            text = doc_path.read_text(encoding="utf-8")
            for target in md_link.findall(text) + html_ref.findall(text):
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                resolved = (doc_path.parent / unquote(parsed.path)).resolve()
                if not resolved.exists():
                    missing.append(f"{doc_name} -> {target}")
        self.assertEqual(missing, [], f"Brakujące linki lub zasoby: {missing}")

    def test_readme_zero_slop_blockers(self):
        slop = PACKAGE / "workspace-skills" / "humanizer-pl" / "scripts" / "slop_check.py"
        for doc in ("README.md", "README.pl.md"):
            res = subprocess.run(
                [sys.executable, str(slop), "--json", str(PACKAGE / doc)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertIn(res.returncode, (0, 2), res.stderr + res.stdout)
            data = json.loads(res.stdout)
            self.assertEqual(data["blockers"], 0, f"humanizer-pl blockers in {doc}: {data}")

    def test_bilingual_docs_and_graphics(self):
        for name in ("README.md", "README.pl.md", "INSTALL.md", "INSTALL.pl.md"):
            text = (PACKAGE / name).read_text(encoding="utf-8")
            self.assertNotIn("—", text, f"em dash in {name}")
        en = (PACKAGE / "README.md").read_text(encoding="utf-8")
        pl = (PACKAGE / "README.pl.md").read_text(encoding="utf-8")
        self.assertIn("README.pl.md", en)
        self.assertIn('href="README.md"', pl)
        for text in (en, pl):
            self.assertIn("Contribution by AI Evolution Polska", text)
            for url in ("https://openbot.run", "https://github.com/nightly-labs/openbot", "https://x.com/OpenBot_",
                        "https://aievolutionpolska.pl", "https://x.com/AiEvolutionPL", "https://github.com/aievolutionpl"):
                self.assertIn(url, text)
        for lang in ("en", "pl"):
            self.assertTrue((PACKAGE / f"assets/readme/hero.{lang}.png").is_file())
            for diagram in ("install-flow", "architecture", "workflow"):
                self.assertTrue((PACKAGE / f"assets/readme/{diagram}.{lang}.svg").is_file())
        self.assertTrue((PACKAGE / "assets/brand/logo.png").stat().st_size < 512 * 1024)
        self.assertTrue((PACKAGE / "assets/appearance/black-dots.html").is_file())

    def test_polish_overlay_matches_english_base(self):
        locale = PACKAGE / "locales" / "pl"
        orphans = []
        for overlay_root, base_root in ((locale / "workspace", PACKAGE / "workspace"), (locale / "skills", PACKAGE / "skills"),
                                        (locale / "workspace-skills", PACKAGE / "workspace-skills")):
            for path in overlay_root.rglob("*"):
                if path.is_file() and "__pycache__" not in path.parts:
                    if not (base_root / path.relative_to(overlay_root)).is_file():
                        orphans.append(path.relative_to(PACKAGE).as_posix())
        self.assertEqual(orphans, [])

        manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
        for agent in manifest["agents"]:
            pl = agent["i18n"]["pl"]
            for field in ("name", "title", "description"):
                self.assertTrue(pl.get(field), f"{agent['id']} i18n.pl.{field}")
            self.assertTrue(pl["description"].startswith(agent["marker"]), agent["id"])
            self.assertLessEqual(len(pl["description"]), 2000)
            self.assertLessEqual(len(agent["description"]), 2000)
            for text in (agent["name"], pl["name"], agent["description"], pl["description"]):
                for stale in ("Jarvis Lead", "IMAGE GEMINI", "IMAGE GPT", "Koordynator"):
                    self.assertNotIn(stale, text, agent["id"])

        for registry_path, lang in ((PACKAGE / "workspace/registry.json", "en"), (locale / "workspace/registry.json", "pl")):
            registry = json.loads(registry_path.read_text(encoding="utf-8"))
            self.assertIsInstance(registry["agents"], list)
            self.assertEqual(len(registry["agents"]), 16)
            self.assertEqual(registry["language"], lang)

    def test_polish_install_works(self):
        summary = self.run_installer("--summary-only", "--lang", "pl")
        self.assertEqual(summary["language"], "pl")
        self.assertGreater(summary["translatedFiles"], 40)

        self.run_installer("--shared", self.shared, "--apply", "--lang", "pl", "--summary-only")
        tasks = (self.workspace / "TASKS.md").read_text(encoding="utf-8")
        self.assertIn("Cel", tasks)
        registry = json.loads((self.workspace / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(registry["language"], "pl")
        video_skill = (self.workspace / ".agents/skills/video-pro/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("hooks.md", video_skill)
        self.assertRegex(video_skill, "[ąęłśżź]")
        for tool in (["tools/task.py", "check"], ["tools/check.py"]):
            res = subprocess.run([sys.executable, str(self.workspace / tool[0]), *tool[1:]], cwd=self.workspace,
                                 capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

        add = subprocess.run([sys.executable, str(self.workspace / "tools/task.py"), "add", "T-1", "--goal", "Szkic posta",
                              "--owner", "nova", "--due", "2026-12-31", "--accept", "0 blokerów humanizer-pl"],
                             cwd=self.workspace, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(add.returncode, 0, add.stdout + add.stderr)
        self.assertIn("T-1", (self.workspace / "TASKS.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
