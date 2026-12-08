"""Static accessibility check for HTML files (WCAG 2.2 AA, machine-checkable subset).

Usage: py -3 a11y_check.py <file.html | folder> [--json]
Exit code 0 = no blockers, 1 = blockers found, 2 = usage error.
It does not replace a manual keyboard and screen-reader pass; it catches the
common, objective defects before a human review.
"""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

GENERIC_LINK_TEXT = {"click here", "here", "read more", "more", "link", "kliknij tutaj", "tutaj", "więcej", "czytaj więcej"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues = []
        self.html_lang = None
        self.ids = {}
        self.labels_for = set()
        self.inputs = []
        self.headings = []
        self.stack = []
        self.text_target = None
        self.line = 0
        self.label_depth = 0

    def add(self, level, rule, msg):
        self.issues.append({"level": level, "rule": rule, "line": self.getpos()[0], "message": msg})

    def handle_starttag(self, tag, attrs):
        a = {k: (v if v is not None else "") for k, v in attrs}
        if "id" in a and a["id"]:
            self.ids[a["id"]] = self.ids.get(a["id"], 0) + 1
        if tag == "html":
            self.html_lang = a.get("lang", "").strip()
        elif tag == "img":
            if "alt" not in a and a.get("role") != "presentation" and a.get("aria-hidden") != "true":
                self.add("blocker", "1.1.1 img-alt", f"<img src=\"{a.get('src', '?')}\"> has no alt attribute")
        elif tag == "meta" and a.get("name", "").lower() == "viewport":
            content = a.get("content", "").replace(" ", "").lower()
            if "user-scalable=no" in content or "maximum-scale=1" in content:
                self.add("blocker", "1.4.4 zoom", "viewport blocks zoom (user-scalable=no or maximum-scale=1)")
        elif tag == "label":
            self.label_depth += 1
            if a.get("for"):
                self.labels_for.add(a["for"])
        elif tag in ("input", "select", "textarea"):
            kind = a.get("type", "text").lower()
            if kind not in ("hidden", "submit", "button", "reset", "image"):
                named = bool(a.get("aria-label") or a.get("aria-labelledby") or a.get("title") or self.label_depth)
                self.inputs.append((a.get("id"), named, self.getpos()[0], tag))
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append((int(tag[1]), self.getpos()[0]))
        elif tag == "iframe" and not a.get("title"):
            self.add("warning", "4.1.2 iframe-title", "<iframe> has no title")
        if a.get("tabindex", "").lstrip("-").isdigit() and int(a["tabindex"]) > 0:
            self.add("warning", "2.4.3 tabindex", f"positive tabindex={a['tabindex']} breaks focus order")
        if tag in ("a", "button"):
            self.stack.append({"tag": tag, "attrs": a, "text": "", "line": self.getpos()[0], "img_alt": ""})
        if tag == "img" and self.stack:
            self.stack[-1]["img_alt"] += a.get("alt", "")

    def handle_endtag(self, tag):
        if tag == "label":
            self.label_depth = max(0, self.label_depth - 1)
        if tag in ("a", "button") and self.stack and self.stack[-1]["tag"] == tag:
            el = self.stack.pop()
            a = el["attrs"]
            name = (el["text"] + " " + el["img_alt"]).strip() or a.get("aria-label", "") or a.get("title", "")
            if not name and not a.get("aria-labelledby"):
                self.add("blocker", "4.1.2 name", f"<{tag}> on line {el['line']} has no accessible name")
            elif tag == "a" and name.strip().lower() in GENERIC_LINK_TEXT:
                self.add("warning", "2.4.4 link-purpose", f"link text \"{name.strip()}\" says nothing out of context")

    def handle_data(self, data):
        for el in self.stack:
            el["text"] += data

    def finish(self):
        if not self.html_lang:
            self.add("blocker", "3.1.1 lang", "<html> has no lang attribute")
        for ident, named, line, tag in self.inputs:
            if not named and not (ident and ident in self.labels_for):
                self.issues.append({"level": "blocker", "rule": "1.3.1 label", "line": line, "message": f"<{tag}> has no label"})
        h1 = [h for h in self.headings if h[0] == 1]
        if len(h1) != 1:
            self.issues.append({"level": "warning", "rule": "1.3.1 h1", "line": 0, "message": f"page has {len(h1)} <h1> (expected 1)"})
        prev = 0
        for level, line in self.headings:
            if prev and level > prev + 1:
                self.issues.append({"level": "warning", "rule": "1.3.1 heading-order", "line": line, "message": f"heading jumps from h{prev} to h{level}"})
            prev = level
        for ident, count in self.ids.items():
            if count > 1:
                self.issues.append({"level": "warning", "rule": "4.1.1 duplicate-id", "line": 0, "message": f"id=\"{ident}\" used {count} times"})


def check(path):
    page = Page()
    page.feed(path.read_text(encoding="utf-8", errors="replace"))
    page.finish()
    return page.issues


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    root = Path(args[0])
    files = sorted(root.rglob("*.html")) if root.is_dir() else [root]
    report = {str(f): check(f) for f in files if "node_modules" not in f.parts}
    blockers = sum(1 for issues in report.values() for i in issues if i["level"] == "blocker")
    warnings = sum(1 for issues in report.values() for i in issues if i["level"] == "warning")
    if "--json" in argv:
        print(json.dumps({"files": len(report), "blockers": blockers, "warnings": warnings, "issues": report}, indent=2, ensure_ascii=False))
    else:
        for name, issues in report.items():
            for i in issues:
                print(f"{i['level'].upper():8} {name}:{i['line']}  [{i['rule']}] {i['message']}")
        print(f"\n{len(report)} file(s), {blockers} blocker(s), {warnings} warning(s)")
        print("PASS" if blockers == 0 else "FAIL")
    return 0 if blockers == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
