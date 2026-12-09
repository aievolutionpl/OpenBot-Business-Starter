#!/usr/bin/env python3
"""design_slop_check.py - finds typical traces of "AI design" in HTML/CSS/JSX.

Usage:
  py -3 design_slop_check.py index.html styles.css [...]
  py -3 design_slop_check.py folder/          (scans .html .css .jsx .tsx .vue .svelte)
  add --json for machine-readable output

This does not replace reviewing screenshots. It only catches patterns in code.
Exit code: 0 = clean, 1 = blockers, 2 = warnings only. The script only reads files.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

EXT = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}

# (category, weight, regex, hint)  weight B = blocker, W = warning
RULES = [
    ("lorem", "B", r"lorem ipsum", "Placeholder text. Use real copy or mark what is missing."),
    ("meta-dots", "W", r">[^<]{1,24} · [^<]{1,24} · [^<]{1,24}<", "'A · B · C' label. Template decoration, usually without content."),
    ("placeholder", "B", r"(via\.placeholder\.com|placehold\.co|picsum\.photos|unsplash\.it)", "Placeholder image in a hand-off version."),
    ("ai-copy", "B", r">\s*(Unlock|Elevate|Supercharge|Revolutionize|Seamless(ly)?|Empower)\b", "Auto-pilot slogan. Say what the product does."),
    ("ai-copy", "B", r">\s*(Odkryj|Odblokuj|Zrewolucjonizuj|Przenie(s|ś) .{0,30} na wy(z|ż)szy poziom)", "Auto-pilot slogan (Polish). Say what the product does."),
    ("gradient-text", "W", r"background-clip:\s*text|bg-clip-text", "Gradient text. Use it only when it is part of the brand."),
    ("ai-violet", "W", r"#(6366f1|8b5cf6|7c3aed|a855f7|4f46e5)\b|\b(indigo|violet|purple)-(4|5|6)00\b", "Default Tailwind violet/indigo. Colour should come from the brand."),
    ("cream-terracotta", "W", r"#(f4f1ea|faf7f2|f5f0e8|d97757|c96442)\b", "Cream background + terracotta: a recognisable AI combo. Justify it with the brand or change it."),
    ("near-black", "W", r"#(0b0b0b|0a0a0a|111111)\b", "Template near-black. Take a dark colour from the brand palette."),
    ("default-shadow", "W", r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.1\s*\)", "Default card shadow. One depth per design, on purpose."),
    ("eyebrow", "W", r"text-transform:\s*uppercase[^}]{0,120}letter-spacing|uppercase\s+tracking-(wide|wider|widest)", "UPPERCASE eyebrow label above the headline. The most common template."),
    ("arrow", "W", r"(→|&rarr;|-&gt;)\s*</(a|button)>", "Arrow in the button. Say what happens on click."),
    ("numbering", "W", r">\s*0[1-9]\s*<", "01/02/03 numbering. Only when they really are steps."),
    ("emoji-icon", "W", r">\s*[\U0001F300-\U0001FAFF☀-➿]\s*<", "Emoji as an icon. Use one icon set or none."),
    ("animation", "W", r"fade-?in-?up|fadeInUp|data-aos=|animate-fade", "Fade-up on every section. Use motion only where it explains something."),
    ("glassmorphism", "W", r"backdrop-filter:\s*blur|backdrop-blur", "Glass cards. Check contrast and whether it comes from the brand."),
    ("default-font", "W", r"font-family:\s*['\"]?(Inter|Roboto|Open Sans|Poppins)['\"]?\s*[,;]", "Default font. Pick a typeface that fits the brand."),
]


def files_from(args: list[str]) -> list[str]:
    out = []
    for a in args:
        if os.path.isdir(a):
            for root, dirs, names in os.walk(a):
                dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", ".next"}]
                out += [os.path.join(root, n) for n in names if os.path.splitext(n)[1].lower() in EXT]
        else:
            out.append(a)
    return out


def scan(path: str, text: str) -> list[dict]:
    hits = []
    for cat, w, rx, hint in RULES:
        for m in re.finditer(rx, text, flags=re.I):
            hits.append({"file": path, "line": text.count("\n", 0, m.start()) + 1, "category": cat,
                         "weight": w, "match": m.group(0).strip()[:50], "hint": hint})
    # HTML page without charset or viewport (shows on screenshots: garbled text, no responsive layout)
    if re.search(r"<html", text, re.I):
        if not re.search(r"<meta[^>]+charset", text, re.I):
            hits.append({"file": path, "line": 0, "category": "charset", "weight": "B", "match": "no <meta charset>",
                         "hint": "Accented characters break in the browser. Add <meta charset=\"utf-8\">."})
        if not re.search(r'<meta[^>]+name=["\']viewport', text, re.I):
            hits.append({"file": path, "line": 0, "category": "viewport", "weight": "B", "match": "no meta viewport",
                         "hint": "Phones will show a shrunken desktop page. Add a meta viewport."})
    # Grid of identical cards: 3+ elements with the same "card" class
    cards = re.findall(r'class="([^"]*\bcard\b[^"]*)"', text)
    if cards:
        cls, n = Counter(cards).most_common(1)[0]
        if n >= 3:
            hits.append({"file": path, "line": 0, "category": "three-cards", "weight": "W",
                         "match": f'{n}x class="{cls[:30]}"',
                         "hint": "Grid of identical cards. Does the content really have equal, parallel parts?"})
    # Centred hero + 3 cards + CTA = template no. 1
    if re.search(r"text-align:\s*center|text-center", text) and any(h["category"] == "three-cards" for h in hits):
        hits.append({"file": path, "line": 0, "category": "template-layout", "weight": "B",
                     "match": "centred hero + card grid",
                     "hint": "AI template no. 1: centred hero, three cards, CTA, footer. Change the layout."})
    return hits


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    paths = files_from([a for a in argv if a != "--json"])
    if not paths:
        print(__doc__)
        return 0
    hits = []
    for p in paths:
        with open(p, encoding="utf-8", errors="replace") as fh:
            hits += scan(p, fh.read())
    b = sum(h["weight"] == "B" for h in hits)
    w = len(hits) - b
    if as_json:
        print(json.dumps({"blockers": b, "warnings": w, "hits": hits}, ensure_ascii=False, indent=2))
    else:
        for h in sorted(hits, key=lambda h: (h["file"], h["line"])):
            tag = "BLOCKER" if h["weight"] == "B" else "warning"
            print(f'{h["file"]}:{h["line"]}  {tag}  [{h["category"]}]  "{h["match"]}"  -> {h["hint"]}')
        verdict = "CLEAN" if not hits else ("NEEDS FIXES" if b else "NEEDS REVIEW")
        print(f"\nResult: {verdict}. Blockers: {b}, warnings: {w}. Remember: code is not everything, take screenshots at 1440/768/390.")
    return 1 if b else (2 if w else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
