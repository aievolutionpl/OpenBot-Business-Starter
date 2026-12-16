#!/usr/bin/env python3
"""Advisory local router for JARVIS team roles (EN/PL); it never runs or saves anything."""
import argparse
import json
import re
import sys

if __package__:
    from .route import route as skill_route
else:
    from route import route as skill_route

MAX_BRIEF = 4096

ROUTES = {
    "atlas": (
        "website", "landing page", "landing*", "bug", "github", "deploy", "=CI", "ci/cd", "pipeline*",
        "kod", "stron*", "test*", "programist*", "aplikacj*", "skrypt*",
        "formularz*", "integracj*", "app", "code", "script*", "integration*",
    ),
    "nova": (
        "marketing*", "campaign", "kampani*", "reklam*", "meta ads",
        "copywriting", "post", "posty", "postów", "newsletter*", "hasła",
        "tekst*", "copy", "blog*", "slogan*",
    ),
    "pixel": (
        "design", "grafik*", "branding", "thumbnail*", "miniatur*", "logo",
        "ui", "baner*", "kreacj*", "banner*", "graphic*", "brand*",
    ),
    "motion": (
        "video", "wideo", "film*", "cinematic", "motion", "rolk*", "reel*",
        "shorts", "montaż*", "storyboard*", "napis*", "higgsfield", "subtitle*", "caption*",
    ),
    "vega": (
        "lead*", "sales", "sprzedaż*", "klient*", "ofert*", "crm",
        "follow up", "follow-up*", "proposal*", "offer*", "customer*", "client*", "deal*",
    ),
    "orion": (
        "research", "seo", "konkurencj*", "news", "badani*", "źródł*",
        "google", "wyszukiwar*", "competitor*", "source*",
    ),
    "athena": (
        "memory", "pamięć", "wiedz*", "faq", "instrukcj*", "sop",
        "dokumentacj*", "decyzj*", "company brain", "knowledge", "documentation", "decision*",
    ),
    "echo": (
        "email*", "mail*", "poczt*", "calendar", "kalendarz*", "priorytet*",
        "spotkani*", "termin*", "organizator*", "inbox", "meeting*", "deadline*",
    ),
    "sentinel": (
        "audit", "audyt*", "qa", "security", "bezpieczeństw*", "weryfikacj*",
        "kontrola jakości", "kontroli jakości", "sprawdź", "review", "quality",
    ),
    "hermes": (
        "automation", "automatyzacj*", "automat*", "cron", "harmonogram*",
        "webhook*", "routine*", "workflow*",
    ),
    "pulse": (
        "youtube", "instagram*", "facebook*", "discord*", "social media",
        "publikacj*", "kalendarz postów", "distribution", "community",
    ),
    "design-3d": (
        "3d", "blender*", "cad", "freecad", "openscad", "threejs", "three.js",
        "render*", "model 3d", "ikon* 3d", "postac* 3d", "scena 3d", "glb", "stl", "step",
    ),
    "content-planner": (
        "content brief*", "brief redakcyjn*", "brief seo", "search console",
        "słowa kluczowe", "keyword*", "ai overview*", "ai answers", "geo",
        "klaster temat*", "plan artykuł*",
    ),
}


def _matches(pattern, normalized, original=""):
    # "=WORD" matches case-sensitively, e.g. "CI" without the Polish pronoun "ci".
    if pattern.startswith("="):
        return bool(re.search(r"(?<!\w)" + re.escape(pattern[1:]) + r"(?!\w)", original))
    if pattern.endswith("*"):
        stem = re.escape(pattern[:-1])
        return bool(re.search(r"(?<!\w)" + stem + r"\w*", normalized))
    return bool(re.search(r"(?<!\w)" + re.escape(pattern) + r"(?!\w)", normalized))


def route(brief):
    if len(brief) > MAX_BRIEF:
        raise ValueError(f"brief exceeds {MAX_BRIEF} characters; summarize it first")
    normalized = brief.casefold()
    scores = {
        agent: sum(_matches(word, normalized, brief) for word in words)
        for agent, words in ROUTES.items()
    }
    ordered = sorted((a for a in scores if scores[a]), key=lambda a: (-scores[a], a))
    ambiguous = not ordered or (len(ordered) > 1 and scores[ordered[0]] == scores[ordered[1]])
    # client.py already assigns the company audit to ATHENA. Do not let
    # words like "client" or "klient" redirect the same task to Sales.
    procedure = skill_route(brief)
    onboarding = "workspace-client-onboarding"
    if procedure["primary"] == onboarding or (
        procedure["status"] == "ambiguous" and onboarding in procedure["candidates"]
    ):
        ordered = ["athena"] + [a for a in ordered if a != "athena"]
        ambiguous = procedure["status"] == "ambiguous"
    return {
        "primary": "jarvis" if ambiguous else ordered[0],
        "candidates": ordered,
        "needsReview": ambiguous,
        "reviewer": "sentinel",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", nargs="?", help="short non-sensitive task description")
    parser.add_argument("--stdin", action="store_true", help="read the brief from UTF-8 standard input")
    args = parser.parse_args()
    if args.stdin and args.brief is not None:
        parser.error("choose either a positional brief or --stdin")
    if args.stdin:
        data = sys.stdin.buffer.read(MAX_BRIEF * 4 + 1)
        if len(data) > MAX_BRIEF * 4:
            parser.error("brief too large")
        try:
            text = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            parser.error("standard input must be UTF-8")
    elif args.brief:
        text = args.brief
    else:
        parser.error("provide a brief or --stdin")
    try:
        result = route(text)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
