---
name: client-handover
description: "Hand a finished website, shop or system over to the client: what was delivered, where it lives, who owns which account, how to edit it, backups, warranty and the maintenance option. Use at the end of a client project or when a client asks how to run what they got."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Client handover

**Inputs:** the task's `output/` and `evidence/` folders, the launch report, the editor guide and the signed-off proposal.

## Handover pack (`output/<task-id>/handover/`)
1. **`README.md` summary:** what was delivered against the proposal, live URL, launch date, open items with owners.
2. **Accounts table:** service | purpose | account owner (always the client) | who has access | where the login is kept (the client's password manager or the OpenBot Vault, never in the file).
3. **How to:** edit a page, add a post or product, change opening hours, read form messages. Link the editor guide.
4. **Safety:** backup schedule and how to restore, update routine, who to call if the site is down.
5. **Warranty and support:** what is fixed for free and until when, and the paid maintenance option from the proposal.
6. **Results check:** the success measure from the brief and the date to review it (30 and 90 days).

## Steps
1. Verify every claim in the pack against `evidence/` (`workspace-verify`).
2. Make sure the client owns the domain, hosting and analytics accounts; list any that are still in the studio's name as a blocker.
3. Run `humanizer-pl` or `workspace-humanizer` on the text.
4. Schedule the 30-day check as a task with `tools/task.py add`.

## Done when
- The pack exists, every account has the client as owner or a listed blocker, and the owner approved sending it.

## Never
- Put passwords, API keys or recovery codes in the pack, or send it without the owner's approval.
