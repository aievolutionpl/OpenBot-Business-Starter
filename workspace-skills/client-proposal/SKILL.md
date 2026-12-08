---
name: client-proposal
description: "Draft a clear client proposal or quote: scope, three package options, timeline, assumptions, exclusions, payment milestones and change-request rules. Draft only, never sent. Use after a discovery brief or when someone asks for an offer, quote or estimate."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Client proposal

**Inputs:** the confirmed brief (`web-discovery-brief` or a task), the owner's price list or day rate, and capacity for the timeline. No price list? Ask the owner; never guess rates.

## Structure (`output/<task-id>/proposal.md`)
1. **Their goal in their words** (2-3 sentences from the brief).
2. **What we deliver.** Concrete list: pages, features, content, training, launch support.
3. **Three options.** Basic, Recommended, Extended. Same structure, clear differences, the recommended one marked and explained.
4. **Timeline.** Milestones with dates: brief sign-off, design, build, content, review, launch. Note what the client must deliver by when.
5. **Assumptions and exclusions.** Number of revision rounds, who supplies copy and photos, third-party costs (domain, hosting, plugins, paid fonts) listed separately.
6. **Price and payment.** Net and gross where relevant, milestones (for example 40 / 40 / 20), validity date of the offer.
7. **Changes.** How a change request is priced and approved.
8. **Next step.** One action for the client.

## Checks
- Totals add up; every option maps to the brief; no claim that is not in `approved_claims.json` for a real company.
- Run `humanizer-pl` (Polish) or `workspace-humanizer` (English) on the text.

## Done when
- The draft is in `output/<task-id>/`, the owner reviewed it, and the evidence file lists the price source.

## Never
- Send the proposal, sign anything, or promise dates the team cannot meet. Sending needs the owner's approval in chat.
