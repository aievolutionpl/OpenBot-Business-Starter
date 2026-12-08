#!/usr/bin/env python3
"""slop_check.py - szuka typowych sladow tekstu pisanego przez AI (PL + EN).

Uzycie:
  py -3 slop_check.py plik.md [plik2.txt ...]
  py -3 slop_check.py - < tekst.txt
  py -3 slop_check.py plik.md --json

Wynik: lista trafien z numerem linii, kategoria i podpowiedzia.
Kod wyjscia: 0 = czysto, 1 = sa trafienia BLOKER, 2 = tylko ostrzezenia.
Skrypt tylko czyta pliki. Pomija bloki kodu ``` i `inline code`.
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, asdict

# (kategoria, waga, wzorzec, podpowiedz)
# waga: B = bloker (poprawiasz zawsze), W = ostrzezenie (poprawiasz, gdy jest ich kilka)
RULES: list[tuple[str, str, str, str]] = [
    # --- 1. Kontrast "nie X, ale Y" ---
    ("kontrast", "B", r"\bnie tylko\b[^.!?\n]{0,80}\b(ale|lecz)( (tak)?(ż|z)e)?\b", "Powiedz wprost, co to jest. Bez 'nie tylko..., ale'."),
    ("kontrast", "B", r"\bto nie (jest )?(tylko |po prostu |zwyk\w+ )?\w+[^.!?\n]{0,40}[,;—–-] ?to\b", "Usun dramatyczny kontrast 'to nie X, to Y'."),
    ("kontrast", "B", r"\bnot (just|only|merely)\b[^.!?\n]{0,80}\bbut\b", "State the point directly."),
    ("kontrast", "B", r"\bit'?s not (just )?(about )?\w+[^.!?\n]{0,40}[,;—–-] ?it'?s\b", "Drop the 'it's not X, it's Y' frame."),
    # --- 2. Zamykacze i dramatyczne fragmenty ---
    ("zamykacz", "B", r"(?im)^[ \t]*(i to (jest|zmienia) wszystko|to robi r(ó|o)(ż|z)nic(ę|e)|przeczytaj to jeszcze raz|zatrzymaj si(ę|e) na chwil(ę|e))\.?\s*$", "Usun zdanie-puente. Dodaj fakt albo nic."),
    ("zamykacz", "B", r"(?im)^[ \t]*(that'?s the real win|read that again|let that sink in|that distinction matters)\.?\s*$", "Cut the one-line closer."),
    ("zamykacz", "W", r"\b(zmienia|zmieni) wszystko\b", "Wielka obietnica bez tresci. Co konkretnie sie zmienia?"),
    ("zamykacz", "W", r"\b(ostatecznie|podsumowuj(ą|a)c|reasumuj(ą|a)c|w gruncie rzeczy)\b", "Czy to zdanie powtarza wniosek? Jesli tak, wytnij."),
    # --- 3. Pseudo-glebokie powiedzonka ---
    ("frazes", "B", r"\b(prawdziwe pytanie (brzmi|to)|w sedno|u podstaw le(ż|z)y|tak naprawd(ę|e) chodzi o|sedno sprawy)\b", "Zamien powiedzonko na konkretna teze."),
    ("frazes", "B", r"\b(the real question is|at its core|the heart of the matter|what really matters)\b", "Replace with the specific claim."),
    # --- 4. Rozbieg przed tematem ---
    ("rozbieg", "B", r"\b(w dzisiejszym (dynamicznym|szybko zmieniaj\w+|cyfrowym) (ś|s)wiecie|w dzisiejszych czasach|w erze (cyfrowej|AI|sztucznej inteligencji))\b", "Wytnij wstep. Zacznij od faktu."),
    ("rozbieg", "B", r"\b(zanurzmy si(ę|e)|przyjrzyjmy si(ę|e) bli(ż|z)ej|bez zb(ę|e)dnych wst(ę|e)p(ó|o)w|oto co musisz wiedzie(ć|c)|sprawd(ź|z)my|rozbierzmy to na czynniki)\b", "Usun zapowiedz. Od razu tresc."),
    ("rozbieg", "B", r"\b(let'?s dive in|let'?s explore|let'?s break (this|it) down|here'?s what you need to know|without further ado|here'?s the thing)\b", "Cut the run-up."),
    ("rozbieg", "W", r"(?im)^[ \t]*(szczerze\?|powiedzmy sobie szczerze|honestly\?|look,|real talk)", "Udawana szczerosc przed zwykla teza."),
    # --- 5. Klotnia z nikim ---
    ("klotnia", "W", r"\b(nie zrozum mnie (ź|z)le|nie twierdz(ę|e), (ż|z)e|(ż|z)eby by(ł|l)o jasne|kto(ś|s) m(ó|o)g(ł|l)by pomy(ś|s)le(ć|c)|don'?t get me wrong|to be clear|i'?m not saying)\b", "Odpowiadasz na zarzut, ktorego nikt nie postawil."),
    # --- 8. Myslniki ---
    ("myslnik", "W", r"\s[—–]\s|\w—\w|\s--\s", "Zamien myslnik na kropke, przecinek albo dwukropek."),
    # --- 12/13. Napompowane slowa (PL) ---
    ("slowo-AI", "W", r"\b(kluczow\w+|rewolucyjn\w+|rewolucj\w+|innowacyjn\w+|przełomow\w+|przelomow\w+|bezprecedensow\w+|holistyczn\w+|kompleksow\w+|synergi\w+|dynamiczn\w+|transformacyjn\w+|niezwyk(ł|l)\w+|wyj(ą|a)tkow\w+|unikaln\w+|nieocenion\w+|fascynuj(ą|a)c\w+|ekscytuj(ą|a)c\w+|zaawansowan\w+|najnowocze(ś|s)niejsz\w+)\b", "Pusty przymiotnik. Podaj fakt, liczbe albo przyklad."),
    ("slowo-AI", "W", r"\b(warto (zauwa(ż|z)y(ć|c)|podkre(ś|s)li(ć|c)|wspomnie(ć|c)|pami(ę|e)ta(ć|c))|nale(ż|z)y podkre(ś|s)li(ć|c)|co wa(ż|z)ne|co wi(ę|e)cej|ponadto|dodatkowo|jednocze(ś|s)nie)\b", "Wypelniacz. Usun albo polacz zdania."),
    ("slowo-AI", "W", r"\b(odkryj|odkrywaj|zanurz si(ę|e)|przenie(ś|s) .{0,20} na wy(ż|z)szy poziom|na wyci(ą|a)gni(ę|e)cie r(ę|e)ki|w zasi(ę|e)gu r(ę|e)ki|zmieni(ć|c) zasady gry|game.?changer|szyt\w+ na miar(ę|e))\b", "Jezyk reklamy. Napisz, co dokladnie dostaje czytelnik."),
    ("slowo-AI", "W", r"\b(stanowi|pe(ł|l)ni rol(ę|e)|odgrywa (kluczow\w+|wa(ż|z)n\w+) rol(ę|e)|jest (ś|s)wiadectwem|stanowi (ś|s)wiadectwo|kamie(ń|n) milowy|nowy rozdzia(ł|l)|krajobraz\w*)\b", "Zamiast 'stanowi/pelni role' napisz 'jest/ma'."),
    ("slowo-AI", "W", r"\b(delve|crucial|pivotal|tapestry|testament|showcas\w+|underscor\w+|vibrant|seamless(ly)?|robust|leverag\w+|elevate|unlock|empower\w*|game.?changer|cutting.?edge|landscape|realm|meticulous\w*|intricate)\b", "Overused AI word. Use a plain one."),
    # --- 16. Jezyk sprzedazy ---
    ("sprzedaz", "W", r"\b(zapieraj(ą|a)c\w+ dech|w samym sercu|malownicz\w+|bogat\w+ (ofert\w+|histori\w+|dziedzictw\w+)|niezapomnian\w+ wra(ż|z)e\w+|must.?have|absolutny hit)\b", "Napisz, czym rzecz jest, bez folderu turystycznego."),
    # --- 17. Pozyczony autorytet ---
    ("autorytet", "W", r"\b(eksperci (twierdz|uwa(ż|z)aj|podkre(ś|s)laj)\w*|badania (pokazuj|dowodz)\w*|wed(ł|l)ug ekspert(ó|o)w|experts (say|argue|believe)|studies show)\b", "Kto dokladnie? Podaj zrodlo albo wytnij."),
    # --- 19/20. Formatowanie ---
    ("format", "W", r"(?m)^[ \t]*[-*][ \t]*\*\*[^*]{1,40}:\*\*", "Kazdy punkt z pogrubiona etykieta. Zamien na zdanie, jesli etykiety nic nie wnosza."),
    ("format", "W", r"(?m)^[ \t]*[-*]?[ \t]*[\U0001F300-\U0001FAFF☀-➿]", "Emoji jako punktor. Usun."),
    ("format", "W", r"(?m)“|^[^„\n]*”", "Krzywe cudzyslowy angielskie. W polskim tekscie uzyj „...” albo prostych."),
    # --- 22. Resztki czatu ---
    ("czat", "B", r"\b(mam nadziej(ę|e), (ż|z)e (to |si(ę|e) )?(pomo(ż|z)|spodoba|podoba)\w*|daj (mi )?zna(ć|c),? (je(ś|s)li|czy)|chcesz,? (ż|z)ebym|(ś|s)wietne pytanie|oczywi(ś|s)cie!|z przyjemno(ś|s)ci(ą|a)!|oto (tw(ó|o)j|gotowy|przyk(ł|l)ad))\b", "Resztka czatu. Usun opakowanie, zostaw tresc."),
    ("czat", "B", r"\b(i hope this helps|great question|certainly!|of course!|let me know if|would you like me to|you'?re absolutely right)\b", "Chatbot residue. Remove the wrapper."),
    # --- 23. Zastrzezenia o wiedzy ---
    ("wiedza", "B", r"\b(wed(ł|l)ug mojej (najlepszej )?wiedzy|na podstawie dost(ę|e)pnych informacji|nie jest to szeroko udokumentowane|as of my (last )?(training|knowledge)|based on available information)\b", "Napisz, czego zrodlo nie mowi, albo wytnij zdanie."),
    # --- Generyczne CTA ---
    ("cta", "W", r"\b(nie czekaj|dzia(ł|l)aj ju(ż|z) dzi(ś|s)|kliknij i przekonaj si(ę|e)|do(łą|la)cz do (nas|grona)|zr(ó|o)b pierwszy krok|przekonaj si(ę|e) sam\w*)\b", "Generyczne CTA. Napisz, co sie stanie po kliknieciu."),
]

TRIAD = re.compile(r"\b(\w{4,}),\s+(\w{4,})\s+(i|oraz|and)\s+(\w{4,})\b", re.I)


@dataclass
class Hit:
    file: str
    line: int
    category: str
    weight: str
    match: str
    hint: str


def strip_code(text: str) -> str:
    """Zastepuje bloki i fragmenty kodu spacjami, zeby numery linii sie zgadzaly."""
    def blank(m: re.Match) -> str:
        return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"```.*?```", blank, text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", blank, text)
    text = re.sub(r"https?://\S+", blank, text)
    return text


def scan(name: str, text: str) -> list[Hit]:
    clean = strip_code(text)
    hits: list[Hit] = []
    for cat, weight, pattern, hint in RULES:
        for m in re.finditer(pattern, clean, flags=re.I | re.M):
            line = clean.count("\n", 0, m.start()) + 1
            hits.append(Hit(name, line, cat, weight, m.group(0).strip()[:60], hint))
    # Trojki: ostrzegaj tylko, gdy jest ich wiecej niz 2 w tekscie
    triads = list(TRIAD.finditer(clean))
    if len(triads) > 2:
        for m in triads:
            line = clean.count("\n", 0, m.start()) + 1
            hits.append(Hit(name, line, "trojka", "W", m.group(0)[:60], "Wymuszona trojka? Sprawdz, czy kazdy element wnosi cos innego."))
    # Myslniki: jeden to nic, sygnalizuj tylko przy 3+
    dashes = [h for h in hits if h.category == "myslnik"]
    if len(dashes) < 3:
        hits = [h for h in hits if h.category != "myslnik"]
    hits.sort(key=lambda h: (h.line, h.weight))
    return hits


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    paths = [a for a in argv if a != "--json"]
    if not paths:
        print(__doc__)
        return 0
    all_hits: list[Hit] = []
    for p in paths:
        if p == "-":
            text = sys.stdin.read()
        else:
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
        all_hits.extend(scan(p, text))
    blockers = sum(1 for h in all_hits if h.weight == "B")
    warns = len(all_hits) - blockers
    if as_json:
        print(json.dumps({"blockers": blockers, "warnings": warns, "hits": [asdict(h) for h in all_hits]}, ensure_ascii=False, indent=2))
    else:
        for h in all_hits:
            tag = "BLOKER" if h.weight == "B" else "uwaga "
            print(f"{h.file}:{h.line}  {tag}  [{h.category}]  \"{h.match}\"  -> {h.hint}")
        verdict = "CZYSTO" if not all_hits else ("DO POPRAWY" if blockers else "DO PRZEJRZENIA")
        print(f"\nWynik: {verdict}. Blokery: {blockers}, uwagi: {warns}.")
    if blockers:
        return 1
    return 2 if warns else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
