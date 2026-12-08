# Adding optional roles after install

Once the core team (16 profiles) is confirmed ready, you can add more specialists, for example:

- **Finance Analyst (`LEDGER`):** costs, margins and CSV reports (read-only by default; no transfers or billing changes).
- **Customer Care (`CARE`):** ticket triage and reply drafts (sent only after approval).
- **Trainer / Course Designer (`COACH`):** training materials, exercises and trainer notes.
- **KPI Analyst (`METRIC`):** scoreboards, funnels and period comparisons.

To add a role, create its card in `agents/<id>.md` and its skill in `skills/jarvis-<id>/SKILL.md`, update `team.json`, and register the profile in OpenBot only after the owner approves the scope.
