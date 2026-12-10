# Changelog

All notable changes to OpenBot Business Starter. Versions follow the `version` in `SKILL.md`.

## Unreleased

- Agent portraits are set as part of creating each profile: right after `create_agent` the installer calls `update_profile` with `<Shared>/jarvis-workspace/avatars/<id>.png`, retries once with `<clone>/assets/avatars/<id>.png` if the tool refuses that path, and confirms the avatar with `read_agent`. The readiness test re-checks every profile (16/16, plus 5/5 for Web Studio) and the final report names any profile still without its portrait. Never a generated or substitute image. Same rules in `SKILL.md`, `INSTALL.md`, `INSTALL.pl.md` and the Web Studio pack guide (EN/PL).
- A new test checks that all 21 portraits from `assets/avatars/` are installed byte for byte in English and Polish installs, that every `team.json` avatar path resolves, and that the guides keep the avatar step.

## 1.5.0 (2026-12-10)

- **Client onboarding.** A company that joins the workspace gets its own folder and an automatic company-brain audit. New skill `workspace-client-onboarding` and new tool `tools/client.py` (standard library only):
  - `add "<Company>" --url <site> [--competitor <url>] [--crawl]` creates `projects/<slug>/` with `client.json`, `CLIENT.md` (client card), `CONTEXT.md` (project contract), `brief.md`, `reference/`, `assets/` and `brain/`, with a stub `AGENT_CONTEXT.md` and `approved_claims.json` so every downstream skill works from minute one. It opens the `BRAIN-<SLUG>` audit task for Company Knowledge (`ATHENA`) and writes one pointer line per client into `memory/FACTS.md`.
  - `audit <slug> [--crawl]` drives the bundled company-brain-builder engine: capture (only with the owner's OK), validate, build, score. It refreshes the client card, stage (`new`, `draft`, `ready`), readiness score and next actions. Without the engine's Python packages the client stays in manual mode; without cairosvg the brand board is built as SVG.
  - `context <slug> --role <role>` prints the exact files a subagent loads for that client and role, with warnings (not audited, no approved claims, brain older than 90 days). `list` and `check` show every client and catch broken folders.
- The router sends "add our company", "nowy klient", "dołączam firmę" and similar briefs to the onboarding route; the team router sends them to Company Knowledge.
- `AGENTS.md`, `WORKFLOWS.md`, `ROUTER.md`, `SKILL_MAP.md`, `PROJECT_MEMORY.md`, `START_HERE.md` and `projects/README.md` (EN/PL) describe the flow. The Team Lead and Company Knowledge gained the skill; the Team Lead passes the `context` file list with every client task.
- `workspace-company-brain` manual mode now writes `approved_claims.json` in the same shape as the engine (`{"claims": [...]}`), so manual and engine-built packs read the same way.
- `.gitignore` keeps `projects/*/brain/` and `projects/*/assets/` (private client data) out of Git.
- 82 skills in total (61 workspace skills), 10 CLI tools.

## 1.4.0 (2026-12-09)

- Six full skills from the AI Evolution repositories ship in `.agents/skills/` with their references and scripts: `meta-ads-designer`, `agent-design-taste`, `company-brain-builder`, `epic-motion-sites`, `cyber-defense` and `creative-director` (from Social Motion Agent). Each ends with an "In the OpenBot workspace" section that names its roles, its commands and its approval rules.
- 19 of the 21 roles gained the matching skills, kept the same in `manifest.json`, both `team.json` files, the EN/PL cards and the EN/PL "Which skill when" tables.
- `workspace-company-brain` now runs the bundled engine (`py -3 -m company_brain_builder` from its folder) instead of asking for a separate install. `workspace-ad-creative` points at the bundled `meta-ads-designer`.
- The skill map (EN/PL) has a section for the six studio skills; the upstream catalog lists them as bundled.
- The Team Lead (`JARVIS`) gained `find-skills` from vercel-labs/skills (MIT) to search skills.sh. Workspace rules on top of it: search freely, check with `workspace-skill-scout`, install only after the owner approves, and only into this workspace.
- 81 skills in total (60 workspace skills). README, badges, diagrams and the hero images show the new count.

## 1.3.0 (2026-12-09)

- One naming scheme for every agent: the OpenBot name is the role in plain words and the codename stays as the code. "Jarvis Lead" is now **Team Lead**, "IMAGE GEMINI" and "IMAGE GPT" are now **Image Gemini** and **Image GPT**, and the Polish names follow the same rule (Kierownik zespołu, Planer treści).
- Every role skill opens the same way (`JARVIS · Role (CODE).` and `# Role (CODE)`), in English and Polish.
- All 21 Polish profile descriptions in `manifest.json` are faithful translations of the English ones, with one shared closing rule.
- The English base is English only. `GUIDE.md`, `PROJECT_MEMORY.md`, `ROUTER.md` and `SKILL_CATALOG.md` lost their Polish halves; the Polish versions live in `locales/pl/`.
- `design-anti-slop` and `video-pro` are in English (instructions, references, test pages and script messages). The Polish originals are installed with `--lang pl`. `references/blokery.md` is now `references/blockers.md` and `references/hooki.md` is now `references/hooks.md`.
- The installer supports a `locales/pl/workspace-skills/` overlay, so shared workspace skills can have a Polish version too.
- The English dashboard shows workflow and hand-off labels in English.
- README buttons link the English and Polish descriptions to each other.

## 1.2.2 (2026-12-09)

- Dashboard security: result previews follow symlinks and junctions before the folder check, so a link in `output/` can no longer expose files from outside the workspace.
- Dashboard security: raw previews (HTML, SVG, portraits) are served with a sandboxing Content-Security-Policy, so a script inside an SVG cannot run in the dashboard.
- Dashboard security: the server only answers to `localhost` and `127.0.0.1` (or the `--host` it was started with), which blocks DNS rebinding from a web page. Extra names can be allowed with `DASHBOARD_ALLOWED_HOSTS`.
- Dashboard error messages are in English in the English base.
- `team_route.py` speaks English, understands more English briefs (inbox, meetings, proposals, clients, blog, banners, subtitles), reads `--stdin` with a size limit and reports a too-long brief without a traceback.
- New tests cover the dashboard protections and English team routing.
- `route.py --skill` accepts every installed skill, including the web, sales and QA skills added in 1.2.0.
- `team_route.py` only treats upper-case `CI` (plus `ci/cd` and `pipeline`) as a developer keyword, so the Polish word "ci" no longer sends a brief to ATLAS.
- Dashboard code comments are in English; `ROUTER.md` no longer points at a `starter/` folder that does not exist.

## 1.2.1 (2026-12-08)

- CI runs on Node 24 actions (`checkout`, `setup-python`, `setup-node` v7) with read-only permissions.
- CI checks both README files and both INSTALL files with the `humanizer-pl` scanner.
- The four web check scripts always print UTF-8, so Windows consoles with an older code page no longer break them.
- README wording made more precise in EN and PL.

## 1.2.0 (2026-12-08)

- Optional **Web Studio** pack with 5 agents for a company that builds websites: BRIEF (client producer), FRAME (UX architect), CRAFT (frontend developer), STACK (CMS and shop builder), LAUNCH (launch and performance). Each one has a portrait, EN/PL card and playbook, and a profile text. The installer validates them, but they are not added to the HQ channel until you add them.
- 14 new workspace skills (53 in total): client proposal, discovery brief, sitemap and wireframe, accessibility, performance, CMS and commerce, launch checklist, client handover, conversion copy, competitor analysis, brand kit, sales outreach, inbox triage, security review lite.
- 4 offline check scripts: `a11y_check.py`, `perf_budget.py`, `launch_check.py`, `secrets_scan.py`.
- Every one of the 21 roles has 5 to 10 recommended skills, the same in `manifest.json`, `team.json`, cards and playbooks, plus a "Which skill when" table.
- 74 skills in total: 21 role playbooks, 50 process skills, 3 QA scanners.

## 1.1.0 (2026-12-08)

- Full English base with a Polish overlay (`--lang pl`).
- README and graphics in both languages, new hero banners and diagrams.
- Audit fixes across installer, docs and tests.

## 1.0.0 (2026-12-08)

- First release: 16-agent business team, Agent Workspace layout, installer, dashboard and tests.
