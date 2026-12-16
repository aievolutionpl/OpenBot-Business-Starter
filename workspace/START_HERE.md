# Start here: your JARVIS workspace

This shared folder keeps the whole OpenBot team and any other connected AI tools (Codex, Claude Code, Gemini CLI, Cursor, Hermes) on one rhythm: the same tasks, project memory, procedures, results and verification evidence.

Message **Team Lead** with a **goal, a deadline and your materials**. The lead gives the task a number on the board, hands the work to the right specialists and accepts the result only after Quality Control has checked it.

## What lives where

| Folder / file | What it holds | Open it when… |
| --- | --- | --- |
| [TEAM.md](TEAM.md) | The team (16 profiles) and how work flows | you want to know who to ask |
| `agents/` | One card per role (`jarvis.md` … `image-gpt.md`) | you need the details of one role |
| [TASKS.md](TASKS.md) | Task board kept by `tools/task.py` | you check progress, deadlines and evidence |
| [ACTIVE_CONTEXT.md](ACTIVE_CONTEXT.md) | Current state and the single next step | you come back after a break or start a new session |
| [projects/](projects/README.md) | Briefs per project; one folder per client company with its brain (`tools/client.py`) | you start a project, onboard a company or load its context |
| [output/](output/README.md) | Finished results (`output/<ID>/`) | you collect the result of a task |
| [evidence/](evidence/README.md) | Test evidence (`verify.md` and `receipt.json`) | you check what was really verified |
| [approvals/](approvals/README.md) | Owner approvals for external actions | something is about to leave the team |
| [3d/](3d/README.md) | 3D scenes, models and exports (`.blend`, `.glb`, `.stl`) | the 3D Designer is working |
| `memory/` | [Facts](memory/FACTS.md), [decisions](memory/DECISIONS.md), [procedures](memory/SOP.md) | you look for an agreed fact or record a new one |
| `skills/` | 21 role playbooks (`jarvis-*`; 5 belong to the optional [Web Studio pack](packs/web-studio/README.md)) | an agent works inside its role |
| `.agents/skills/` | 61 working skills, including 3 quality scanners and 4 web check scripts | the [router](ROUTER.md) or the [skill map](SKILL_MAP.md) points to a method |
| `tools/` | 10 CLI scripts (Python standard library only) | you manage the board, facts, receipts and routing |
| `templates/` | 7 templates for notes, decisions and handoffs | you open a new project or report |
| [appearance/](appearance/README.md) | The `Black Dots` backdrop (MP4 video and JPG image) | you set up the look of the OpenBot app |
| `dashboard/` | Local team dashboard in an Obsidian Glass style | you want to see team cards and results in a browser |

## Three hard rules

1. **Nothing leaves the team without explicit owner approval** (publishing, sending, payments, deployments, deleting data, changing accounts or permissions).
2. **Every task has a number, a result and evidence** in `output/<ID>/` and `evidence/<ID>/`. Public or risky results are checked by **Quality Control**.
3. **No secrets in files.** Passwords, API keys and private customer data live only in OpenBot's secure tools.

## Three quality scanners before hand-off

| What you deliver | Command (from the workspace root) | Required result |
| --- | --- | --- |
| Public text | `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py <file.md>` | `0 blockers` |
| Page, HTML, UI | `py -3 .agents/skills/design-anti-slop/scripts/design_slop_check.py <folder>` + `shots.py` | `0 blockers`, 3 screenshots reviewed |
| Video | `py -3 .agents/skills/video-pro/scripts/video_qa.py <film.mp4> --platform reels` | `PASS` |

`humanizer-pl` is tuned for Polish copy. For English copy, also run the `workspace-humanizer` skill.

## First trial and handy commands

Ask **Team Lead** in chat, or post in the **HQ** channel:
> Ask Marketing to draft one post for the fictional Kłos café. Ask Quality Control to check the call to action and run the text scanner, then save the result and the evidence in the workspace.

Handy local commands:

```bash
py -3 tools/check.py                              # checks links and evidence
py -3 tools/task.py check                         # checks the TASKS.md board
py -3 tools/route.py "Write an Instagram post"    # picks a working skill
py -3 tools/team_route.py "Build a website"       # points to the right specialist
py -3 tools/team_fit.py "bakery, many Google reviews, hiring"   # which optional agents fit
py -3 tools/client.py add "Acme" --url https://acme.example   # local card and audit task only
py -3 tools/client.py context acme --role athena --json       # check auditTask, files and warnings
# Ask the owner before fetching the site. Only after approval run tools/client.py audit acme --crawl.
```

Team dashboard in the browser: go to `dashboard/` and run `npm start` (opens `http://127.0.0.1:4173`).
