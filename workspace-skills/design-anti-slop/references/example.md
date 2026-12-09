# Example (fictional bakery, order page)

## The "slop" version (`test-slop.html`)

Centred hero, a "NEW · AI · 2026" label, a violet-to-purple gradient on the headline "Discover the future of work", a "Get started →" button, three identical cards with emoji and lorem ipsum, the Inter font, a #0B0B0B background.

`design_slop_check.py`: 5 blockers (template no. 1, slogan, lorem, no charset, no viewport), 12 warnings.

## The plan before the fix

- Goal: a neighbour orders tomorrow's bread from a phone in 20 seconds.
- Palette: paper #EEF1EC, ink #1D2B24, sourdough green #2F7D4F (accent, button only), white on the button.
- Type: Fraunces (a serif with character) for headline and body, nothing else.
- Layout: A (asymmetric split), one column on phones.
- Rules: time and price sit in the headline; one button; no decoration.

## The fixed version (`test-clean.html`)

`design_slop_check.py`: 0 blockers, 0 warnings.
`shots.py`: three screenshots, no horizontal scroll; it reports the missing `bread.jpg` (on purpose in this example; in a real project that is a blocker to fix).

The first "clean" version had two faults that only the screenshots showed: garbled accented letters and a layout that did not collapse on phones. That is why screenshots are mandatory.
