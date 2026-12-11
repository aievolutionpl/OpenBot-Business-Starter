<p align="center"><img src="assets/readme/hero.en.png" alt="OpenBot Business Starter: one link, a whole AI company. 16 agents + 10 optional, 91 skills, QA gate." width="100%"></p>

<p align="center"><a href="README.pl.md"><img alt="Polski opis: czytaj po polsku" src="assets/readme/buttons/read-polish.svg" height="40"></a></p>

<h1 align="center">OpenBot Business Starter</h1>

<p align="center"><b>The first plugin for <a href="https://openbot.run">OpenBot</a>. Drop in one link and get a whole company, ready to work.</b><br>16 agents with portraits, two optional 5-agent packs matched to your business (Web Studio, Business Ops), 91 skills, 3 automatic quality scanners, shared memory, 11 CLI tools, a local dashboard and the Black Dots backdrop. English by default, Polish built in.</p>

<p align="center">
  <a href="https://openbot.run"><img alt="Built for OpenBot" src="assets/readme/badges/openbot.en.svg"></a>
  <a href="CHANGELOG.md"><img alt="Version 1.6.0" src="assets/readme/badges/version.en.svg"></a>
  <img alt="16 agents + 10 optional" src="assets/readme/badges/agents.en.svg">
  <img alt="91 skills" src="assets/readme/badges/skills.en.svg">
  <img alt="Languages EN and PL" src="assets/readme/badges/languages.en.svg">
  <a href="LICENSE"><img alt="MIT license" src="assets/readme/badges/license.en.svg"></a>
</p>

<p align="center"><a href="#quick-start">Quick start</a> · <a href="#the-team-16-agents">The team</a> · <a href="#architecture">Architecture</a> · <a href="#workflow-and-quality-gate">Quality gate</a> · <a href="#languages">Languages</a> · <a href="#look-and-dashboard">Look and dashboard</a> · <a href="#status">Status</a> · <a href="#links">Links</a></p>

---

## What is this?

Setting up a team of AI agents by hand takes an afternoon: profiles, instructions, skills, a shared folder, a channel, rules for who does what. This repo does all of it for you.

You paste **one prompt with this repo's link** into your OpenBot chat. Your OpenBot agent reads [SKILL.md](SKILL.md), runs the installer and sets up a complete AI company:

- **16 specialists** (lead, developer, marketing, designer, sales, research, video, QA and more), each with a portrait, a role card and its own playbook
- **one shared workspace** every agent reads: task board, company memory, decisions, results and evidence
- **a quality gate**: nothing is "Done" until Quality Control checks it and a receipt exists
- **hard safety limits**: no posting, sending, spending or scheduling without your approval in chat

It builds on the single-folder design of [aievolutionpl/agent-workspace](https://github.com/aievolutionpl/agent-workspace), so OpenBot, Codex, Claude Code, Gemini CLI, Cursor and Hermes all read the same tasks, facts and evidence.

> **About the word "plugin":** OpenBot has no one-click marketplace import for GitHub repos yet (not confirmed at the time of writing). Here "plugin" means a repo your OpenBot agent installs from one chat prompt, using `SKILL.md`, `INSTALL.md` and `manifest.json` as its entry points.

---

## Quick start

Paste this into the chat of your local OpenBot agent (it needs terminal access and team-management tools; Python 3.10+):

```text
Install the OpenBot Business Starter plugin from https://github.com/aievolutionpl/OpenBot-Business-Starter.
Read SKILL.md, INSTALL.md and manifest.json from the cloned commit.
Set up the shared jarvis-workspace folder, install the 91 skills, create the 16 agents with portraits,
the HQ channel, the JARVIS Workspace section and the Black Dots backdrop, then run the readiness test.
Then ask me three questions about my business and suggest which optional agents fit.
Keep my existing files and profiles. No schedules or paid actions without my approval.
```

Want the Polish workspace? Write the prompt in Polish or add *"Use the Polish version (--lang pl)"*.

<p align="center"><img src="assets/readme/install-flow.en.svg" alt="One-prompt install in four steps" width="100%"></p>

### What happens after you paste it

1. **Safe preview.** The agent clones the repo into its own workspace and runs `install_files.py --shared "<Shared>"` as a dry run. Nothing is written yet.
2. **The shared folder.** With `--apply` (and `--claude` if you also use Claude Code) it creates `jarvis-workspace`: folder structure, memory, 11 CLI tools, the dashboard and all **91 skills** (26 role playbooks + 62 process skills + 3 QA scanners).
3. **The 16 OpenBot agents.** It creates the missing profiles (existing ones are found by their `marker`), uploads their portraits, attaches their skills, creates the **HQ** channel (12 core roles) and the **JARVIS Workspace** section, and sets the **Black Dots** backdrop.
4. **Readiness test.** **Team Lead** hands a safe trial job (a draft post for the fictional café Kłos) to **Marketing**. **Quality Control** checks it with the text scanner and signs it off with a receipt. You get a report with evidence.

<details>
<summary><b>Install only the files from a terminal</b></summary>

```bash
git clone https://github.com/aievolutionpl/OpenBot-Business-Starter.git
cd OpenBot-Business-Starter
py -3 install_files.py --shared "/path/to/OpenBot/Shared" --summary-only            # dry run
py -3 install_files.py --shared "/path/to/OpenBot/Shared" --apply                   # English
py -3 install_files.py --shared "/path/to/OpenBot/Shared" --apply --lang pl         # or Polish
py -3 "/path/to/OpenBot/Shared/jarvis-workspace/tools/check.py"
```

Use `python3` on Linux and macOS. The script builds the whole `jarvis-workspace` folder with the skills, avatars, backdrop and dashboard. Creating the native OpenBot agents still needs the chat prompt above.

</details>

---

## The team (16 agents)

Every agent has a portrait in [assets/avatars/](assets/avatars/), a role card in [workspace/agents/](workspace/agents/) and its own playbook in [skills/](skills/).

### Core team in the HQ channel (12)

| | Agent | What it does | Playbook and scanners |
| :---: | --- | --- | --- |
| <img src="assets/avatars/jarvis.png" alt="Team Lead" width="52"> | **Team Lead**<br>`JARVIS` | Runs the shift. Turns your goal into tasks in `TASKS.md`, delegates (max 3 at once) and hands you results after QA. | `jarvis-jarvis` · `workspace-coordinate` |
| <img src="assets/avatars/atlas.png" alt="Developer" width="52"> | **Developer**<br>`ATLAS` | Apps, websites, scripts, integrations, tests and CI fixes. | `jarvis-atlas` · `design-anti-slop` |
| <img src="assets/avatars/nova.png" alt="Marketing" width="52"> | **Marketing**<br>`NOVA` | Brand message, copy, posts, newsletters and campaigns built on confirmed facts. | `jarvis-nova` · `workspace-humanizer` · `humanizer-pl` |
| <img src="assets/avatars/pixel.png" alt="Designer" width="52"> | **Designer**<br>`PIXEL` | Thumbnails, ad creatives, banners, brand assets and visual QA (score 75/100 or better). | `jarvis-pixel` · `design-anti-slop` |
| <img src="assets/avatars/vega.png" alt="Sales" width="52"> | **Sales**<br>`VEGA` | Lead qualification, offers, follow-up drafts and ad test plans. | `jarvis-vega` · `workspace-meta-ads` |
| <img src="assets/avatars/orion.png" alt="Research & SEO" width="52"> | **Research & SEO**<br>`ORION` | Market and competitor research, SEO audits, numbers backed by a dated URL. | `jarvis-orion` · `workspace-seo` |
| <img src="assets/avatars/athena.png" alt="Company Knowledge" width="52"> | **Company Knowledge**<br>`ATHENA` | Facts (`tools/fact.py`), decisions, SOPs, FAQ and the brand knowledge base. | `jarvis-athena` · `workspace-memory` |
| <img src="assets/avatars/echo.png" alt="Organizer" width="52"> | **Organizer**<br>`ECHO` | Mail and calendar review, daily priorities, schedule clashes and reply drafts. | `jarvis-echo` · `workspace-report` |
| <img src="assets/avatars/sentinel.png" alt="Quality Control" width="52"> | **Quality Control**<br>`SENTINEL` | Independent checks of files, facts and safety (`verify.md` + `receipt.json`). | `jarvis-sentinel` · all 3 scanners |
| <img src="assets/avatars/hermes.png" alt="Automation" width="52"> | **Automation**<br>`HERMES` | Recurring processes and schedules, always designed with a dry run first. | `jarvis-hermes` · `workspace-automation-plan` |
| <img src="assets/avatars/motion.png" alt="Video" width="52"> | **Video**<br>`MOTION` | 9:16 reels, Shorts, timed scripts, SRT captions and local `ffmpeg` edits. | `jarvis-motion` · `video-pro` |
| <img src="assets/avatars/pulse.png" alt="Social Media" width="52"> | **Social Media**<br>`PULSE` | Content calendar and channel-ready posts for YouTube, Instagram, Facebook and Discord. | `jarvis-pulse` · `workspace-social-content` |

### Extra specialists and image tools (4, in the JARVIS Workspace section)

| | Agent | What it does | Playbook |
| :---: | --- | --- | --- |
| <img src="assets/avatars/design-3d.png" alt="3D Designer" width="52"> | **3D Designer**<br>`DESIGN-3D` | 3D animations, icons, characters and scenes (Blender, GLB, STL) with geometry checks and preview renders. | `jarvis-design-3d` |
| <img src="assets/avatars/content-planner.png" alt="Content Planner" width="52"> | **Content Planner**<br>`CONTENT-PLANNER` | Content briefs for Google and AI answers (SEO/GEO) from keywords or Search Console. | `jarvis-content-planner` |
| <img src="assets/avatars/image-gemini.png" alt="Image Gemini" width="52"> | **Image Gemini**<br>`IMAGE-GEMINI` | Image tool on Gemini. Returns the image, or a ready prompt and status when no generator is connected. | `jarvis-image-gemini` |
| <img src="assets/avatars/image-gpt.png" alt="Image GPT" width="52"> | **Image GPT**<br>`IMAGE-GPT` | Image tool on GPT Image. Returns the image, or a ready prompt and status when no generator is connected. | `jarvis-image-gpt` |

### Optional Web Studio pack (5, created only when you ask)

For a company that builds websites and online shops. Off by default; see [the pack guide](workspace/packs/web-studio/README.md).

| | Agent | What it does | Playbook and checks |
| :---: | --- | --- | --- |
| <img src="assets/avatars/brief.png" alt="Client Producer" width="52"> | **Client Producer**<br>`BRIEF` | Discovery, a clear brief, a three-option proposal (never sent by itself) and the client hand-over. | `jarvis-brief` · `web-discovery-brief` |
| <img src="assets/avatars/frame.png" alt="UX Architect" width="52"> | **UX Architect**<br>`FRAME` | Sitemap, user paths, grey-box wireframes and page copy that converts. | `jarvis-frame` · `web-sitemap-wireframe` |
| <img src="assets/avatars/craft.png" alt="Frontend Developer" width="52"> | **Frontend Developer**<br>`CRAFT` | Fast, accessible, responsive pages built from the approved design. | `jarvis-craft` · `a11y_check.py` · `perf_budget.py` |
| <img src="assets/avatars/stack.png" alt="CMS & Shop Builder" width="52"> | **CMS & Shop Builder**<br>`STACK` | WordPress, WooCommerce, Shopify or Webflow, set up on staging first. | `jarvis-stack` · `secrets_scan.py` |
| <img src="assets/avatars/launch.png" alt="Launch & Performance" width="52"> | **Launch & Performance**<br>`LAUNCH` | Go-live checklist, SEO basics and speed; launches only after your approval. | `jarvis-launch` · `launch_check.py` |

Flow: `BRIEF → FRAME → PIXEL → CRAFT or STACK → SENTINEL → LAUNCH → BRIEF`.

### Optional Business Ops pack (5, created only when you ask)

For running a small business day to day: customers, money, numbers, people and the local map. Off by default; see [the pack guide](workspace/packs/business-ops/README.md).

| | Agent | What it does | Playbook and checks |
| :---: | --- | --- | --- |
| <img src="assets/avatars/care.png" alt="Customer Care" width="52"> | **Customer Care**<br>`CARE` | Reply drafts by urgency, FAQ, reply playbook and chatbot brief. Patient and warm; never sends on its own. | `jarvis-care` · `customer-care` |
| <img src="assets/avatars/ledger.png" alt="Finance Analyst" width="52"> | **Finance Analyst**<br>`LEDGER` | Monthly revenue, costs, profit and margin from your CSV exports, with the one change that matters. Read-only. | `jarvis-ledger` · `numbers.py` |
| <img src="assets/avatars/metric.png" alt="KPI Analyst" width="52"> | **KPI Analyst**<br>`METRIC` | A small honest KPI scoreboard, funnels and conversion rates, plus one test per finding. | `jarvis-metric` · `numbers.py --kpi` |
| <img src="assets/avatars/talent.png" alt="Recruiter" width="52"> | **Recruiter**<br>`TALENT` | Role profile, fair job ad, scoring sheet, structured interviews and a first-week plan. No candidate data stored. | `jarvis-talent` · `hiring-kit` |
| <img src="assets/avatars/local.png" alt="Local & Reviews" width="52"> | **Local & Reviews**<br>`LOCAL` | Google Business Profile checklist, consistent listings, calm review replies and local posts. | `jarvis-local` · `local-presence` |

**Which agents fit you?** After the install the agent asks three questions (what you sell, what eats your week, what should be better in 90 days) and runs `tools/team_fit.py`, which matches your answers to the packs and says why. Nothing is created until you say yes. For a company you onboard, `tools/client.py add --about "..."` and `client.py fit <slug>` save the suggestion on its client card. You can also add your own roles from [OPTIONAL_AGENT.md](workspace/OPTIONAL_AGENT.md).

### Studio skills from AI Evolution (6)

Six full skills from our own repositories ship in `.agents/skills/` with their references and scripts. Each role has them in its card and its "Which skill when" table.

| Skill | What it adds | Used by |
| --- | --- | --- |
| [`meta-ads-designer`](workspace-skills/meta-ads-designer/SKILL.md) | Art direction, prompts and QA for ad visuals | Sales, Marketing, Designer, Social Media, Image Gemini, Image GPT |
| [`agent-design-taste`](workspace-skills/agent-design-taste/SKILL.md) | 17 design styles with tokens, rendering and a taste score | Designer, Developer, Quality Control, Web Studio |
| [`company-brain-builder`](workspace-skills/company-brain-builder/SKILL.md) | The engine that turns a website into a company brain | Company Knowledge, Research & SEO, Marketing, Sales, Content Planner, Client Producer |
| [`epic-motion-sites`](workspace-skills/epic-motion-sites/SKILL.md) | Award-style animated product sites in one HTML file | Developer, Video, 3D Designer, Frontend Developer |
| [`cyber-defense`](workspace-skills/cyber-defense/SKILL.md) | Defensive security reviews with a local evidence CLI | Quality Control, Automation, Developer, Launch & Performance |
| [`creative-director`](workspace-skills/creative-director/SKILL.md) | Direction and review for motion video and animated UI | Video, Social Media, 3D Designer |

The **Team Lead** also has [`find-skills`](workspace-skills/find-skills/SKILL.md) from [vercel-labs/skills](https://github.com/vercel-labs/skills). When no bundled skill fits, it searches [skills.sh](https://skills.sh/) and proposes a vetted shortlist. Nothing is installed without your approval.

---

## Architecture

<p align="center"><img src="assets/readme/architecture.en.svg" alt="Architecture of the shared jarvis-workspace folder" width="100%"></p>

The install creates `<Shared>/jarvis-workspace/`:

```text
jarvis-workspace/
├── AGENTS.md, CLAUDE.md, GEMINI.md   # Entry point and rules for every AI client
├── START_HERE.md, TEAM.md            # Owner's guide and the map of 16 agents
├── ACTIVE_CONTEXT.md, TASKS.md       # Current state and the task board with a QA gate
├── agents/                           # 16 role cards (jarvis.md ... image-gpt.md)
├── skills/                           # 26 role playbooks (16 core + 5 Web Studio + 5 Business Ops)
├── .agents/skills/                   # 65 skills (62 process skills + 3 QA scanners)
├── memory/                           # FACTS.md (index), DECISIONS.md, SOP.md, ACTIVITY.json
├── templates/                        # Brief, task, handoff, decision and report templates
├── projects/, output/, evidence/     # Briefs, results and evidence under one task ID
├── approvals/, workflows/, learning/ # Owner approvals, automations and improvement ideas
├── 3d/                               # 3D Designer scenes and exports (.blend, .glb, .stl)
├── avatars/, appearance/             # 16 PNG portraits and the Black Dots backdrop
├── tools/                            # 11 CLI tools in plain Python
└── dashboard/                        # Local team view
```

OpenBot keeps its own system files next to it in `Shared/` (for example `Data/` and `Transfers/`). The installer never touches them.

### 11 local CLI tools (`tools/`)

All tools use only the Python standard library.

| Tool | What it does |
| --- | --- |
| `task.py` | Keeps the `TASKS.md` board (`add`, `set`, `list`, `next`, `check`) and refuses `done` without valid evidence. Works with English or Polish boards. |
| `receipt.py` | Writes `evidence/<ID>/receipt.json` with SHA-256 hashes of the files and an optional URL check. |
| `check.py` | Walk test of the whole workspace: relative links, project inputs, file limits, evidence gaps and fact dates. |
| `fact.py` | Saves single facts with source and date in `memory/facts/` and refreshes the `FACTS.md` index without contradictions. |
| `route.py` | Bilingual (EN/PL) router that picks the right process skill in `.agents/skills/`, with a safe `--stdin --json` mode. |
| `team_route.py` | Picks the best specialist for a short task description. |
| `publish_lock.py` | Publish lock that stops two agents from overwriting the same deploy target. |
| `review.py` | Daily and weekly reports plus improvement proposals from `memory/ACTIVITY.json`. |
| `index.py` | Builds a light keyword index of project files and facts. |
| `client.py` | Onboards a company that joins the workspace: creates `projects/<slug>/` (card, contract, brief, `reference/`, `assets/`, `brain/`), opens the audit task, runs the company-brain audit (capture, validate, build, score) and prints the exact files each subagent loads (`context <slug> --role <role>`). |
| `team_fit.py` | Matches what a company needs (owner's words, a brief or a company brain) to the optional agents in `packs/catalog.json`, with the words it heard as the reason. Advisory: creates nothing. |

---

## Workflow and quality gate

<p align="center"><img src="assets/readme/workflow.en.svg" alt="Workflow from Team Lead through specialists to Quality Control" width="100%"></p>

Before **Quality Control (`SENTINEL`)** lets work reach you, it goes through the automatic scanners in [workspace-skills/](workspace-skills/):

| Scanner | When | What it checks |
| --- | --- | --- |
| **humanizer-pl** | Public Polish text: posts, emails, offers, pages, captions | `slop_check.py` flags AI templates, empty phrases, calques and dash overuse. Needs **0 blockers**. English text goes through `workspace-humanizer`. |
| **design-anti-slop** | Websites, landing pages, UI, banners, thumbnails | `design_slop_check.py` + `shots.py` (1440 / 768 / 390 px screenshots) and a checklist. Needs **0 blockers** and **75/100** or better. |
| **video-pro** | 9:16 reels, Shorts, TikToks and short ads | `video_qa.py`: 1080×1920, H.264, loudness near -14 LUFS, caption safe zone and cut pacing. Needs **PASS**. |

---

## Languages

English is the main version. Polish is a full second language, not a machine copy.

| | English (default) | Polish (`--lang pl`) |
| --- | --- | --- |
| Agent names and descriptions | `manifest.json` | `manifest.json` → `i18n.pl` |
| Workspace docs and role cards | `workspace/` | `locales/pl/workspace/` |
| Role playbooks | `skills/jarvis-*` | `locales/pl/skills/jarvis-*` |
| Team channel | HQ | Sztab |
| Task board | Goal, Owner, Due… | Cel, Właściciel, Termin… |
| Install guide | [INSTALL.md](INSTALL.md) | [INSTALL.pl.md](INSTALL.pl.md) |

Agents always answer in the language you write in. The installer checks that every Polish file has an English original, so the two versions cannot drift apart unnoticed.

---

## Look and dashboard

<table>
  <tr>
    <td width="46%" valign="top">
      <img src="assets/appearance/Black%20Dots.jpg" alt="Black Dots backdrop preview" width="100%">
    </td>
    <td valign="top">
      <h3>Black Dots backdrop</h3>
      <p>A dark grid of neon dots with a slow rainbow drift. The agent sets it with OpenBot's backdrop tool from the self-contained <a href="assets/appearance/black-dots.html">black-dots.html</a> scene. For manual setup there is a 20 s loop, <a href="assets/appearance/Black%20Dots.mp4">Black Dots.mp4</a>, and a still, <a href="assets/appearance/Black%20Dots.jpg">Black Dots.jpg</a>. Your own backdrop is kept unless you ask for a change.</p>
      <h3>Local dashboard</h3>
      <p>A light Node.js view of the team, skills and task progress (no npm dependencies):</p>
      <pre><code>cd jarvis-workspace/dashboard
npm start</code></pre>
      <p>Then open <code>http://127.0.0.1:4173</code>.</p>
    </td>
  </tr>
</table>

<p align="center"><img src="assets/readme/dashboard.en.jpg" alt="Local team dashboard showing 16 agents, roles and skills" width="100%"></p>
<p align="center"><sub>The local dashboard after an English install: team gallery, roles and the recommended skills of each agent, read straight from your files.</sub></p>

<p align="center"><img src="assets/brand/wordmark.png" alt="OpenBot Business Starter logo" width="70%"></p>

---

## Your first trial task

After the install, try a safe job with no cost and nothing leaving your computer:

> Ask Marketing for one draft post for the fictional café Kłos with one clear call to action, checked with the humanizer scanner. Have Quality Control verify it, save the verdict in `evidence/` and close the task with a receipt.

## Safety rules

1. No agent posts, sends email, deploys to production, deletes files or starts schedules without your clear approval in chat.
2. Paid image and video generation needs a quote and your approval first. `Image Gemini` and `Image GPT` say openly when they only return a prompt.
3. Passwords, tokens and customer personal data stay out of `jarvis-workspace` (they belong in OpenBot's secure settings).

---

## Status

- **Tested automatically** (`python -m unittest discover -s tests -v`, on CI for Windows and Linux with Python 3.10 and 3.12): manifest consistency, the format of all 91 skills, 26 unique portraits, both optional packs and their catalog, every card's character row, the `numbers.py` money and KPI summaries, the web check scripts, the backdrop files, English and Polish installs, the Polish overlay matching the English base, idempotent and concurrent installs, no secrets or hard-coded user paths, the CLI tools (`check.py`, `task.py`, `fact.py`, `route.py`, `team_route.py`, `client.py`, `team_fit.py`), the `humanizer-pl` and `design-anti-slop` scanners and the dashboard reading 16 profiles.
- **Not yet verified:** a full one-prompt run that creates the 16 native agents and the channel on a clean OpenBot instance, and any native "plugin import" in OpenBot. Please open an issue if your install stops somewhere.

---

## Links

| | |
| --- | --- |
| **OpenBot** website | [openbot.run](https://openbot.run) |
| **OpenBot** source code | [github.com/nightly-labs/openbot](https://github.com/nightly-labs/openbot) |
| **OpenBot** on X | [@OpenBot_](https://x.com/OpenBot_) |
| This plugin | [github.com/aievolutionpl/OpenBot-Business-Starter](https://github.com/aievolutionpl/OpenBot-Business-Starter) |
| Workspace architecture | [github.com/aievolutionpl/agent-workspace](https://github.com/aievolutionpl/agent-workspace) |

---

<p align="center"><img src="assets/brand/logo.png" alt="AI Evolution Polska" width="72"></p>

<h3 align="center">Contribution by AI Evolution Polska</h3>

<p align="center">Designed, built and maintained by <b>AI Evolution Polska</b>, a Polish community and studio for practical AI agents.<br>
<a href="https://aievolutionpolska.pl">aievolutionpolska.pl</a> · <a href="https://x.com/AiEvolutionPL">X @AiEvolutionPL</a> · <a href="https://github.com/aievolutionpl">GitHub @aievolutionpl</a></p>

<p align="center"><sub>MIT License · OpenBot is a project of its own authors; this is a community plugin.</sub></p>
