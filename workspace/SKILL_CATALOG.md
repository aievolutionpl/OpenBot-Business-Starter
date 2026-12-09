# Upstream skill catalog

Links only: apart from the seven skills listed under "Already bundled", nothing here is bundled, installed, run, or implied to be interoperable with your agent setup. Browse a pinned `SKILL.md` and its companion files before granting it access. License notes describe the linked source, not a grant from Workspace OS.

Start from the workspace skill map. Pick **one** missing tool from this list, review its companion files and permissions, and run the first try on fictional data.

**Good first picks:** Verification before completion for general work; Doc co-authoring for writing; Concept diagrams for explaining a process.


## Already bundled

These seven skills ship in `.agents/skills/` and are assigned to team roles in the [skill map](SKILL_MAP.md). Load them directly instead of fetching the upstream repository.

- `meta-ads-designer` from [aievolutionpl/meta-ads-designer](https://github.com/aievolutionpl/meta-ads-designer) (MIT)
- `agent-design-taste` from [aievolutionpl/agent-design-taste](https://github.com/aievolutionpl/agent-design-taste) (MIT)
- `company-brain-builder` from [aievolutionpl/company-brain](https://github.com/aievolutionpl/company-brain) (same owner as this starter; no license file in that repository)
- `epic-motion-sites` from [aievolutionpl/epic-motion-sites](https://github.com/aievolutionpl/epic-motion-sites) (MIT)
- `cyber-defense` from [aievolutionpl/cyber-defense-agent](https://github.com/aievolutionpl/cyber-defense-agent) (MIT)
- `creative-director` from [aievolutionpl/social-motion-agent](https://github.com/aievolutionpl/social-motion-agent) (MIT); its `studio.py` commands still need that repository's checkout
- `find-skills` from [vercel-labs/skills](https://github.com/vercel-labs/skills) (MIT), used by the Team Lead to search [skills.sh](https://skills.sh/); installs need the owner's approval

## Choose one workflow

- **Vertical video:** start with `workspace-reels`; pick Remotion for React-based timelines, or Hyperframes for HTML-first motion, only when you can render and review locally.
- **Meta Ads:** start with `workspace-meta-ads` for the test plan; use `workspace-ad-creative` for concepts and prompts, then `workspace-visual-qa` for actual renders. Load the bundled `meta-ads-designer` only for deeper production. Keep account changes and publication separate.
- **Organic content:** use `workspace-social-content`, then `workspace-humanizer`; verify before delivery.
- **Project improvements:** start with `workspace-improve`; review evidence and scope before implementation.
- **SEO:** start with `workspace-seo`; use `seo-audit` for technical depth or `ai-seo` to plan visibility checks for AI search.
- **Web and product:** use `workspace-design` before `workspace-build`; add Impeccable for interface critique, or Superpowers for implementation discipline.

To try an upstream skill manually, open its exact pinned file, review its license and companion references, and ask your agent to read it explicitly. If you want a local copy and the license permits it, review the whole skill folder at the same commit and keep the attribution. Start in a disposable workspace before granting additional tools or permissions. A public link is not an endorsement of every command or permission in the target.

## [obra/superpowers](https://github.com/obra/superpowers)

[Repository MIT license](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

- **[Brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md)** — Compare design options before building. MIT (repository); may require design approval and a written spec.
- **[Systematic debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md)** — Find the cause of a bug. MIT (repository); can ask for diagnostics and a regression test.
- **[Test-driven development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md)** — Write a failing test first. MIT (repository); expects a working test runner and may prescribe rewriting premature code.
- **[Verification before completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md)** — Verify before claiming success. MIT (repository); runs project checks that you should inspect first.

## [anthropics/skills](https://github.com/anthropics/skills)

- **[Doc co-authoring](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md)** — Draft and reader-test documents. Read-only recommendation; no directory license verified. Reader testing assumes a separate Claude session.
- **[Frontend design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md)** — Turn a UI brief into a visual direction. [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/LICENSE.txt); may modify frontend code.
- **[PDF](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/SKILL.md)** — Extract or assemble PDF files. [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/LICENSE.txt); may use pypdf and write files.
- **[Webapp testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md)** — Test a local UI. [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/LICENSE.txt); needs Playwright and a browser, and can start a local server.

## [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)

- **[React best practices](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/SKILL.md)** — Review React and Next.js performance. MIT declared in SKILL.md; measure changes in a relevant project.
- **[Web design guidelines](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines/SKILL.md)** — Review interface code. Read-only recommendation; no directory license verified. Consult the companion command reference.

## [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

[Repository MIT license](https://github.com/NousResearch/hermes-agent/blob/b49622d03f1b4e6e8bfa5e5ed1e6490d99ef25cb/LICENSE)

- **[Concept diagrams](https://github.com/NousResearch/hermes-agent/blob/b49622d03f1b4e6e8bfa5e5ed1e6490d99ef25cb/optional-skills/creative/concept-diagrams/SKILL.md)** — Explain a concept visually. MIT; uses a companion template and writes HTML.
- **[Simple English](https://github.com/NousResearch/hermes-agent/blob/b49622d03f1b4e6e8bfa5e5ed1e6490d99ef25cb/optional-skills/creative/simple-english/SKILL.md)** — Simplify English instructions. MIT; audit uses a checklist; rewrite mode can edit files.

## [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)

- **[product-marketing](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/product-marketing/SKILL.md)** — Positioning and product context; may write a project context note. Repository license: mit.
- **[content-strategy](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/content-strategy/SKILL.md)** — Editorial pillars; requires a real audience brief. Repository license: mit.
- **[social](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/social/SKILL.md)** — Organic distribution and repurposing; keep posting disabled. Repository license: mit.
- **[ads](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ads/SKILL.md)** — Campaign planning across channels; platform access is separate. Repository license: mit.
- **[ad-creative](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ad-creative/SKILL.md)** — Creative experiments; use verified claims and performance data. Repository license: mit.
- **[seo-audit](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/seo-audit/SKILL.md)** — Technical and on-page triage; browser and Search Console strengthen evidence. Repository license: mit.
- **[ai-seo](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ai-seo/SKILL.md)** — AI search visibility; observations are not ranking guarantees. Repository license: mit.
- **[video](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/video/SKILL.md)** — Choose an editing or rendering route; models and APIs may incur cost. Repository license: mit.

## [remotion-dev/skills](https://github.com/remotion-dev/skills)

- **[remotion-best-practices](https://github.com/remotion-dev/skills/blob/10b5cd071dbddba63e0cf14f651a0dea529eae53/skills/remotion-best-practices/SKILL.md)** — Programmatic React video; dependencies and product licensing are separate. Repository license: not confirmed in metadata; browse only.
- **[remotion-captions](https://github.com/remotion-dev/skills/blob/10b5cd071dbddba63e0cf14f651a0dea529eae53/skills/remotion-captions/SKILL.md)** — Captions for short-form; use consented media and proofread the transcript. Repository license: not confirmed in metadata; browse only.

## [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

- **[Hyperframes](https://github.com/heygen-com/hyperframes/blob/ca034071d0a63afdf41d75d390188250bc87289e/skills/hyperframes/SKILL.md)** — HTML-first motion production; requires a separate renderer and dependencies. Repository license: apache-2.0.

## [pbakaus/impeccable](https://github.com/pbakaus/impeccable)

- **[Impeccable](https://github.com/pbakaus/impeccable/blob/160d91b474822861cdc0613f3d5d65738c2d97ac/.agents/skills/impeccable/SKILL.md)** — Frontend design and review; may modify project code and needs companion files. Repository license: apache-2.0.

## Agent CLI references

These links are to tools, not skill bundles. The starter includes local playbooks `workspace-codex-cli` and `workspace-agent-cli` alongside these references.

- [OpenAI Codex](https://github.com/openai/codex) — code review, implementation and CLI docs.
- [Claude Code](https://github.com/anthropics/claude-code) — terminal-based coding workflow.
- [OpenCode](https://github.com/anomalyco/opencode) — terminal agent with configurable model providers.

## From the Agent Workspace toolbox

Skills we actually downloaded and used next to Hermes, re-checked on GitHub with license and exact commit. Links only — start with `workspace-skill-scout` to vet one.

Skills we actually use next to Hermes, checked on GitHub with a license and a pinned commit. Links only; start with `workspace-skill-scout`.

### Knowledge & notes
- **[Obsidian Markdown](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/obsidian-markdown/SKILL.md)** — Write notes with links, embeds and callouts. [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) · [MIT](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/LICENSE).
- **[Obsidian Bases](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/obsidian-bases/SKILL.md)** — Turn notes into filterable tables. [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) · [MIT](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/LICENSE).
- **[JSON Canvas](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/json-canvas/SKILL.md)** — Map a project on a visual board. [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) · [MIT](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/LICENSE).
- **[Defuddle](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/defuddle/SKILL.md)** — Save a web page as clean Markdown. [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) · [MIT](https://github.com/kepano/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/LICENSE).
- **[Convert documents to Markdown](https://github.com/firecrawl/anydoc/blob/6feb6c2aedd69b97fa8af112ffeb187dcf79986e/skills/convert-documents-to-markdown/SKILL.md)** — PDF, DOCX or slides into agent-readable text. [firecrawl/anydoc](https://github.com/firecrawl/anydoc) · [MIT](https://github.com/firecrawl/anydoc/blob/6feb6c2aedd69b97fa8af112ffeb187dcf79986e/LICENSE).

### Engineering
- **[Grilling](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/grilling/SKILL.md)** — Stress-test a plan with hard questions. [mattpocock/skills](https://github.com/mattpocock/skills) · [MIT](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/LICENSE).
- **[Writing for agents](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/writing-for-agents/SKILL.md)** — Write prompts and docs agents follow. [mattpocock/skills](https://github.com/mattpocock/skills) · [MIT](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/LICENSE).
- **[Domain modeling](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/engineering/domain-modeling/SKILL.md)** — Name the core concepts before coding. [mattpocock/skills](https://github.com/mattpocock/skills) · [MIT](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/LICENSE).
- **[Codebase design](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/engineering/codebase-design/SKILL.md)** — Shared vocabulary for deep modules. [mattpocock/skills](https://github.com/mattpocock/skills) · [MIT](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/LICENSE).
- **[Improve codebase architecture](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/engineering/improve-codebase-architecture/SKILL.md)** — Find refactors that simplify the code. [mattpocock/skills](https://github.com/mattpocock/skills) · [MIT](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/LICENSE).
- **[Archify](https://github.com/tt-a1i/archify/blob/3dccf81688933b5a019b2487c806ccf2c54e840b/archify/SKILL.md)** — Draw the architecture of a codebase. [tt-a1i/archify](https://github.com/tt-a1i/archify) · [Apache-2.0](https://github.com/tt-a1i/archify/blob/3dccf81688933b5a019b2487c806ccf2c54e840b/LICENSE).
- **[Simplify codebase](https://github.com/tt-a1i/archify/blob/3dccf81688933b5a019b2487c806ccf2c54e840b/.agents/skills/simplify-codebase/SKILL.md)** — Remove accidental complexity. [tt-a1i/archify](https://github.com/tt-a1i/archify) · [Apache-2.0](https://github.com/tt-a1i/archify/blob/3dccf81688933b5a019b2487c806ccf2c54e840b/LICENSE).
- **[Test value](https://github.com/tt-a1i/archify/blob/3dccf81688933b5a019b2487c806ccf2c54e840b/.agents/skills/test-value/SKILL.md)** — Keep tests that catch real bugs. [tt-a1i/archify](https://github.com/tt-a1i/archify) · [Apache-2.0](https://github.com/tt-a1i/archify/blob/3dccf81688933b5a019b2487c806ccf2c54e840b/LICENSE).

### Agents & tools
- **[Find skills](https://github.com/vercel-labs/skills/blob/71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862/skills/find-skills/SKILL.md)** — Search for a skill before writing one. [vercel-labs/skills](https://github.com/vercel-labs/skills) · [MIT](https://github.com/vercel-labs/skills/blob/71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862/LICENSE).
- **[CLI-Anything hub](https://github.com/hkuds/cli-anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/cli-hub-meta-skill/SKILL.md)** — Pick a ready agent CLI for a desktop app. [hkuds/cli-anything](https://github.com/hkuds/cli-anything) · [Apache-2.0](https://github.com/hkuds/cli-anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/LICENSE).
- **[Browser harness](https://github.com/browser-use/browser-harness/blob/83bd7548823fd9fee65463014a79c35ff338ec3d/skills/browser-harness/SKILL.md)** — Let an agent drive a real browser. [browser-use/browser-harness](https://github.com/browser-use/browser-harness) · [MIT](https://github.com/browser-use/browser-harness/blob/83bd7548823fd9fee65463014a79c35ff338ec3d/LICENSE).
- **[Agent Reach](https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/agent_reach/skill/SKILL.md)** — Read X, Reddit, YouTube and more from one tool. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · [MIT](https://github.com/Panniantong/Agent-Reach/blob/8d9ecc1f5521fe7d223cde782aaa4005695e2671/LICENSE).

### Research
- **[Last 30 days](https://github.com/mvanhorn/last30days-skill/blob/f9dadcaf1797cf5ed38f2c1eb50841f37c2d46c7/skills/last30days/SKILL.md)** — What people said about a topic this month. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) · [MIT](https://github.com/mvanhorn/last30days-skill/blob/f9dadcaf1797cf5ed38f2c1eb50841f37c2d46c7/LICENSE).

### Visual & motion
- **[Scroll World](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/SKILL.md)** — Scroll-scrubbed fly-through landing page. [oso95/scroll-world](https://github.com/oso95/scroll-world) · [MIT](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/LICENSE).
- **[One-shot hero landing pages](https://github.com/nroadley/Creating-Oneshot-Hero-Landing-Pages/blob/83a1abeb7fd8de76682e2b3f228231d59813884b/SKILL.md)** — Video-scrubbing parallax hero. [nroadley/Creating-Oneshot-Hero-Landing-Pages](https://github.com/nroadley/Creating-Oneshot-Hero-Landing-Pages) · [MIT](https://github.com/nroadley/Creating-Oneshot-Hero-Landing-Pages/blob/83a1abeb7fd8de76682e2b3f228231d59813884b/LICENSE).
- **[Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft/blob/c358f0c84e17d731fd4b16a96b4389675c8dc4bd/SKILL.md)** — Plan cinematic shots for code-made films. [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) · [Apache-2.0](https://github.com/Vincentwei1021/video-shotcraft/blob/c358f0c84e17d731fd4b16a96b4389675c8dc4bd/LICENSE).
- **[img2threejs](https://github.com/img2threejs/img2threejs/blob/0c0c49bc168e648dbaf9c8c080474de0b3a941b6/SKILL.md)** — Turn a reference image into a Three.js model.js. [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs) · [Apache-2.0](https://github.com/img2threejs/img2threejs/blob/0c0c49bc168e648dbaf9c8c080474de0b3a941b6/LICENSE).

### Brand & design
- **[Brand style guide](https://github.com/rampstackco/claude-skills/blob/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/skills/brand-style-guide/SKILL.md)** — Write a usable brand guide. [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) · [MIT](https://github.com/rampstackco/claude-skills/blob/9d281db6e7a5c4a0084ba89c91633a07f5f7e42b/LICENSE).
- **[ICM Architect](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md)** — Design a process or idea into a folder-as-architecture workspace, or restructure an existing repo or vault (Interpretable Context Methodology). [RinDig/icm-architect](https://github.com/RinDig/icm-architect) · [MIT](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/LICENSE). `workspace-restructure`, `tools/check.py`, `tools/index.py` and the contract template adapt its ideas; reach for the full skill for pipelines, context maps or quote-checked knowledge bundles.
- **[Step Beyond (full)](https://github.com/aievolutionpl/step-beyond/blob/8f9dd8ef4d47d9523c39f101406bc448addd91bf/skills/step-beyond/SKILL.md)** — The full version of workspace-step-beyond. [aievolutionpl/step-beyond](https://github.com/aievolutionpl/step-beyond) · [MIT](https://github.com/aievolutionpl/step-beyond/blob/8f9dd8ef4d47d9523c39f101406bc448addd91bf/LICENSE).

## [aievolutionpl/social-motion-agent](https://github.com/aievolutionpl/social-motion-agent)

- **[Social Motion Studio](https://github.com/aievolutionpl/social-motion-agent/blob/094f23609e613e97fa863c7da0fafb125ba507d2/.agents/skills/social-motion-studio/SKILL.md)** — Motion films, explainers and screen tutorials. [MIT repository license](https://github.com/aievolutionpl/social-motion-agent/blob/094f23609e613e97fa863c7da0fafb125ba507d2/LICENSE). Requires its own production workspace and potentially external renderers or providers. Review prerequisites, dependencies and permissions; start locally with workspace-reels and workspace-visual-qa.
