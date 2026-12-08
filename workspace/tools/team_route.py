#!/usr/bin/env python3
"""Doradczy, lokalny router ról zespołu JARVIS (PL/EN); bez wykonania i zapisu."""
import argparse
import json
import re
import sys

MAX_BRIEF = 4096

ROUTES = {
    "atlas": (
        "website", "landing page", "landing*", "bug", "github", "deploy", "ci",
        "kod", "stron*", "test*", "programist*", "aplikacj*", "skrypt*",
        "formularz*", "integracj*",
    ),
    "nova": (
        "marketing*", "campaign", "kampani*", "reklam*", "meta ads",
        "copywriting", "post", "posty", "postów", "newsletter*", "hasła",
        "tekst*",
    ),
    "pixel": (
        "design", "grafik*", "branding", "thumbnail*", "miniatur*", "logo",
        "ui", "baner*", "kreacj*",
    ),
    "motion": (
        "video", "wideo", "film*", "cinematic", "motion", "rolk*", "reel*",
        "shorts", "montaż*", "storyboard*", "napis*", "higgsfield",
    ),
    "vega": (
        "lead*", "sales", "sprzedaż*", "klient*", "ofert*", "crm",
        "follow up", "follow-up*",
    ),
    "orion": (
        "research", "seo", "konkurencj*", "news", "badani*", "źródł*",
        "google", "wyszukiwar*",
    ),
    "athena": (
        "memory", "pamięć", "wiedz*", "faq", "instrukcj*", "sop",
        "dokumentacj*", "decyzj*", "company brain",
    ),
    "echo": (
        "email*", "mail*", "poczt*", "calendar", "kalendarz*", "priorytet*",
        "spotkani*", "termin*", "organizator*",
    ),
    "sentinel": (
        "audit", "audyt*", "qa", "security", "bezpieczeństw*", "weryfikacj*",
        "kontrola jakości", "kontroli jakości", "sprawdź",
    ),
    "hermes": (
        "automation", "automatyzacj*", "automat*", "cron", "harmonogram*",
        "webhook*", "routine*",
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


def _matches(pattern, normalized):
    if pattern.endswith("*"):
        stem = re.escape(pattern[:-1])
        return bool(re.search(r"(?<!\w)" + stem + r"\w*", normalized))
    return bool(re.search(r"(?<!\w)" + re.escape(pattern) + r"(?!\w)", normalized))


def route(brief):
    if len(brief) > MAX_BRIEF:
        raise ValueError(f"brief przekracza {MAX_BRIEF} znaków; streść go najpierw")
    normalized = brief.casefold()
    scores = {
        agent: sum(_matches(word, normalized) for word in words)
        for agent, words in ROUTES.items()
    }
    ordered = sorted((a for a in scores if scores[a]), key=lambda a: (-scores[a], a))
    ambiguous = not ordered or (len(ordered) > 1 and scores[ordered[0]] == scores[ordered[1]])
    return {
        "primary": "jarvis" if ambiguous else ordered[0],
        "candidates": ordered,
        "needsReview": ambiguous,
        "reviewer": "sentinel",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", nargs="?")
    parser.add_argument("--stdin", action="store_true", help="Czytaj krótki opis ze standardowego wejścia UTF-8")
    args = parser.parse_args()
    if args.stdin:
        text = sys.stdin.read()
    elif args.brief:
        text = args.brief
    else:
        parser.error("podaj opis zadania lub --stdin")
    print(json.dumps(route(text), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
