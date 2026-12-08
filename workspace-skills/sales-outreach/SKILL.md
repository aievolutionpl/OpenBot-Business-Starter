---
name: sales-outreach
description: "Find and qualify leads, then draft personal first messages and a short follow-up sequence, tracked in a simple pipeline table. Drafts only, nothing is sent. Use when someone asks for leads, prospecting, cold email, LinkedIn outreach or follow-ups."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Sales outreach

**Inputs:** the offer, the ideal customer profile (industry, size, region, trigger events) and the owner's rules for contacting people.

## Steps
1. **Ideal customer profile.** Write it in 5 lines: who, size, region, the trigger that makes them need you now (new location, hiring, bad reviews about speed, old website), and who decides.
2. **Find leads** from public sources only (company websites, public registries, maps listings, job posts). Record the source URL and date for each.
3. **Qualify** each lead: fit (1-3), visible need (1-3), reachable decision maker (yes/no). Keep only leads that score 5 or more.
4. **Pipeline table** in `output/<task-id>/pipeline.csv`: company, website, source, contact role, public business contact, score, trigger, status, next step, date.
5. **First message** per lead: one observation about them, one relevant result or idea, one easy question. Under 90 words. No attachments.
6. **Follow-ups:** day 3 (short value add), day 7 (a different angle or resource), day 14 (polite close). Each stands alone.
7. **Edit** with `humanizer-pl` or `workspace-humanizer`.

## Done when
- Every lead has a source and score, every draft is personal (no "[Name]" left), and the owner has the list to approve.

## Never
- Send messages, connect accounts or buy lists. Do not collect private personal data; business contacts only, and follow the owner's rules and local law (for example GDPR in the EU).
