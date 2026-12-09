# Blockers, warnings, layout rotation and scoring

## Blockers (the design does not ship while any remain)

| Blocker | How to spot it | Do this instead |
|---|---|---|
| Template no. 1 | centred hero → three identical cards → CTA → footer | one of the layouts from the rotation below |
| Placeholder text | lorem ipsum, "Your headline here", images from placehold.co | real content or an explicit marker [MISSING: product photo] |
| Auto-pilot slogans | "Discover the future", "Unlock", "Elevate", "Take it to the next level" | what the product does, for whom, for how much |
| Broken accented characters | garbled letters instead of ą, é, ü (no `meta charset`) | `<meta charset="utf-8">` and a check on the screenshot |
| No mobile version | no `meta viewport`, horizontal scroll at 390 px | viewport, a one-column layout, a `shots.py` test |
| Unreadable text | contrast below 4.5:1 for body text | darker text or a lighter background |
| Checked "by eye" | no screenshots, but the report says "looks good" | `shots.py`, all three PNGs reviewed |

## Warnings (each can be fine alone; several together are slop)

**Colour**
- Tailwind's default violet/indigo (#6366f1, #8b5cf6, #7c3aed)
- cream #F4F1EA + serif + terracotta #D97757
- near-black #0B0B0B with an acid-green accent
- gradient text, gradient "glows" in the background

**Template decoration**
- a letter-spaced UPPERCASE label above every headline
- labels like "A · B · C" and "WORD — fragment"
- an arrow → in every button
- 01/02/03 numbering when they are not steps
- one headline word picked out in colour
- monospace labels for no reason
- emoji as icons

**Cards and depth**
- identical rounded cards with an rgba(0,0,0,.1) shadow
- glass cards (backdrop-blur) unrelated to the brand
- three shadow levels on one page

**Motion**
- fade-slide-up on every section
- animations that explain nothing

**Interface copy**
- buttons like "Get started" or "Learn more" instead of "Order bread for tomorrow"
- errors that apologise instead of saying what to do
- Every Word Capitalised in headlines
- lines of text longer than about 80 characters

## Generated images (ads, thumbnails)

| Blocker | Do this instead |
|---|---|
| distorted letters, wrong accented characters | text added separately in an editor |
| hands, faces or products with anatomy or shape errors | a new generation or a different crop |
| a brand logo invented by the model | the real logo from the client's file |
| neon waves, floating 3D shapes, a "digital brain" background | a photo of the product, people or place, or a simple brand graphic |
| the graphic promises something the offer does not include | approved claims only |

## Layout rotation (pick a different one from your last project)

```
A. Asymmetric split          B. Big number                C. List with image
+------------+------+       +----------------------+     +------+---------------+
| Headline   | photo|       |   £4                 |     | photo| 1. step       |
| copy       |      |       |   bread for tomorrow |     |      | 2. step       |
| [button]   |      |       |   [button]           |     |      | 3. step       |
+------------+------+       +----------------------+     +------+---------------+

D. Newspaper / magazine      E. Comparison (table)        F. Full-screen photo
+-----+-----+-----+         +--------+-------+------+    +----------------------+
| big title       |         |        | Us    | Them |    |  photo               |
+-----+-----------+         | price  | ✓     | —    |    |      text at bottom  |
| col | col | col |         | delivery| ✓    | ✓    |    |      [button]        |
+-----+-----+-----+         +--------+-------+------+    +----------------------+
```

## Score table (0–10 per item; total × 10 / 10 criteria = %)

| Criterion | Question |
|---|---|
| Goal | Is it clear within 5 seconds what this is and what to do? |
| Brand | Could you guess whose page it is without the logo? |
| Hierarchy | Does the eye know where to look first, next and last? |
| Typography | Do the typefaces and sizes have a reason? |
| Colour | Does the palette come from the brand, with ≤ 6 colours? |
| Layout | Is it not template no. 1? |
| Copy | Did the text pass the text scanner (0 blockers)? |
| Mobile | Is it readable at 390 px with no horizontal scroll? |
| Accessibility | Contrast, alt text on images, visible focus? |
| Detail | Spacing, alignment, button states, no typos? |

Threshold: **75%** and **0 blockers**.
