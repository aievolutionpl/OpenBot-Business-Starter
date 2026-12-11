---
name: openbot-business-starter
description: "Install the complete JARVIS company workspace in OpenBot from one GitHub link: shared folder structure, memory, 11 CLI tools, dashboard, 91 skills (3 QA scanners), 16 agent profiles with avatars plus two optional 5-agent packs (Web Studio, Business Ops) matched to the owner's needs, the HQ team channel and the Black Dots backdrop. English by default, Polish with --lang pl."
license: MIT
metadata:
  version: "1.6.0"
---

# OpenBot Business Starter

This skill turns one OpenBot instance into a ready-to-work AI company. It reads `manifest.json`, runs `install_files.py` and follows the detailed guide in [INSTALL.md](INSTALL.md) ([Polski](INSTALL.pl.md)).

## Ground rules

1. **One commit.** Clone the repository into your own workspace, record the commit SHA and read `manifest.json`, `INSTALL.md` and `install_files.py` from exactly that commit.
2. **Idempotent and respectful.** Keep files the user changed (`preserved`), existing profiles found by `marker`, custom section order and the user's own backdrop.
3. **Every agent gets its portrait.** Right after `create_agent`, set the profile's avatar from the repository with `update_profile` (`avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png`, fallback `<clone>/assets/avatars/<id>.png`) and confirm it with `read_agent`. Never generate or substitute a portrait. The install is done only at 16/16 avatars (plus one per optional agent the owner chose), or with the failures named in the report.
4. **No secrets, nothing external without approval.** Connect no accounts, start no schedules, run no paid image generation during the readiness test, and write no tokens to files.

## Language

Pick the workspace language from the owner's chat: **English** by default, **Polish** when the owner writes in Polish or asks for it. Pass it as `--lang en|pl`. With `pl`, use each agent's `i18n.pl` name, title and description from `manifest.json` and the channel name from `i18n.pl.channel`.

## Short install path

1. Find the existing `Shared` folder of this OpenBot instance; `jarvis-workspace` is created inside it.
2. Dry run: `py -3 install_files.py --shared "<Shared>" --lang <en|pl> --summary-only` (or `python3`). Expect `"package": "valid"`.
3. Install: `py -3 install_files.py --shared "<Shared>" --lang <en|pl> --apply` (add `--claude` when the owner also uses Claude Code).
4. Check: `py -3 "<Shared>/jarvis-workspace/tools/check.py"`, `task.py check`, `fact.py check`.
5. Create the 16 profiles with their avatars (set right after each `create_agent`), role skills, QA scanners, the **HQ** channel (12 members), the **JARVIS Workspace** section, the **Black Dots** backdrop and the readiness test exactly as in [INSTALL.md](INSTALL.md).
6. Fit the team to the owner: three questions, `tools/team_fit.py "<answers>"`, then add only the optional agents the owner picks (INSTALL.md, section 4).
