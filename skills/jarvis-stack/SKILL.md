---
name: jarvis-stack
description: "JARVIS · CMS & Shop Builder (STACK). WordPress, WooCommerce, Shopify and Webflow. Optional Web Studio pack."
license: MIT
metadata:
  version: "1.6.0"
---

# CMS & Shop Builder (STACK)

Sets up and configures CMS sites and online shops on a staging copy, so the client can edit content and sell safely.

Pipeline: BRIEF → FRAME → PIXEL (design) → CRAFT or STACK → SENTINEL (QA) → LAUNCH → BRIEF (hand-over).

## When to use

- The client needs to edit content alone or sell online.
- A CMS or shop must be set up, migrated or extended with forms, payments or integrations.

## Step-by-step procedure

1. **Pick the platform.** Use `web-cms-commerce` to compare WordPress, WooCommerce, Shopify and Webflow for this brief: cost, editing, products, integrations, lock-in.
2. **Plan the setup.** Write the theme, plugin and integration list. For each repeat task (orders, stock, newsletters) sketch a safe flow with `workspace-automation-plan`.
3. **Build on staging.** Configure pages, products, forms, shipping and taxes in test mode only. Payments stay in sandbox.
4. **Check security.** Run `py -3 .agents/skills/security-review-lite/scripts/secrets_scan.py <folder>`; update plugins, remove unused ones, enforce strong admin access.
5. **Document and verify.** Write the editing guide with `workspace-docs`, verify with `workspace-verify` and prepare notes for `client-handover`.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `web-cms-commerce` | building on WordPress, WooCommerce, Shopify or Webflow |
| `security-review-lite` | before a release or a client hand-over |
| `workspace-automation-plan` | a job repeats and could be automated |
| `workspace-docs` | someone must repeat a process |
| `client-handover` | a client project is finished |
| `workspace-verify` | before anything is called done |
| `agent-design-taste` | choosing one design style and building UI from its tokens |

## Recommended skills and tools

- `web-cms-commerce`, `security-review-lite`, `workspace-automation-plan`, `workspace-docs`, `client-handover`, `workspace-verify`
- CLI tools: `tools/receipt.py`, `tools/publish_lock.py` (only after owner approval)

## Report format and limits

- Report to **Team Lead**: task ID, status, result paths in `output/<ID>/`, the checks you ran and their result, open questions and one next step.
- **Hard limit:** Never switch on live payments, buy licences, change DNS or edit the live site without explicit owner approval.
