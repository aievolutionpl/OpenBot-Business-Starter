#!/usr/bin/env python3
"""design_slop_check.py - szuka w HTML/CSS/JSX typowych sladow "designu z AI".

Uzycie:
  py -3 design_slop_check.py index.html styles.css [...]
  py -3 design_slop_check.py folder/          (skanuje .html .css .jsx .tsx .vue .svelte)
  dodaj --json dla wyniku maszynowego

To nie zastepuje oceny na zrzucie ekranu. Lapie tylko wzorce w kodzie.
Kod wyjscia: 0 = czysto, 1 = blokery, 2 = tylko uwagi. Skrypt tylko czyta pliki.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

EXT = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}

# (kategoria, waga, regex, podpowiedz)  waga B = bloker, W = uwaga
RULES = [
    ("lorem", "B", r"lorem ipsum", "Tekst zastepczy. Wstaw prawdziwa tresc albo oznacz brak."),
    ("meta-kropki", "W", r">[^<]{1,24} · [^<]{1,24} · [^<]{1,24}<", "Napis 'A · B · C'. Szablonowa ozdoba, zwykle bez tresci."),
    ("placeholder", "B", r"(via\.placeholder\.com|placehold\.co|picsum\.photos|unsplash\.it)", "Obrazek zastepczy w wersji do oddania."),
    ("tekst-AI", "B", r">\s*(Unlock|Elevate|Supercharge|Revolutionize|Seamless(ly)?|Empower)\b", "Slogan z automatu. Napisz, co produkt robi."),
    ("tekst-AI", "B", r">\s*(Odkryj|Odblokuj|Zrewolucjonizuj|Przenie(s|ś) .{0,30} na wy(z|ż)szy poziom)", "Slogan z automatu. Napisz, co produkt robi."),
    ("gradient-tekst", "W", r"background-clip:\s*text|bg-clip-text", "Gradient w napisie. Uzyj tylko, jesli to element marki."),
    ("fiolet-AI", "W", r"#(6366f1|8b5cf6|7c3aed|a855f7|4f46e5)\b|\b(indigo|violet|purple)-(4|5|6)00\b", "Domyslny fiolet/indygo z Tailwinda. Kolor ma wynikac z marki."),
    ("kremowy-terakota", "W", r"#(f4f1ea|faf7f2|f5f0e8|d97757|c96442)\b", "Kremowe tlo + terakota: rozpoznawalny zestaw AI. Uzasadnij marka albo zmien."),
    ("prawie-czern", "W", r"#(0b0b0b|0a0a0a|111111)\b", "Szablonowa prawie-czern. Wez ciemny kolor z palety marki."),
    ("cien-domyslny", "W", r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.1\s*\)", "Domyslny cien kart. Jedna glebia na projekt, celowo."),
    ("eyebrow", "W", r"text-transform:\s*uppercase[^}]{0,120}letter-spacing|uppercase\s+tracking-(wide|wider|widest)", "Etykieta WERSALIKAMI nad naglowkiem. Najczestszy szablon."),
    ("strzalka", "W", r"(→|&rarr;|-&gt;)\s*</(a|button)>", "Strzalka w przycisku. Napisz, co sie stanie po kliknieciu."),
    ("numeracja", "W", r">\s*0[1-9]\s*<", "Numeracja 01/02/03. Tylko gdy to naprawde kolejne kroki."),
    ("emoji-ikona", "W", r">\s*[\U0001F300-\U0001FAFF☀-➿]\s*<", "Emoji jako ikona. Uzyj jednego zestawu ikon albo nic."),
    ("animacja", "W", r"fade-?in-?up|fadeInUp|data-aos=|animate-fade", "Fade-up na kazdej sekcji. Ruch tylko tam, gdzie cos tlumaczy."),
    ("glassmorphism", "W", r"backdrop-filter:\s*blur|backdrop-blur", "Szklane karty. Sprawdz kontrast i czy to wynika z marki."),
    ("font-domyslny", "W", r"font-family:\s*['\"]?(Inter|Roboto|Open Sans|Poppins)['\"]?\s*[,;]", "Domyslny font. Dobierz kroj do charakteru marki."),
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
    # Strona HTML bez kodowania albo viewportu (wychodzi na zrzucie: krzaki, brak RWD)
    if re.search(r"<html", text, re.I):
        if not re.search(r"<meta[^>]+charset", text, re.I):
            hits.append({"file": path, "line": 0, "category": "charset", "weight": "B", "match": "brak <meta charset>",
                         "hint": "Polskie znaki rozsypia sie w przegladarce. Dodaj <meta charset=\"utf-8\">."})
        if not re.search(r'<meta[^>]+name=["\']viewport', text, re.I):
            hits.append({"file": path, "line": 0, "category": "viewport", "weight": "B", "match": "brak meta viewport",
                         "hint": "Telefon pokaze strone desktopowa w miniaturze. Dodaj meta viewport."})
    # Siatka trzech identycznych kart: 3+ elementy z ta sama klasa "card" w jednym rodzicu
    cards = re.findall(r'class="([^"]*\bcard\b[^"]*)"', text)
    if cards:
        cls, n = Counter(cards).most_common(1)[0]
        if n >= 3:
            hits.append({"file": path, "line": 0, "category": "trzy-karty", "weight": "W",
                         "match": f'{n}x class="{cls[:30]}"',
                         "hint": "Siatka identycznych kart. Czy tresc naprawde ma rowne, rownolegle czesci?"})
    # Wycentrowane hero + 3 karty + CTA = szablon nr 1
    if re.search(r"text-align:\s*center|text-center", text) and any(h["category"] == "trzy-karty" for h in hits):
        hits.append({"file": path, "line": 0, "category": "uklad-szablon", "weight": "B",
                     "match": "hero na srodku + siatka kart",
                     "hint": "Szablon nr 1 AI: wycentrowane hero, trzy karty, CTA, stopka. Zmien uklad."})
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
            tag = "BLOKER" if h["weight"] == "B" else "uwaga "
            print(f'{h["file"]}:{h["line"]}  {tag}  [{h["category"]}]  "{h["match"]}"  -> {h["hint"]}')
        verdict = "CZYSTO" if not hits else ("DO POPRAWY" if b else "DO PRZEJRZENIA")
        print(f"\nWynik: {verdict}. Blokery: {b}, uwagi: {w}. Pamietaj: kod to nie wszystko, zrob zrzuty 1440/768/390.")
    return 1 if b else (2 if w else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
