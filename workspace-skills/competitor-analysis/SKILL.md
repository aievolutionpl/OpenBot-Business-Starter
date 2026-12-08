---
name: competitor-analysis
description: "Compare 3-5 competitors on offer, price, positioning, proof, channels and website quality from dated public sources, then name the gaps worth taking. Use before positioning, a new website, a pricing change or a campaign."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Competitor analysis

**Inputs:** the company and its offer, the region or market, and competitor names if the owner has them.

## Steps
1. **Pick 3-5 competitors:** the ones customers really compare with (search the main service plus the city, maps listings, marketplaces). Note why each was chosen.
2. **Collect evidence** with a source URL and access date for every cell:
   | | Competitor A | B | C |
   | --- | --- | --- | --- |
   | Main promise (their words) | | | |
   | Offer and packages | | | |
   | Public prices | | | |
   | Proof (reviews count and rating, cases) | | | |
   | Channels (site, social, ads, marketplaces) | | | |
   | Website: speed, mobile, clarity of the main action | | | |
3. **Read reviews** (theirs and ours): top 3 praises and top 3 complaints per competitor. Complaints are opportunities.
4. **Find gaps:** what customers want that nobody says clearly, an under-served audience, a channel nobody uses well.
5. **Recommend** 3 moves, each with the evidence behind it and how to measure it.

## Output
`output/<task-id>/competitors.md` with the table, review themes, gaps and recommendations; sources in `evidence/<task-id>/sources.md`.

## Done when
- Every cell has a dated source or is marked "not found", and each recommendation points to evidence.

## Never
- Guess missing prices, copy competitor text or images, or present an assumption as a fact.
