# Changelog

All notable changes to OpenBot Business Starter. Versions follow the `version` in `SKILL.md`.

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
