---
name: conversion-copy
description: "Write landing page and website copy that leads to one action: headline, subhead, benefits, proof, objections, offer, calls to action and microcopy, built only from approved facts. Use for landing pages, home and service pages, product pages and ad landing pages."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Conversion copy

**Inputs:** the brief (audience, primary action), the section plan or wireframe, and `projects/<client>/brain/output/approved_claims.json` for a real company. No brain yet: run `workspace-company-brain` first.

## Steps
1. **Message in one line.** "We help [who] get [outcome] without [main pain]." Agree it before writing pages.
2. **Hero.** Headline states the outcome (max ~10 words). Subhead says how and for whom. One button with a verb ("Book a free call", not "Submit").
3. **Body sections** in the order of the section plan: problem in the reader's words, solution, 3 benefits (each with a concrete detail), proof, how it works in 3 steps, offer and price or "from" price if public, FAQ with the top 5 objections, final call to action.
4. **Microcopy.** Form labels, error messages, button text, thank-you page with the next step.
5. **Variants.** Write 3 headline options and 2 call-to-action options for testing.
6. **Edit.** Read aloud; cut adjectives without proof; run `humanizer-pl` (Polish) or `workspace-humanizer` (English); `slop_check.py` with 0 blockers.

## Output
`output/<task-id>/copy-deck.md`: section by section, each claim marked with its source in `approved_claims.json` or as "needs confirmation".

## Done when
- Every factual claim has a source, the primary action appears at least at the top and the bottom, and the text passes the humanizer check.

## Never
- Invent numbers, reviews, awards, guarantees or urgency ("only 2 left") that are not true.
