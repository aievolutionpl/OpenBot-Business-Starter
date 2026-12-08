"""Pre-launch check for a built static website folder.

Usage: py -3 launch_check.py <site-folder> [--json]
Exit code 0 = ready (no blockers), 1 = blockers found, 2 = usage error.

Checks every HTML page for title, meta description, canonical, Open Graph,
favicon, leftover noindex, placeholder text (lorem ipsum, TODO, example.com),
insecure http:// assets, and the site for robots.txt, sitemap.xml and a 404 page.
DNS, SSL, redirects, forms, analytics consent and backups stay on the manual list
in SKILL.md because a folder cannot prove them.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PLACEHOLDERS = re.compile(r"lorem ipsum|\bTODO\b|\bFIXME\b|example\.com|your company|twoja firma|xxx-xxx|\[insert", re.I)


class Head(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.in_title = False
        self.meta = {}
        self.links = {}
        self.insecure = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link":
            for rel in a.get("rel", "").lower().split():
                self.links[rel] = a.get("href", "")
        for attr in ("src", "href"):
            value = a.get(attr, "")
            if value.startswith("http://") and tag in ("img", "script", "link", "iframe", "source"):
                self.insecure.append(value)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def check_page(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    h = Head()
    h.feed(text)
    out = []

    def add(level, msg):
        out.append({"level": level, "message": msg})

    title = h.title.strip()
    if not title:
        add("blocker", "missing <title>")
    elif not 10 <= len(title) <= 60:
        add("warning", f"title is {len(title)} characters (aim for 10-60)")
    desc = h.meta.get("description", "").strip()
    if not desc:
        add("blocker", "missing meta description")
    elif not 50 <= len(desc) <= 160:
        add("warning", f"meta description is {len(desc)} characters (aim for 50-160)")
    if "noindex" in h.meta.get("robots", "").lower():
        add("blocker", "page still has robots noindex")
    if "canonical" not in h.links:
        add("warning", "no canonical link")
    for og in ("og:title", "og:description", "og:image"):
        if og not in h.meta:
            add("warning", f"missing {og} (link previews)")
    if not any(r in h.links for r in ("icon", "shortcut")):
        add("warning", "no favicon link")
    if "viewport" not in h.meta:
        add("blocker", "no viewport meta (mobile layout)")
    for url in h.insecure:
        add("blocker", f"insecure http:// asset {url}")
    visible = re.sub(r"<script.*?</script>|<style.*?</style>", "", text, flags=re.S | re.I)
    for match in sorted(set(m.group(0) for m in PLACEHOLDERS.finditer(visible))):
        add("blocker", f"placeholder text left: \"{match}\"")
    return out


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args or not Path(args[0]).is_dir():
        print(__doc__)
        return 2
    root = Path(args[0])
    pages = [p for p in sorted(root.rglob("*.html")) if "node_modules" not in p.parts]
    report = {}
    for p in pages:
        items = check_page(p)
        if p.name == "404.html":
            # The error page is never indexed: SEO tags are optional there, only placeholders still block.
            items = [dict(i, level="warning") if "placeholder" not in i["message"].lower() else i for i in items]
        report[str(p.relative_to(root))] = items
    site = []
    if not (root / "robots.txt").is_file():
        site.append({"level": "warning", "message": "no robots.txt"})
    if not (root / "sitemap.xml").is_file() and not list(root.glob("sitemap*.xml")):
        site.append({"level": "warning", "message": "no sitemap.xml"})
    if not (root / "404.html").is_file():
        site.append({"level": "warning", "message": "no 404.html page"})
    if not pages:
        site.append({"level": "blocker", "message": "no HTML pages found"})
    report["(site)"] = site
    blockers = sum(1 for items in report.values() for i in items if i["level"] == "blocker")
    if "--json" in argv:
        print(json.dumps({"pages": len(pages), "blockers": blockers, "report": report}, indent=2, ensure_ascii=False))
    else:
        for name, items in report.items():
            for i in items:
                print(f"{i['level'].upper():8} {name}: {i['message']}")
        print(f"\n{len(pages)} page(s), {blockers} blocker(s)")
        print("READY" if blockers == 0 else "NOT READY")
    return 0 if blockers == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
