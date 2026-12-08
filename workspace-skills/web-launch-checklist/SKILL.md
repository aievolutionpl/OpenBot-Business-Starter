---
name: web-launch-checklist
description: "Get a website ready to go live: automatic pre-launch check of titles, descriptions, social previews, placeholders, robots and sitemap, plus the manual list for domain, SSL, redirects, forms, analytics consent and backups. Use before any site launch or relaunch."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Website launch checklist

**Inputs:** the final build folder, the domain, the old site's URLs (for a relaunch) and the owner's go-live approval.

## 1. Automatic check
Run `py -3 .agents/skills/web-launch-checklist/scripts/launch_check.py <site-folder>`. It must print `READY`. It catches missing titles and meta descriptions, leftover `noindex`, placeholder text (lorem ipsum, TODO, example.com), `http://` assets, missing Open Graph tags, favicon, `robots.txt`, `sitemap.xml` and a 404 page.

## 2. Quality gates (run the matching skills)
- `web-accessibility`: `a11y_check.py` PASS.
- `web-performance`: `perf_budget.py` PASS.
- `design-anti-slop`: 0 blockers and screenshots at 1440, 768 and 390 px.
- `humanizer-pl` or `workspace-humanizer` on all public copy.

## 3. Manual list (tick each in `evidence/<task-id>/launch.md`)
- [ ] Domain and DNS records ready; TTL lowered a day before a move.
- [ ] HTTPS works on the bare domain and `www`; one of them redirects to the other.
- [ ] Relaunch: every old URL has a 301 redirect to its new page (map in `output/<task-id>/redirects.csv`).
- [ ] Every form sends a test message to the right inbox, and spam protection is on.
- [ ] Privacy policy and cookie consent match what the site really tracks.
- [ ] Analytics and Search Console are prepared (connecting accounts needs the owner).
- [ ] Backups and an uptime check exist; the owner knows where.
- [ ] Contact details, prices and opening hours checked against the company brain.

## 4. Go-live
Going live, changing DNS or submitting a sitemap changes the outside world: get explicit owner approval in chat, then use `tools/publish_lock.py begin` and `finish`. After launch, re-run the automatic check against the live copy and note the time in the report.

## Done when
- `launch_check.py` prints READY, every manual item is ticked with evidence, and the owner approved go-live in chat.

## Never
- Launch with `noindex`, placeholder text or a broken form, or move DNS without the owner's approval.

## Further reading
- Front-End Checklist: https://github.com/thedaviddias/Front-End-Checklist
- Google Search Central, site moves with URL changes: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
