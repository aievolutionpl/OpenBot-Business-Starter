# Changelog

All notable changes to OpenBot Business Starter. Versions follow the `version` in `SKILL.md`.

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
