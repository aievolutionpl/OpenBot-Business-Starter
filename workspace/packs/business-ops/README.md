# Business Ops pack (optional)

Five extra agents for running a small business day to day: customers, money, numbers, people and the local map. The pack is **off by default**. Add the whole pack or single agents only when the owner says yes, after the core team of 16 has passed the readiness test.

Not sure which ones fit? Ask the owner what the company does and what eats their week, then run:

```
py -3 tools/team_fit.py "<the owner's answer>"
py -3 tools/client.py fit <slug>        (for an onboarded company: reads its brief and company brain)
```

| Agent | Code | Character | Does | Main skills |
| --- | --- | --- | --- | --- |
| [Customer Care](agents/care.md) | `CARE` | patient, warm, never defensive | reply drafts, FAQ, reply playbook, chatbot brief | `customer-care`, `inbox-triage`, `workspace-knowledge` |
| [Finance Analyst](agents/ledger.md) | `LEDGER` | calm, precise, a little dry | monthly revenue, costs, profit and margin from CSV exports | `business-numbers`, `workspace-report`, `workspace-verify` |
| [KPI Analyst](agents/metric.md) | `METRIC` | curious, sceptical, "compared to what?" | KPI scoreboard, funnels, period comparisons, one test per finding | `business-numbers`, `workspace-campaign-measurement` |
| [Recruiter](agents/talent.md) | `TALENT` | upbeat, fair-minded | role profile, job ad, scoring sheet, interviews, first week | `hiring-kit`, `conversion-copy`, `humanizer-pl` |
| [Local & Reviews](agents/local.md) | `LOCAL` | friendly, street-smart | Google Business Profile, listings, review replies, local posts | `local-presence`, `customer-care`, `workspace-seo` |

## How the pack works with the core team

```mermaid
flowchart LR
  C[CARE<br/>customer replies] --> K[ATHENA<br/>FAQ + knowledge]
  L[LOCAL<br/>maps + reviews] --> C
  M[METRIC<br/>scoreboard] --> J[JARVIS<br/>next task]
  F[LEDGER<br/>money] --> J
  T[TALENT<br/>hiring kit] --> J
  C --> Q[SENTINEL<br/>QA before anything public]
  L --> Q
  T --> Q
```

JARVIS gives every job a task ID. NOVA (marketing), VEGA (sales) and ATHENA (company knowledge) stay the leads in their areas; the pack agents bring the specialist depth.

## Check the pack runs (no internet, standard Python)

| Script | Skill | Result |
| --- | --- | --- |
| `numbers.py <file.csv>` | `business-numbers` | monthly revenue, costs, profit, margin and top cost lines |
| `numbers.py <file.csv> --kpi --ratio orders/visits` | `business-numbers` | monthly KPI trends and conversion rates |

The script lives in `.agents/skills/business-numbers/scripts/`. It reads the file and changes nothing; skipped rows, duplicates and missing months are reported, never guessed.

## Adding the pack

1. Read `optionalPacks` in `manifest.json` from the installed starter commit (pack `business-ops`). Add only the agents the owner chose.
2. For each agent, create the profile with `create_agent` (name, title and description in the chosen language, folder `<Shared>/jarvis-workspace`), attach its role skill `jarvis-<id>` and its `recommendedSkills`, and set its portrait right away with `update_profile` (`avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png`, fallback `<clone>/assets/avatars/<id>.png`). Confirm it with `read_agent`; an agent is added only when its profile shows its portrait.
3. Put the profiles in the **JARVIS Workspace** section. They do **not** join the HQ channel; JARVIS calls them by task.
4. Copy each card from `packs/business-ops/agents/<id>.md` to `agents/<id>.md` so the dashboard shows them.
5. Run one safe trial task per new agent (fictional data, nothing sent), for example LEDGER on a three-row CSV.

Safety stays the same: no sending, publishing, payments, transfers, listing edits, candidate contact or account changes without explicit owner approval. Customer and candidate personal data never goes into the workspace.
