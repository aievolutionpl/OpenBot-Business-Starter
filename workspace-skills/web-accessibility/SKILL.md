---
name: web-accessibility
description: "Audit a website or HTML screen against WCAG 2.2 AA with a static checker plus a keyboard and screen-reader pass, then list fixes by severity. Use before handing over any page, form or landing page, or when a client asks about accessibility."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Web accessibility (WCAG 2.2 AA)

**Inputs:** the built HTML (folder or file) or a local preview URL, the target audience and any legal requirement the owner named (for example the European Accessibility Act for shops and services).

## Steps
1. **Static check.** Run `py -3 .agents/skills/web-accessibility/scripts/a11y_check.py <site-folder>`. It flags missing `lang`, missing `alt`, unlabeled inputs, buttons and links without a name, blocked zoom, heading jumps, duplicate ids and positive `tabindex`. Blockers must reach 0.
2. **Keyboard pass.** Tab through every page: focus is always visible, order follows the layout, menus and dialogs open and close with Enter, Space and Escape, nothing traps focus.
3. **Contrast and size.** Body text at least 4.5:1, large text and UI parts at least 3:1. Tap targets at least 24 x 24 px (WCAG 2.2, 2.5.8).
4. **Content.** Link text says where it goes; errors in forms say what is wrong and how to fix it; video has captions; animation respects `prefers-reduced-motion`.
5. **Screen reader spot check.** One page with NVDA (Windows) or VoiceOver (macOS): page title, landmarks (`header`, `nav`, `main`, `footer`) and form labels are read correctly.
6. **Write the report** to `evidence/<task-id>/a11y.md`: checker output, manual findings as `page | WCAG criterion | problem | fix | severity`, and what was not tested.

## Done when
- `a11y_check.py` prints `PASS` (0 blockers) and every manual blocker has a fix or an owner decision.
- The report states the scope honestly. Never write "fully WCAG compliant" without a full manual audit by a qualified person.

## Never
- Add an accessibility overlay widget as a fix. Fix the HTML instead.

## Further reading
- W3C WCAG 2.2 quick reference: https://www.w3.org/WAI/WCAG22/quickref/
- The A11Y Project checklist: https://www.a11yproject.com/checklist/
