---
name: brand-kit
description: "Build a small, usable brand kit: logo files and clear-space rules, colour tokens with contrast checked, type scale, tone of voice, image style and ready templates, saved as files every agent can reuse. Use for a new brand, a messy brand or before a website or campaign."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Brand kit

**Inputs:** existing logo files, colours and fonts (even if inconsistent), 3-5 examples of materials the client likes, and the company brain when it exists.

## Steps
1. **Collect** everything the brand already uses; list conflicts (three different blues, two logos).
2. **Logo.** Primary, horizontal and icon versions; SVG plus PNG on light and dark; minimum size and clear space. Never redraw a client's logo without approval.
3. **Colour tokens.** 1 primary, 1 accent, neutrals and status colours as hex values. Check text pairs for contrast (4.5:1 body, 3:1 large) and note the passing pairs.
4. **Type.** At most 2 families with a licence that allows web use; a scale (for example 14 / 16 / 20 / 28 / 40 px) and line heights.
5. **Voice.** 3 words that describe the tone, words to use and to avoid, one example sentence before and after.
6. **Images.** Photo and illustration style, what to avoid, prompt notes for the image tools.
7. **Templates.** Social post, story, slide and email signature in the brand, checked with `design-anti-slop`.

## Output
- `projects/<client>/reference/brand/brand.md` (the guide) and `brand-tokens.json` (`colors`, `fonts`, `scale`, `radius`).
- Logo and template files in `projects/<client>/reference/brand/`.

## Done when
- Tokens pass the contrast checks, every file opens, and the owner approved the kit.

## Never
- Use fonts or images without a licence that covers the use, or present the kit as a trademark registration.
