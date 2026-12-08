---
name: web-sitemap-wireframe
description: "Plan a website's structure before design: sitemap, page goals, section order per page, user flows to the main action, and clickable low-fidelity HTML wireframes. Use after the brief and before visual design or coding."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Sitemap and wireframes

**Inputs:** the project brief, the content inventory (what text, photos and proof exist) and 2-3 competitor or reference sites.

## Steps
1. **Sitemap.** Write `output/<task-id>/sitemap.md` as an indented list. Keep the main menu to 5-7 items. Every page gets one goal and one primary call to action.
2. **User flows.** For the top 2 visitor intents, list the clicks from entry (Google, ad, social) to the primary action. More than 3 clicks: simplify.
3. **Section plan per page.** Order sections by the visitor's questions: what is it, is it for me, can I trust it, what does it cost or how does it work, what do I do now. Mark where each piece of proof sits.
4. **Wireframes.** Copy `references/wireframe-template.html` to `output/<task-id>/wireframes/<page>.html`. Grey boxes, real headings, no colours or photos. Link pages together so the owner can click through.
5. **Review.** Check each wireframe at 390 px width first (mobile), then desktop. Run `py -3 .agents/skills/design-anti-slop/scripts/shots.py <file.html> <folder>` for screenshots.

## Done when
- Every page in the sitemap has a goal, a section plan and a wireframe; the main flows take 3 clicks or fewer; the owner or client approved the structure.

## Never
- Start visual design or coding on pages whose structure nobody approved.
