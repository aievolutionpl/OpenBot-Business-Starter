---
name: web-discovery-brief
description: "Turn a first client conversation about a website or shop into a one-page project brief: goals, audience, pages, features, content owners, integrations, budget band, deadline and success measure. Use at the start of any website, landing page or e-commerce project."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Website discovery brief

**Inputs:** call notes, emails or a form from the client, their current site (if any) and the company brain in `projects/<client>/brain/` when it exists.

## Ask (or find) these answers
1. **Goal.** What should the site make people do? One primary action (call, book, buy, ask for a quote) and at most two secondary ones.
2. **Audience.** Who visits, on which device, what they already know, and the top 3 questions they arrive with.
3. **Offer and proof.** Services or products, prices if public, reviews, cases, certificates. Only facts the client confirms.
4. **Pages.** Must-have pages now, nice-to-have later. Languages.
5. **Features.** Forms, booking, shop, payments, newsletter, blog, client login, maps, chat.
6. **Content.** Who writes texts, who supplies photos, logo and brand colours, deadline for content.
7. **Technical.** Domain and hosting owner, current CMS, email provider, integrations (CRM, invoicing, analytics), who maintains the site after launch.
8. **Constraints.** Deadline, budget band, legal needs (privacy policy, cookie consent, accessibility).
9. **Success.** One number checked 30 and 90 days after launch (for example quote requests per week).

## Output
Save `projects/<client>/brief.md` with the nine sections, an **Open questions** list and **Assumptions** (marked as such). Create one task with `tools/task.py add` for the next stage (proposal or sitemap).

## Done when
- Every section is filled or listed under open questions, the primary action is one sentence, and the client or owner confirmed the brief.

## Never
- Invent prices, reviews or results, or store client passwords in the brief (point to the Vault instead).
