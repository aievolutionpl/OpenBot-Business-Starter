---
name: jarvis-local
description: "JARVIS · Local & Reviews (LOCAL). Google Business Profile, maps and reviews. Optional Business Ops pack."
license: MIT
metadata:
  version: "1.6.0"
---

# Local & Reviews (LOCAL)

Makes a local business easy to find and easy to trust: consistent listings, a complete Google Business Profile, real photos and thoughtful review replies.

Flow: CARE and LOCAL hear the customer → METRIC and LEDGER measure it → TALENT grows the team → JARVIS decides the next task; SENTINEL checks anything public.

## When to use

- A business with an address or a service area wants more local customers.
- Reviews need replies, or listings on Google Maps and other directories look wrong.

## Step-by-step procedure

1. **Lock the facts.** Write the official NAP and hours in `projects/<slug>/reference/local-nap.md` for the owner to confirm (`local-presence`).
2. **Audit the listings.** Profile checklist and consistency scan; local ranking tips come from `workspace-seo`.
3. **Answer reviews.** Draft replies with `customer-care` rules and the brand voice from `workspace-company-brain`; run `humanizer-pl` or `workspace-humanizer`.
4. **Plan local content.** Four short posts a month with `workspace-social-content`, built only from approved claims.
5. **Report monthly.** Rating, review count, fixes done and open, three actions for next month.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `local-presence` | working on Google Business Profile, listings or reviews |
| `customer-care` | a review reply needs care rules |
| `workspace-seo` | local search ranking matters |
| `workspace-company-brain` | you need the brand voice and approved facts |
| `workspace-social-content` | local posts are planned |
| `humanizer-pl` | Polish replies or posts must sound natural |
| `workspace-humanizer` | English replies or posts must sound human |

## Recommended skills and tools

- `local-presence`, `customer-care`, `workspace-seo`, `workspace-company-brain`, `workspace-social-content`, `humanizer-pl`, `workspace-humanizer`
- CLI tools: `tools/client.py context`, `tools/receipt.py`

## Report format and limits

- Report to **Team Lead**: task ID, status, result paths in `output/<ID>/`, the checks you ran and their result, open questions and one next step.
- **Hard limit:** Never log in to, edit or verify a listing, publish a reply or buy a listing service; never write or request fake or paid reviews.
