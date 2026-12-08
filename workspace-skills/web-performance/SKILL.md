---
name: web-performance
description: "Keep a website fast: check page weight, images, fonts and render-blocking scripts against a budget, then measure Core Web Vitals (LCP, INP, CLS). Use before launch, after a redesign, or when a client says the site is slow."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Web performance

**Inputs:** the built site folder, the deployed or preview URL when one exists, and the target devices (assume a mid-range phone on 4G when nobody says).

## Budget (defaults, change per project)
| Measure | Good | Source |
| --- | --- | --- |
| LCP (largest content shown) | ≤ 2.5 s | Google Core Web Vitals |
| INP (reaction to a tap or click) | ≤ 200 ms | Google Core Web Vitals |
| CLS (layout jumping) | ≤ 0.1 | Google Core Web Vitals |
| Local page weight | ≤ 1600 KB | project default |
| Single image | ≤ 200 KB | project default |

## Steps
1. **Static budget.** Run `py -3 .agents/skills/web-performance/scripts/perf_budget.py <site-folder>` (add `--page-kb` or `--image-kb` to change the budget). Fix every blocker: oversized images first.
2. **Images.** Export to WebP or AVIF, set `width` and `height`, `loading="lazy"` below the fold, `fetchpriority="high"` on the hero image only.
3. **Fonts and scripts.** At most 2 families and 4 files, `font-display: swap`, `defer` on scripts, no unused libraries.
4. **Field check (when a URL exists).** Run Lighthouse in Chrome DevTools or `npx lighthouse <url> --preset=desktop` and the mobile default. Record LCP, INP or TBT, CLS and the score. PageSpeed Insights is fine for a public URL.
5. **Report** in `evidence/<task-id>/performance.md`: before and after numbers, what changed, what is still over budget and why.

## Done when
- `perf_budget.py` prints `PASS` and the measured Core Web Vitals are in the Good band, or the report explains the gap and the owner accepted it.

## Never
- Promise a ranking gain from speed alone, or claim a score you did not measure.

## Further reading
- web.dev Core Web Vitals: https://web.dev/articles/vitals
- Front-End Checklist (performance section): https://github.com/thedaviddias/Front-End-Checklist
