---
name: security-review-lite
description: "Quick security review of a project or website: scan for committed secrets, check dependencies, headers, forms and admin access, and list fixes by risk. Report only. Use before a release, a hand-over to a client, or when code came from an unknown source."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Security review (lite)

**Inputs:** the project folder, the stack (static, WordPress, Node, Python, Shopify) and where it will run.

## Steps
1. **Secrets.** Run `py -3 .agents/skills/security-review-lite/scripts/secrets_scan.py <folder>`. Output is masked. Any real hit: tell the owner to rotate the key first; removing it from Git history needs their approval.
2. **Dependencies.** When present, run `npm audit --omit=dev`, `pip-audit` or the CMS update screen. List critical and high items with the fixed version.
3. **Transport and headers.** HTTPS only, HSTS, a Content-Security-Policy, `X-Content-Type-Options: nosniff`, `Referrer-Policy`. For a live URL, check the response headers in DevTools.
4. **Forms and input.** Server-side validation, CSRF protection, rate limiting or a captcha on public forms, no secrets in front-end code.
5. **Access.** Admin panels are not on default paths with default users; two-step login is on; each person has their own account; old accounts are removed (a list for the owner, never changed by you).
6. **Write** `evidence/<task-id>/security.md` as `area | finding | risk (high/medium/low) | fix | owner`, and what was out of scope.

## Done when
- `secrets_scan.py` prints `CLEAN`, or every finding has an owner decision recorded.
- No high-risk item is open without the owner knowing.

## Never
- Test systems you do not own or were not asked to test, run attacks, or paste a found secret into chat or a report.

## Further reading
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- Mozilla HTTP Observatory: https://developer.mozilla.org/en-US/observatory
