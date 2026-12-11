# Install guide for the OpenBot agent

**English** · [Polski](INSTALL.pl.md)

The owner starts the install with a chat request, for example: *"Install this plugin: https://github.com/aievolutionpl/OpenBot-Business-Starter"*. Use only documented OpenBot tools and respect approval cards. `manifest.json` and this guide define the package scope.

## 0. Choose the language

- **English** (`en`) is the default. Use **Polish** (`pl`) when the owner writes in Polish or asks for it.
- Pass the choice as `--lang <en|pl>` to `install_files.py`.
- With `pl`, take each agent's `name`, `title` and `description` from its `i18n.pl` block in `manifest.json` and the channel name from `i18n.pl.channel` (`Sztab`). With `en`, use the top-level fields (channel `HQ`).

## 1. Check the package and install the shared folder

1. Clone the repository into a new folder **inside your own workspace** (call it `<clone>`). Record the commit SHA and read `SKILL.md`, `manifest.json`, `INSTALL.md` and `install_files.py` from that same commit.
2. Find the existing shared folder (`Shared`) of this OpenBot instance from your context. `jarvis-workspace` is created inside it.
3. Dry run first (Python 3.10+):
   `py -3 install_files.py --shared "<Shared>" --lang <en|pl> --summary-only`
   (`python3` on Linux and macOS). Expect `"package": "valid"` and the right target path.
4. If the dry run shows no conflict, install:
   `py -3 install_files.py --shared "<Shared>" --lang <en|pl> --apply`
   (add `--claude` when the owner also uses Claude Code).
   - `preserved` means the owner changed that file earlier: **keep it** and list it in the report.
   - If the path belongs to an unrelated project or a folder conflict appears, stop and ask the owner.
5. Check the installed folder:
   - `py -3 "<Shared>/jarvis-workspace/tools/check.py"`
   - `py -3 "<Shared>/jarvis-workspace/tools/task.py" check`
   - `py -3 "<Shared>/jarvis-workspace/tools/fact.py" check`
6. Load the schemas of these OpenBot tools: `list_agents`, `read_agent`, `create_agent`, `update_profile`, `add_agent_folders`, `list_models`, `list_local_skills`, `read_local_skill`, `create_skill`, `install_local_skill`, `list_sections`, `create_section`, `assign_agent_section`, `list_channels`, `create_channel`, `update_channel`, `set_backdrop`. If one is missing, report exactly which and keep the progress made. Never edit OpenBot's internal databases by hand.

## 2. Create the 16 profiles, attach skills, set avatars

1. **Find existing profiles** by the `marker` from `manifest.json` at the start of the description (read with `read_agent`).
   - Exactly one match: reuse it, even if the owner renamed it. If the description differs, report it for a decision instead of overwriting.
   - Duplicate markers, or a taken name without a marker: report the conflict. Leave unrelated profiles untouched.
2. **Create missing profiles** one by one with `create_agent`, passing `name`, `title`, `description` (in the chosen language) and `folders` set to `<Shared>/jarvis-workspace`.
   - `kind: "team"` roles inherit the installer's model.
   - Image tools (`kind: "image-tool"`: Image Gemini and Image GPT): check the `providerHint` provider with `list_models`. Use it when available with image support. Otherwise create the profile on the installer's model in prompt-draft mode and say so in the report. Do not test paid generation.
   - **Set the portrait right away**, before the next profile: `update_profile` with `avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png` (see step 4). A profile is not finished until its avatar is confirmed.
   - As `initialMessage`, give the role from `manifest.json` and ask the agent to read `<Shared>/jarvis-workspace/START_HERE.md` and its card `agents/<id>.md`, then confirm it is ready.
   - Save each profile's `nativeId` in `<Shared>/jarvis-workspace/registry.json`. On a resumed install, add the shared folder with `add_agent_folders` to any profile that lacks it.
3. **Register and attach skills** (`list_local_skills`, `create_skill`, `install_local_skill`):
   - `create_skill` reads from a path **inside your own workspace**, so use `<clone>/skills/jarvis-<id>/` for the **16 role skills**. For a Polish install, use `<clone>/locales/pl/skills/jarvis-<id>/` instead. Record the ID and revision. On a name clash, compare with `read_local_skill` and report instead of overwriting.
   - Register the **3 QA scanners** from `<clone>/workspace-skills/humanizer-pl`, `design-anti-slop` and `video-pro`.
   - Attach to each of the 16 profiles its own `jarvis-<id>` skill plus the entries in its `recommendedSkills` that are registered. Confirm with `read_agent` that they are installed and enabled, and do not re-enable skills the owner switched off.
   - The other `workspace-*` process skills are already available to every agent in `<Shared>/jarvis-workspace/.agents/skills/` and through `tools/route.py`.
4. **Avatars (every profile gets its portrait from the repository):** the 26 portraits ship in `assets/avatars/<id>.png` (manifest field `avatar`) and the installer copies them to `<Shared>/jarvis-workspace/avatars/<id>.png`. For each new profile, or an existing one without the owner's own icon:
   - call `update_profile` with `avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png` (square PNG, under 512 KB);
   - if the tool refuses that path (for example because it only reads inside your own workspace, like `create_skill`), retry once with `<clone>/assets/avatars/<id>.png`; both files are identical;
   - confirm with `read_agent` that the profile now has an avatar. Never generate, download or substitute another image; if both paths fail, record the profile and the exact error for the final report.
   - Keep the owner's own icon on a profile that already has one.

## 3. Channel, section, backdrop and readiness test

1. **Team channel** (`HQ`, or `Sztab` in Polish): check `list_channels`, active and archived. Create the channel with the 12 `channelMembers` and the **Team Lead** ID as `leadAgentId`. Start the channel instructions with `channelMarker`, then add: "The lead gives each job a task ID in TASKS.md, hands it to one specialist (at most 3 at once), routes the result to Quality Control (SENTINEL) before the owner sees it, and keeps everything in the jarvis-workspace folder."
   - If a channel with this marker exists, only add the missing members with `update_channel`. Report clashes or an archived channel to the owner.
2. **Section `JARVIS Workspace`:** use `list_sections`, create the section if missing and place the new profiles with `assign_agent_section`. Keep the owner's manual reordering on a resumed install.
3. **Backdrop `Black Dots`:** if `openbot.set_backdrop` is available and the owner has no custom backdrop to keep, call it with:
   - `html`: the full text of `<Shared>/jarvis-workspace/appearance/black-dots.html` (a self-contained animated HTML page; the tool takes HTML, not a video path),
   - `title`: `Black Dots`,
   - `bubbles`: `manifest.json` → `backdrop.bubbles`.
   Record `Black Dots` in `registry.json` (`backdrop`). Without the tool, point the owner to `appearance/README.md` for the manual video upload (`Black Dots.mp4`).
4. **Readiness test (no cost, nothing external):**
   - Re-read `list_agents`, the profile skills, the channel members and **every profile's avatar** (`read_agent`): expect 16/16 (plus one per optional agent added later). Set any missing portrait now as in step 2.4.
   - Ask **Team Lead** to hand a safe trial task to **Marketing**: one draft post for the fictional café Kłos (one call to action, `humanizer-pl` or `workspace-humanizer` check with 0 blockers, saved in `output/DEMO-01/`). Then **Quality Control** writes `pass` in `evidence/DEMO-01/verify.md`, runs `tools/receipt.py DEMO-01 --file ...` and closes the task in `TASKS.md`.
   - Then run `py -3 "<Shared>/jarvis-workspace/tools/check.py"` and `task.py check` again.
5. **Final report:** give the path `<Shared>/jarvis-workspace`, the folder status, the 16 profiles, avatars (`16/16` or the profiles still without a portrait and why), skills, channel, section, backdrop, the readiness test result and any missing tools or providers.

## 4. Fit the team to the owner (after a successful readiness test)

1. **Three questions**, answered in the owner's own words: what the company sells, to whom and where; what takes the most time every week; what should be better in 90 days. If they want to add their company now, also ask for the website and whether a polite crawl is OK.
2. **Match:** `py -3 "<Shared>/jarvis-workspace/tools/team_fit.py" "<their answers>"`. It lists the optional agents that fit, with the words it heard, from `packs/catalog.json`: the **Web Studio** pack (`BRIEF`, `FRAME`, `CRAFT`, `STACK`, `LAUNCH`) for website and shop studios, the **Business Ops** pack (`CARE`, `LEDGER`, `METRIC`, `TALENT`, `LOCAL`) for running a small business. It creates nothing.
3. **Offer, do not push:** show the suggestions with one line each on why, and let the owner pick whole packs, single agents or none. Create agents only after a clear yes, following `packs/<pack>/README.md` (profile, role skill, recommended skills, portrait confirmed with `read_agent`, card copied to `agents/<id>.md`).
4. **Add the company** when the owner agrees: `py -3 tools/client.py add "<Company>" --url <site> --about "<their answers>"` (add `--crawl` only with their OK). The suggestion is saved on `projects/<slug>/CLIENT.md` and refreshed after every audit (`tools/client.py fit <slug>`).
5. Add to the final report which optional agents were suggested, which ones the owner chose and their avatars (for example `LOCAL 1/1`).
