---
name: inbox-triage
description: "Sort an inbox and calendar into act now, reply, delegate, read later and archive; draft replies, prepare meeting notes and a realistic day plan. Drafts only: nothing is sent, accepted or deleted. Use when someone asks to go through email, plan the day or prepare for meetings."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Inbox and calendar triage

**Inputs:** access the owner granted (mail and calendar tools or the browser), the time window (for example the last 24 hours) and the owner's priorities for the week.

## Steps
1. **Sort** each new message into one bucket:
   | Bucket | Rule |
   | --- | --- |
   | Act now | deadline today, a client waiting, money or legal |
   | Reply | needs an answer from the owner, not urgent |
   | Delegate | belongs to a teammate's role (name the role) |
   | Read later | newsletters, reports, FYI |
   | Archive candidate | no action, no value (the owner decides) |
2. **Draft replies** for "Act now" and "Reply": short, in the sender's language, every fact checked against the thread. Mark anything the owner must decide.
3. **Calendar.** List today's and tomorrow's meetings with a 3-line prep note each: goal, what to bring, the one decision needed. Flag clashes and missing links.
4. **Day plan.** Fixed meetings first, then at most 3 focus blocks for the top priorities, buffer time between.
5. **Summary** to `reports/` or chat: counts per bucket, the 3 most important items, drafts waiting for approval.

## Done when
- Every message in the window is in a bucket, drafts are ready for approval, and the day plan fits the real calendar.

## Never
- Send, accept, decline, delete, forward or unsubscribe without explicit approval for that action. Never copy message contents into shared files beyond what the task needs.
