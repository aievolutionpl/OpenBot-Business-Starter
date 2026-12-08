# Adding optional roles after install

Add these only after the core team (16 profiles) is confirmed ready and the owner asks for them.

## Ready-made pack: Web Studio (5 agents)

For a company that builds websites and online shops. Cards, playbooks, avatars and profile texts are included; see [packs/web-studio/README.md](packs/web-studio/README.md).

| Agent | Code | Does |
| --- | --- | --- |
| Client Producer | `BRIEF` | discovery, brief, three-option proposal, hand-over |
| UX Architect | `FRAME` | sitemap, wireframes, page copy |
| Frontend Developer | `CRAFT` | fast, accessible pages |
| CMS & Shop Builder | `STACK` | WordPress, WooCommerce, Shopify, Webflow on staging |
| Launch & Performance | `LAUNCH` | go-live checklist, SEO, speed |

## Ideas for your own roles

- **Finance Analyst (`LEDGER`):** costs, margins and CSV reports (read-only by default; no transfers or billing changes).
- **Customer Care (`CARE`):** ticket triage and reply drafts (sent only after approval); pairs with `inbox-triage`.
- **Trainer / Course Designer (`COACH`):** training materials, exercises and trainer notes.
- **KPI Analyst (`METRIC`):** scoreboards, funnels and period comparisons; pairs with `workspace-campaign-measurement`.

To add your own role, copy a pack card as a template into `agents/<id>.md`, write its skill in `skills/jarvis-<id>/SKILL.md` (sections: when to use, procedure, which skill when, recommended skills, report and limits), update `team.json`, and register the profile in OpenBot only after the owner approves the scope.
