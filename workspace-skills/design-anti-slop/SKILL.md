---
name: design-anti-slop
description: "Design pages, screens, banners and graphics that do not look like an AI template. An 8-step process, a blocker list, a code scanner (design_slop_check.py) and screenshots at 1440/768/390 (shots.py). Use before handing off any page, landing page, app screen, carousel or ad."
license: MIT (process and scripts) + Apache-2.0 (parts of the pattern list, see LICENSE)
metadata:
  version: "1.0.0"
  based_on: "aievolutionpl/agent-design-taste @1ca7019 (MIT), anthropics/skills frontend-design @c82f95b (Apache-2.0)"
---

# Design without "AI slop"

Slop is a design that looks like hundreds of others from the same model: a centred headline, three identical cards, a purple gradient, an arrow in the button. Nobody remembers it and nobody takes it for a real brand.

Order of priority when things clash: **brand > accessibility > product goal > style > tokens > your taste**.

## Process (8 steps)

1. **Understand.** Who looks at it, on what (phone or monitor), and what they should do next. Load the brand card (`workspace-company-brain`) if there is one. No brand means you write down your assumptions.
2. **Plan on paper before any code or prompt:**
   - a palette of 4–6 hex colours, each with a role (background, text, accent, error state),
   - type roles: headline, body, small print; typefaces chosen for the brand's character, not out of habit,
   - an ASCII layout sketch (see [references/blockers.md](references/blockers.md), "layout rotation"),
   - 2–3 design rules, one sentence each ("numbers are the largest thing on the page").
3. **Review the plan against the brief.** Does it answer the goal from step 1? Is it template no. 1? Fix the plan before you build.
4. **Spend your boldness in one place.** One strong element (a huge number, an unusual photo, a colour, a layout). Keep the rest calm.
5. **Build.** Tokens as CSS variables. Real copy, no lorem ipsum. Run the copy through the text scanner (`humanizer-pl` for Polish, `workspace-humanizer` for English).
6. **Scan the code.** `py -3 .agents/skills/design-anti-slop/scripts/design_slop_check.py <file or folder>`. Blockers = 0.
7. **Screenshots.** `py -3 .agents/skills/design-anti-slop/scripts/shots.py <file.html or URL> <folder>`. Look at all three PNGs. The script reports horizontal scroll and missing images. **Never write "visually checked" without screenshots.**
8. **Score and fix.** Fill in the score table from [references/blockers.md](references/blockers.md). Hand-off threshold: 75/100 and 0 blockers. Below it, fix and go back to step 6.

## Generated graphics (ads, thumbnails, posts)

- The Designer generates images through `Image GPT` / `Image Gemini` (or another available provider); paid generation only after a quote and the user's approval.
- In the prompt describe the layout, hex colours, space for text and what must not appear ("no neon purple, no floating cubes, no abstract waves").
- Add on-image text separately (HTML/SVG/editor) when the model breaks letters. Always check accented characters at full zoom.
- Score the finished image with `workspace-visual-qa` plus the blockers in the "Generated images" section of [references/blockers.md](references/blockers.md).

## What you deliver

- the plan (palette, type, sketch, rules),
- the file or graphic,
- the `design_slop_check.py` result and three screenshots (for pages),
- the score table with the total and a list of warnings you kept on purpose.

## What you never do

- Publish or deploy without approval.
- Copy someone else's page or brand 1:1.
- Hand off a design with placeholders unless it clearly marks what is missing.

Example: [references/example.md](references/example.md). Test files: `references/test-slop.html` (bad), `references/test-clean.html` (good).
