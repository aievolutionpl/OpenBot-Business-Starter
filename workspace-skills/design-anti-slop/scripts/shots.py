#!/usr/bin/env python3
"""shots.py - page screenshots at 3 widths (1440, 768, 390).

Usage:
  py -3 shots.py page.html  output_folder  [--full]
  py -3 shots.py http://127.0.0.1:4173  output_folder
Result: output_folder/desktop-1440.png, tablet-768.png, mobile-390.png
        plus a report: does the page scroll horizontally (content wider than the screen).

Engine: Python Playwright with an installed Chrome or Edge (channel), no browser downloads.
Sends nothing to the network beyond the address you give.
"""
from __future__ import annotations

import pathlib
import sys

SIZES = [("desktop-1440", 1440, 1000, False), ("tablet-768", 768, 1024, True), ("mobile-390", 390, 844, True)]


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    full = "--full" in sys.argv
    if len(args) < 2:
        print(__doc__)
        return 0
    target, out = args[0], pathlib.Path(args[1])
    if not target.startswith(("http://", "https://", "file:")):
        target = pathlib.Path(target).resolve().as_uri()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("BLOCKED: the playwright package is missing (py -3 -m pip install playwright).")
        return 3
    out.mkdir(parents=True, exist_ok=True)
    problems = 0
    with sync_playwright() as p:
        browser = None
        for channel in ("chrome", "msedge", None):
            try:
                browser = p.chromium.launch(channel=channel) if channel else p.chromium.launch()
                break
            except Exception:
                continue
        if browser is None:
            print("BLOCKED: Playwright could not start Chrome, Edge or Chromium.")
            return 3
        for name, w, h, mobile in SIZES:
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1,
                                      is_mobile=mobile, has_touch=mobile)
            page = ctx.new_page()
            page.goto(target, wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(500)
            png = (out / f"{name}.png").resolve()
            page.screenshot(path=str(png), full_page=full)
            overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            broken_img = page.evaluate("[...document.images].filter(i => i.complete && i.naturalWidth === 0).length")
            note = []
            if overflow > 1:
                note.append(f"HORIZONTAL SCROLL +{overflow}px")
                problems += 1
            if broken_img:
                note.append(f"missing images: {broken_img}")
            print(f"{name}: OK  {png}  {'; '.join(note) if note else 'no overflow'}")
            ctx.close()
        browser.close()
    return 1 if problems else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
