# Project memory

**New chat, same project.** Keep enough evidence for the next agent to resume; don't preserve a transcript for its own sake. This is project memory, not your agent's profile memory or private user preferences.

## Put each item in one place

| Where | Keep | Do not keep |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Current outcome, blocker, exact next action and links | The full task board or session transcript |
| `TASKS.md` | Task ID, owner, status, next action and evidence link | Speculation presented as a completed task |
| `memory/facts/<slug>.md` | One stable verified statement with source, date and scope (`tools/fact.py add`) | Several facts in one file, temporary observations or personal preferences |
| `memory/FACTS.md` | A generated one-line index of those files, plus pointer lines to company brains | The facts themselves |
| `projects/<client>/client.json`, `CLIENT.md` | Client state and card kept by `tools/client.py`: stage, readiness score, audit task, next actions | Facts (those live in the brain) |
| `projects/<client>/brain/` | Client facts with status and sources, approved public claims, brand tokens (see `workspace-company-brain`) | A second copy in `memory/facts/`; keep only a pointer line in `memory/FACTS.md` |
| `projects/<id>/CONTEXT.md` | The project's contract: exact inputs (this run vs every run), Do NOT load, process, outputs, check | Facts, drafts or history; it routes, references hold the detail |
| `projects/<id>/reference/` | Stable material reused every run: voice, rules, brand, schemas | Run-specific drafts (those go to `output/<task-id>/`) |
| `memory/DECISIONS.md` | Who decided, why, date, alternatives, revisit trigger | Conclusions without authority or source |
| `memory/ACTIVITY.json` | Selected outcomes and evidence for local reports | Raw chat, account details or wholesale logs |
| `evidence/<task-id>/` | `verify.md` (is it right) and `receipt.json` from `tools/receipt.py` (is it really there): public-safe checks, command, outcome and artifact references | Secrets, account exports or private materials unless specifically approved and isolated |
| `learning/` | Suggested procedure changes, pending human review | Automatically applied profile or skill updates |

## Resume → finish → preserve

1. Read `ACTIVE_CONTEXT.md`, then the named task. Open just the linked facts, decisions and evidence. “Unknown” is valid when sources disagree.
2. Work inside the task scope. Verify the result and record the actual check. If a source conflicts with memory, keep the change pending until the owner resolves it; never rewrite a decision silently.
3. Update the board once. Give the next session one explicit next action. Promote stable facts and approved decisions only, and link evidence rather than pasting it.
4. Record a review-worthy event in `memory/ACTIVITY.json`. Use [the local reports](GUIDE.md) to summarize it; treat Dreaming as a proposal and approve changes separately.

**Example:** another agent takes over a fictional event. `ACTIVE_CONTEXT.md` points to `EVENT-3` and the action "check step-free access to the entrance". The board keeps the status and owner. `FACTS.md` gives the address with a confirmed source, and `DECISIONS.md` explains why the venue changed. The agent does not need to see the earlier conversation.

See the [handoff template](templates/handoff.md) and the [skill map](SKILL_MAP.md). Do not upload another project’s memory to a model or remote tool. Git ignore rules do not restrict an agent’s filesystem access.
