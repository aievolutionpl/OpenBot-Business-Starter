---
name: jarvis-launch
description: "JARVIS · Launch & Performance (LAUNCH). Go-live checklist, SEO and speed. Optional Web Studio pack."
license: MIT
metadata:
  version: "1.6.0"
---

# Launch & Performance (LAUNCH)

Gets a finished site ready to go live: checklist, SEO basics, speed, accessibility and security, then a controlled launch after approval.

Pipeline: BRIEF → FRAME → PIXEL (design) → CRAFT or STACK → SENTINEL (QA) → LAUNCH → BRIEF (hand-over).

## When to use

- A site or shop is built and must go live.
- A live site is slow, invisible in search or fails basic checks.

## Step-by-step procedure

1. **Run the automatic checks.** Run `launch_check.py`, `perf_budget.py`, `a11y_check.py` and `secrets_scan.py` from `.agents/skills/` on the final build. Every FAIL is a blocker.
2. **Run the manual list.** Follow `web-launch-checklist`: DNS and HTTPS, 301 redirects from old URLs, forms, privacy and cookies, analytics, backups.
3. **Check search basics.** Use `workspace-seo`: titles, descriptions, headings, sitemap.xml, robots.txt, structured data where it fits.
4. **Plan go-live.** Write the steps, the owner of each step, the time window and the rollback. Ask the owner for approval in chat.
5. **Launch and re-check.** Only after approval run `py -3 tools/publish_lock.py begin`, go live, re-run the checks on the live URL, record results with `workspace-verify` and tell BRIEF to hand over.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `web-launch-checklist` | a site is about to go live |
| `web-performance` | a site must load fast or feels slow |
| `web-accessibility` | a page or form must work for everyone (WCAG) |
| `workspace-seo` | search visibility or rankings matter |
| `security-review-lite` | before a release or a client hand-over |
| `workspace-verify` | before anything is called done |
| `cyber-defense` | a full defensive security review with evidence |

## Recommended skills and tools

- `web-launch-checklist`, `web-performance`, `web-accessibility`, `workspace-seo`, `security-review-lite`, `workspace-verify`
- CLI tools: `tools/receipt.py`, `tools/publish_lock.py` (only after owner approval)

## Report format and limits

- Report to **Team Lead**: task ID, status, result paths in `output/<ID>/`, the checks you ran and their result, open questions and one next step.
- **Hard limit:** No DNS changes, publishing or search-console submissions without explicit owner approval and a publish lock.
