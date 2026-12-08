# Task and hand-off protocol

Every task, project file, result, piece of evidence and approval lives inside the shared `jarvis-workspace` folder:

- projects and briefs: `projects/<project>/`
- finished results: `output/<task-ID>/`
- verification evidence: `evidence/<task-ID>/`
- owner approvals: `approvals/`

**Jarvis Lead (`JARVIS`)** gives each task a unique ID and names one owner per task and per file. A hand-off describes the working scope. It never counts as approval for external actions.

```json
{
  "taskId": "demo-001",
  "owner": "nova",
  "project": "fictional-demo",
  "objective": "Draft a campaign",
  "acceptance": ["Three copy variants", "0 blockers in the text scanner"],
  "allowedContext": ["projects/fictional-demo/"],
  "budget": {"externalSpend": 0, "currency": "USD"},
  "status": "assigned",
  "artifact": null,
  "evidence": null,
  "nextAction": "Write the draft in output/demo-001/"
}
```

## Statuses and the closing gate

Allowed statuses in [TASKS.md](TASKS.md): `proposed`, `assigned`, `running`, `blocked`, `review`, `approved`, `done`, `cancelled` (`tools/task.py` shows them as labels in the board language).

1. A task **cannot** be marked `done` until:
   - `evidence/<ID>/receipt.json` has `"ok": true` (created by `py -3 tools/receipt.py <ID> --file ...`), and
   - the first line of `evidence/<ID>/verify.md` is `pass` (or `pass: <note>`).
2. Public or external actions need a separate record in `approvals/` naming the exact target and artifact version.
3. Every agent reports back to the lead with: task ID, status, the path in `output/<ID>/`, evidence in `evidence/<ID>/`, limits, and one next step.

## Routing

- Pick a working skill: `py -3 tools/route.py --stdin --json` (add `--client` for an existing client).
- Pick a specialist for a simple request: `py -3 tools/team_route.py "<short description>"`.
- For multi-step tasks the lead writes a dependency plan and checks it with `py -3 tools/task.py check`.
