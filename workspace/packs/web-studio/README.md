# Web Studio pack (optional)

Five extra agents for a company that builds websites and online shops for clients. The pack is **off by default**. Add it only when the owner asks, after the core team of 16 has passed the readiness test.

| Agent | Code | Does | Main skills |
| --- | --- | --- | --- |
| [Client Producer](agents/brief.md) | `BRIEF` | discovery, brief, three-option proposal, hand-over | `web-discovery-brief`, `client-proposal`, `client-handover` |
| [UX Architect](agents/frame.md) | `FRAME` | sitemap, grey-box wireframes, page copy | `web-sitemap-wireframe`, `conversion-copy`, `competitor-analysis` |
| [Frontend Developer](agents/craft.md) | `CRAFT` | fast, accessible, responsive pages | `workspace-build`, `web-accessibility`, `web-performance` |
| [CMS & Shop Builder](agents/stack.md) | `STACK` | WordPress, WooCommerce, Shopify, Webflow on staging | `web-cms-commerce`, `security-review-lite` |
| [Launch & Performance](agents/launch.md) | `LAUNCH` | go-live checklist, SEO, speed, controlled launch | `web-launch-checklist`, `web-performance`, `workspace-seo` |

## How a client project flows

```mermaid
flowchart LR
  B[BRIEF<br/>brief + offer] --> F[FRAME<br/>sitemap + wireframes]
  F --> P[PIXEL<br/>visual design]
  P --> C[CRAFT<br/>custom code]
  P --> S[STACK<br/>CMS / shop]
  C --> Q[SENTINEL<br/>QA]
  S --> Q
  Q --> L[LAUNCH<br/>go-live after approval]
  L --> H[BRIEF<br/>hand-over]
```

JARVIS gives every step a task ID. PIXEL (design) and SENTINEL (quality control) come from the core team.

## Checks the pack runs (no internet, standard Python)

| Script | Skill | Pass means |
| --- | --- | --- |
| `a11y_check.py <folder>` | `web-accessibility` | no WCAG blockers in the HTML |
| `perf_budget.py <folder>` | `web-performance` | page and images within budget |
| `launch_check.py <folder>` | `web-launch-checklist` | READY: titles, meta, robots, sitemap, no placeholders |
| `secrets_scan.py <folder>` | `security-review-lite` | CLEAN: no keys, passwords or risky files |

All scripts live in `.agents/skills/<skill>/scripts/`. Run them with `py -3` (Windows) or `python3`.

## Adding the pack

1. Read `optionalPacks` in `manifest.json` from the installed starter commit.
2. For each agent, create the profile with `create_agent` (name, title and description in the chosen language, folder `<Shared>/jarvis-workspace`), attach its role skill `jarvis-<id>` and its `recommendedSkills`, and set its portrait right away with `update_profile` (`avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png`, fallback `<clone>/assets/avatars/<id>.png`). Confirm it with `read_agent`; the pack is added only when all 5 profiles show their portraits.
3. Put the profiles in the **JARVIS Workspace** section. They do **not** join the HQ channel; JARVIS calls them by task.
4. Copy each card from `packs/web-studio/agents/<id>.md` to `agents/<id>.md` so the dashboard shows them.
5. Run the readiness test again on one fictional client (no cost, nothing sent).

Safety stays the same: no publishing, sending, deploys, purchases, DNS changes or live payments without explicit owner approval.
