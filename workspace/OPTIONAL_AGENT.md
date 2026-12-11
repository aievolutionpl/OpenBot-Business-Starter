# Adding optional agents after install

The core team (16 profiles) covers most work. Optional agents add depth for one kind of business. Add them only after the core team passes the readiness test, and only the ones the owner says yes to.

## 1. Match agents to the business (2 minutes)

Ask the owner three questions and write the answers down in their words:

1. What does the company sell, to whom, and where (online, a shop with an address, for clients)?
2. What takes the most time every week (customer messages, numbers, hiring, reviews, client websites)?
3. What should be better in 90 days?

Then run the matcher. It names each fitting agent with the words it heard and creates nothing:

```
py -3 tools/team_fit.py "<the owner's answers>"
py -3 tools/client.py fit <slug>        (for an onboarded company: brief + company brain)
```

Show the owner the list and let them choose. `client.py add --about "<answers>"` stores the same suggestion on the client card.

## 2. Ready-made packs

Each pack ships cards, playbooks, portraits and profile texts in English and Polish. Agents can be added one by one.

### Web Studio (5 agents): companies that build websites and shops for clients

Guide: [packs/web-studio/README.md](packs/web-studio/README.md).

| Agent | Code | Does |
| --- | --- | --- |
| Client Producer | `BRIEF` | discovery, brief, three-option proposal, hand-over |
| UX Architect | `FRAME` | sitemap, wireframes, page copy |
| Frontend Developer | `CRAFT` | fast, accessible pages |
| CMS & Shop Builder | `STACK` | WordPress, WooCommerce, Shopify, Webflow on staging |
| Launch & Performance | `LAUNCH` | go-live checklist, SEO, speed |

### Business Ops (5 agents): running a small business day to day

Guide: [packs/business-ops/README.md](packs/business-ops/README.md).

| Agent | Code | Does |
| --- | --- | --- |
| Customer Care | `CARE` | reply drafts, FAQ, reply playbook, chatbot brief |
| Finance Analyst | `LEDGER` | revenue, costs, profit and margin from CSV exports (read-only) |
| KPI Analyst | `METRIC` | KPI scoreboard, funnels, period comparisons |
| Recruiter | `TALENT` | job ads, fair criteria, interviews, first week |
| Local & Reviews | `LOCAL` | Google Business Profile, listings, review replies |

The full list with matching keywords is in [packs/catalog.json](packs/catalog.json).

## 3. Your own role

Idea without a ready card: **Course Designer (`COACH`)**: training materials, exercises and trainer notes.

To add your own role, copy a pack card as a template into `agents/<id>.md` (keep the Character row: two sentences on how the agent thinks and talks), write its skill in `skills/jarvis-<id>/SKILL.md` (sections: when to use, procedure, which skill when, recommended skills, report and limits), update `team.json`, and register the profile in OpenBot only after the owner approves the scope. Give it a square PNG portrait under 512 KB in `avatars/<id>.png`.
