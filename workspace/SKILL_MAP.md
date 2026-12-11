# Skill map

Run the local router from [ROUTER.md](ROUTER.md) before a larger task, then load **one** skill that fits the current stage of work.

## Three quality scanners (required before hand-off)

| What you check | Skill folder (`.agents/skills/`) | Required result |
| --- | --- | --- |
| Public text (Polish; use `workspace-humanizer` for English) | `humanizer-pl` | `slop_check.py`: 0 blockers |
| Website, screen, banner, graphic | `design-anti-slop` | `design_slop_check.py`: 0 blockers, 3 screenshots (`shots.py`), score >= 75/100 |
| Vertical video, reel, Short, ad | `video-pro` | `video_qa.py`: `PASS` |

## 36 general process skills (`workspace-*`)

| Situation / bottleneck | Skill | What you get |
| --- | --- | --- |
| Vague brief | `workspace-intake` | A task with clear acceptance criteria |
| Several dependent steps | `workspace-plan` | Step order and the smallest useful stage |
| Claims without sources | `workspace-research` | Claim-to-source map with gaps marked |
| A process people must repeat | `workspace-docs` | A guide with requirements and expected result |
| Code changes to review | `workspace-git-review` | Findings with file locations and tests |
| Before marking a task done | `workspace-verify` | A check of the real artifact with a verdict |
| End of session or hand-off | `workspace-handoff` | Resume point, evidence and open questions |
| Several workers at once | `workspace-coordinate` | Clear owners and clean file boundaries |
| A lasting project fact | `workspace-memory` | A fact record with source and date, no clutter |
| Daily or weekly report | `workspace-report` | Results summary with evidence and next step |
| A recurring problem | `workspace-dreaming` | One evidence-backed improvement proposal |
| Automation candidate | `workspace-automation-plan` | Plan with dry run, approvals and stop rule |
| Visual direction | `workspace-design` | Visual spec and checklist |
| Campaign or offer | `workspace-marketing` | Message map, channel plan and success measure |
| Short 9:16 video script | `workspace-reels` | Timed script, shot list and captions |
| A company joins the workspace | `workspace-client-onboarding` | `projects/<slug>/` folders, audit task, company brain, context per role |
| Work for a real company | `workspace-company-brain` | Client facts, approved claims, brand tokens |
| Meta ads (FB/IG) | `workspace-meta-ads` | Creative variants and test plan (no spend) |
| Search visibility | `workspace-seo` | SEO audit with evidence and a priority list |
| Building a working feature | `workspace-build` | A small implementation with repeatable tests |
| One safe extra after sign-off | `workspace-step-beyond` | A reversible improvement after full verification |
| Code review with Codex CLI | `workspace-codex-cli` | A bounded task with an independent check |
| Choosing a CLI tool | `workspace-agent-cli` | A task matched to a specific CLI agent |
| Resuming in a new session | `workspace-continuity` | Clear owner, evidence and next step |
| Looking for an outside skill | `workspace-skill-scout` | Source and license review plus a trial on fictional data |
| Risky or costly plan | `workspace-grill` | Hard questions that test assumptions before start |
| Messy existing folder | `workspace-restructure` | Move map, migration and `tools/check.py` |
| Scattered notes | `workspace-knowledge` | Linked notes with sources and an index |
| Text sounds like an AI template | `workspace-humanizer` | Natural edit that keeps every fact |
| Improving an existing project | `workspace-improve` | Evidence-based backlog and a first safe step |
| Ad graphics and concepts | `workspace-ad-creative` | Visual concepts, copy and prompts per format |
| Organic posts and carousels | `workspace-social-content` | Drafts and slide briefs per platform |
| QA of graphics and screenshots | `workspace-visual-qa` | Defect list on the image, fixes and verdict |
| Campaign results and KPIs | `workspace-campaign-measurement` | Comparable KPI totals, tracking gaps and a decision |
| Build or CI failure | `workspace-ci-triage` | Failing step, cause and a verify command |
| Backlog priorities | `workspace-backlog-triage` | Task IDs ordered by impact and dependencies |
| Picking the next skill | `workspace-router` | One next procedure and its path |

## 18 web studio and business skills

| Situation / bottleneck | Skill | What you get |
| --- | --- | --- |
| New website or shop project | `web-discovery-brief` | A 9-section brief in `projects/<client>/brief.md` |
| A client asks for a quote | `client-proposal` | Three priced options, never sent by the agent |
| Pages must be planned before design | `web-sitemap-wireframe` | Sitemap, user paths and grey-box wireframes |
| A landing or page must convert | `conversion-copy` | Headline, proof, objections and one call to action |
| WordPress, WooCommerce, Shopify or Webflow | `web-cms-commerce` | Platform choice and a staging-first setup plan |
| Page must work for everyone | `web-accessibility` | `a11y_check.py`: PASS (WCAG 2.2 subset) |
| Page is slow or heavy | `web-performance` | `perf_budget.py`: PASS, Core Web Vitals targets |
| Site is about to go live | `web-launch-checklist` | `launch_check.py`: READY plus a manual go-live list |
| Before release or hand-over | `security-review-lite` | `secrets_scan.py`: CLEAN |
| Project is finished | `client-handover` | Access list (no passwords), editing guide, support terms |
| Brand needs a system | `brand-kit` | `brand.md` and `brand-tokens.json` |
| Comparing rivals | `competitor-analysis` | A dated comparison table and gaps to use |
| Finding and contacting leads | `sales-outreach` | A lead list and drafts only (GDPR-aware) |
| Mail and calendar pile up | `inbox-triage` | Sorted inbox and reply drafts, nothing sent |
| Customers wait for answers | `customer-care` | Reply drafts by urgency, FAQ entries, a reply playbook, nothing sent |
| Where does the money go? | `business-numbers` | `numbers.py`: monthly revenue, costs, margin or KPI trends from a CSV |
| The team must grow | `hiring-kit` | Role profile, fair job ad, scoring sheet, interview questions |
| Maps, listings and reviews | `local-presence` | Google Business Profile checklist, review reply drafts, local report |

## 7 bundled specialist skills

Full skills from the AI Evolution repositories and from vercel-labs/skills, bundled with their references and scripts. Each one ends with an "In the OpenBot workspace" section that says who uses it and how to run it.

| Situation / bottleneck | Skill | What you get |
| --- | --- | --- |
| Ad visuals need full art direction | `meta-ads-designer` | Researched concepts, model-ready prompts, `prompt_lint.py` and `qa.py` checks |
| A UI must not look generic | `agent-design-taste` | One chosen style, tokens, a rendered page and a taste score |
| A new client has only a website | `company-brain-builder` | `projects/<client>/brain/` with facts, approved claims and a brand book |
| An animated product page | `epic-motion-sites` | A single-file motion site and a `verify.py` report |
| Security review of own code, agents or site | `cyber-defense` | Scoped evidence, prioritised findings and an HTML report |
| Directing a motion video or animated UI | `creative-director` | A locked style, shot plan and review passes |
| No bundled skill fits the job | `find-skills` | A vetted shortlist from skills.sh; nothing installed without approval |

## 26 team role playbooks (`skills/jarvis-*/`)

Each of the 16 profiles has its own role playbook assigned in OpenBot (`skills/jarvis-jarvis/` … `skills/jarvis-image-gpt/`). Five more (`jarvis-brief`, `jarvis-frame`, `jarvis-craft`, `jarvis-stack`, `jarvis-launch`) belong to the optional [Web Studio pack](packs/web-studio/README.md), and five (`jarvis-care`, `jarvis-ledger`, `jarvis-metric`, `jarvis-talent`, `jarvis-local`) to the optional [Business Ops pack](packs/business-ops/README.md). `py -3 tools/team_fit.py "<what the company needs>"` suggests which ones fit. Every playbook has a **Which skill when** table. External skill catalogs are in [SKILL_CATALOG.md](SKILL_CATALOG.md), and connecting new clients is described in [BOOTSTRAP.md](BOOTSTRAP.md).
