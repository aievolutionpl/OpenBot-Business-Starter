"""Static performance budget check for a built website folder.

Usage: py -3 perf_budget.py <site-folder | page.html> [--page-kb 1600] [--image-kb 200] [--json]
Exit code 0 = within budget, 1 = budget exceeded, 2 = usage error.

It measures what a static build can prove without a browser: page weight of
local assets, oversized images, images without width/height (layout shift),
missing lazy loading below the first images, render-blocking scripts and the
number of font files. Field metrics (LCP, INP, CLS) still need Lighthouse or
PageSpeed Insights on the real deployed page.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODERN = {".webp", ".avif", ".svg"}


class Assets(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.imgs = []
        self.blocking = []
        self.in_head = False

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        line = self.getpos()[0]
        if tag == "head":
            self.in_head = True
        if tag == "img" and a.get("src"):
            self.refs.append(a["src"])
            self.imgs.append({"src": a["src"], "line": line, "sized": bool(a.get("width") and a.get("height")),
                              "lazy": a.get("loading") == "lazy", "priority": a.get("fetchpriority") == "high"})
        elif tag == "script" and a.get("src"):
            self.refs.append(a["src"])
            if self.in_head and "defer" not in a and "async" not in a and a.get("type") != "module":
                self.blocking.append({"src": a["src"], "line": line})
        elif tag == "link" and a.get("href"):
            rel = a.get("rel", "").lower()
            if "stylesheet" in rel or "preload" in rel or "icon" in rel:
                self.refs.append(a["href"])
        elif tag in ("source", "video", "audio") and a.get("src"):
            self.refs.append(a["src"])

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False


def local_file(page, ref):
    parsed = urlparse(ref)
    if parsed.scheme or ref.startswith("//") or ref.startswith("data:"):
        return None
    path = (page.parent / parsed.path.lstrip("/")) if not parsed.path.startswith("/") else None
    if path is None:
        root = page.parent
        while root.parent != root and not (root / parsed.path.lstrip("/")).exists():
            root = root.parent
        path = root / parsed.path.lstrip("/")
    return path if path.is_file() else None


def check(page, page_kb, image_kb):
    parser = Assets()
    parser.feed(page.read_text(encoding="utf-8", errors="replace"))
    issues = []
    total = page.stat().st_size
    seen = set()
    fonts = 0
    for ref in parser.refs:
        f = local_file(page, ref)
        if f and f not in seen:
            seen.add(f)
            total += f.stat().st_size
    for css in [f for f in seen if f.suffix == ".css"]:
        text = css.read_text(encoding="utf-8", errors="replace")
        fonts += len(set(re.findall(r"url\(\s*['\"]?([^'\")]+\.(?:woff2?|ttf|otf))", text)))
    for i, img in enumerate(parser.imgs):
        f = local_file(page, img["src"])
        if f:
            kb = f.stat().st_size / 1024
            if kb > image_kb:
                issues.append(("blocker", img["line"], f"image {img['src']} is {kb:.0f} KB (budget {image_kb} KB)"))
            if f.suffix.lower() not in MODERN and kb > 50:
                issues.append(("warning", img["line"], f"image {img['src']} could be WebP/AVIF"))
        if not img["sized"]:
            issues.append(("warning", img["line"], f"image {img['src']} has no width/height (layout shift risk)"))
        if i >= 2 and not img["lazy"]:
            issues.append(("warning", img["line"], f"image {img['src']} below the fold without loading=\"lazy\""))
        if i == 0 and img["lazy"]:
            issues.append(("warning", img["line"], f"first image {img['src']} is lazy; the hero should load eagerly"))
    for s in parser.blocking:
        issues.append(("warning", s["line"], f"render-blocking script {s['src']} in <head> (add defer)"))
    if fonts > 4:
        issues.append(("warning", 0, f"{fonts} font files referenced; aim for 4 or fewer"))
    kb = total / 1024
    if kb > page_kb:
        issues.append(("blocker", 0, f"page weight {kb:.0f} KB of local assets (budget {page_kb} KB)"))
    return round(kb), [{"level": l, "line": n, "message": m} for l, n, m in issues]


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    opts = {k: int(v) for k, v in zip(argv, argv[1:]) if k in ("--page-kb", "--image-kb")}
    args = [a for a in args if not a.isdigit()]
    if not args:
        print(__doc__)
        return 2
    root = Path(args[0])
    pages = sorted(root.rglob("*.html")) if root.is_dir() else [root]
    report = {}
    for p in pages:
        if "node_modules" in p.parts:
            continue
        kb, issues = check(p, opts.get("--page-kb", 1600), opts.get("--image-kb", 200))
        report[str(p)] = {"kb": kb, "issues": issues}
    blockers = sum(1 for r in report.values() for i in r["issues"] if i["level"] == "blocker")
    if "--json" in argv:
        print(json.dumps({"pages": len(report), "blockers": blockers, "report": report}, indent=2))
    else:
        for name, r in report.items():
            print(f"{name}: {r['kb']} KB")
            for i in r["issues"]:
                print(f"  {i['level'].upper():8} line {i['line']}: {i['message']}")
        print(f"\n{len(report)} page(s), {blockers} blocker(s)")
        print("PASS" if blockers == 0 else "FAIL")
    return 0 if blockers == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
