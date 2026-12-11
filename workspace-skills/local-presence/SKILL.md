---
name: local-presence
description: "Strengthen a local business online: Google Business Profile checklist, consistent name, address and phone across listings, categories, services, photos plan, local posts, review requests and calm review replies, plus a monthly local report. Drafts and checklists only. Use for shops, restaurants, salons, clinics, services with an address or a service area, and anything about Google Maps or reviews. Polish triggers: Profil Firmy w Google, wizytówka, Mapy Google, opinie, odpowiedzi na opinie, gwiazdki, firma lokalna."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Local presence

**Inputs:** the company brain (`py -3 tools/client.py context <slug> --role local`), the owner's official name, address, phone, opening hours and service area, and read access or screenshots of the current listings and recent reviews.

## Steps
1. **One source of truth.** Write the official NAP (name, address, phone), hours, website and main category in `projects/<slug>/reference/local-nap.md`. The owner confirms it; every listing is checked against it.
2. **Profile checklist** (Google Business Profile first, then Apple Maps, Bing, Facebook and local directories): primary and secondary categories, services or menu, description with the real offer, attributes, hours including holidays, at least 10 real photos (outside, inside, team, products), booking or order link. Mark each item done, missing or wrong.
3. **Consistency scan.** List every listing found with its NAP. Flag mismatches (old phone, old address, wrong hours). The owner or the account holder fixes them.
4. **Reviews.** Draft a review request (short, a direct link, no incentives) and replies to recent reviews: thank, mention something specific, for a complaint apologise for the experience, state the fix and move details offline. Never argue, never reveal customer details. Run `humanizer-pl` or `workspace-humanizer`.
5. **Local content.** Four short profile posts per month (offer, event, behind the scenes, seasonal) built from the brain and approved claims only.
6. **Monthly report** in `output/<ID>/local-report.md`: rating and review count, new reviews answered, listing fixes done and open, three actions for next month.

## Rules
- Real photos and real offers only; no stock images posing as the business, no fake reviews, no review gating, no paid or incentivised reviews.
- Public replies are drafts until the owner approves each one.

## Done when
- The NAP reference is confirmed, the checklist shows every gap with an owner, review replies and posts are drafted, and the monthly report is saved.

## Never
- Log in to, edit or verify a listing, post a reply, report a review or buy any listing service without explicit owner approval for that action.
