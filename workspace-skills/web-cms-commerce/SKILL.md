---
name: web-cms-commerce
description: "Set up or fix a site on a CMS or shop platform (WordPress, WooCommerce, Shopify, Webflow) safely: staging first, minimal plugins, roles, product import, payments and shipping prepared for owner approval, backups and an editor guide. Use for CMS builds, shop setup, migrations and plugin problems."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# CMS and online shop

**Inputs:** the brief, the platform choice (or a request to recommend one), access granted by the owner through the Vault, and the product or content list.

## Choosing a platform (when asked)
| Need | Usually fits |
| --- | --- |
| Content site the client edits often, many plugins | WordPress |
| Shop up to a few thousand products, full control | WooCommerce |
| Shop where the client wants hosting, payments and updates handled | Shopify |
| Design-led marketing site, small team | Webflow or a static site |
Write the recommendation with 2 reasons and the running costs.

## Steps
1. **Staging first.** Work on a copy or a staging site. Never edit a live shop directly.
2. **Plugins and apps.** Install the smallest set that does the job; for each one record name, purpose, price and who updates it in `output/<task-id>/stack.md`.
3. **Users and roles.** Each person gets their own account with the lowest role that works. Two-step login for admins.
4. **Content and products.** Import with a CSV (columns: name, SKU, price, stock, category, description, image file, weight). Check 5 random products by hand after import.
5. **Payments, shipping, tax.** Prepare the settings and a summary; switching on real payments, connecting a bank or changing tax settings needs the owner's explicit approval.
6. **Legal pages.** Privacy policy, terms, returns (shops), cookie consent that matches real tracking. Drafts only; the owner or their lawyer approves.
7. **Backups and updates.** Automatic daily backups stored off the server; a restore tested once; an update routine in `workflows/`.
8. **Editor guide.** Short `output/<task-id>/editor-guide.md` with screenshots: edit a page, add a product, read orders.

## Done when
- Staging passes `web-launch-checklist`, a test order or form works end to end in test mode, backups restore, and the editor guide exists.

## Never
- Store passwords in files, enable live payments, delete products or customer data, or change DNS without explicit owner approval.
