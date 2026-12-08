# Connect another AI tool to the workspace

This shared folder (`jarvis-workspace`) works for the 16 OpenBot profiles and also for terminal tools and editors that read Markdown and the `.agents/skills/` folder.

## Pick a mode

- **OpenBot (default team):** send requests to **Jarvis Lead** or the **HQ** channel. All 16 profiles have this folder in their allowed paths and share one task board.
- **Hermes Agent:** open this folder in Hermes, read [START_HERE.md](START_HERE.md), review `.agents/skills/`, and only then run `hermes skills trust` to enable the local skills.
- **Codex, Cursor, OpenCode or Copilot:** open this folder as a project. These tools read [AGENTS.md](AGENTS.md) and discover `.agents/skills/` on their own.
- **Claude Code:** if the installer ran with `--claude`, the skills were also copied to `.claude/skills/`, and [CLAUDE.md](CLAUDE.md) pulls in `@AGENTS.md`.
- **Gemini CLI:** uses [GEMINI.md](GEMINI.md) (pulls in `@AGENTS.md`) and `.agents/skills/`.
- **Any chat without disk access:** run `py -3 tools/route.py --stdin --json` or pick a procedure from [SKILL_MAP.md](SKILL_MAP.md), paste its `SKILL.md` together with the brief, and ask for a draft labelled with the target file name.

## First working rhythm

1. Open [ACTIVE_CONTEXT.md](ACTIVE_CONTEXT.md) and [TASKS.md](TASKS.md).
2. Save the project brief in `projects/<name>/brief.md` (see [templates/CONTEXT.md](templates/CONTEXT.md)).
3. Save results in `output/<ID>/` and evidence in `evidence/<ID>/`, then create a receipt with `py -3 tools/receipt.py <ID> --file ...`.
4. Reporting, the activity log and reviews are described in [GUIDE.md](GUIDE.md), memory rules in [PROJECT_MEMORY.md](PROJECT_MEMORY.md), and external skill catalogs in [SKILL_CATALOG.md](SKILL_CATALOG.md).
