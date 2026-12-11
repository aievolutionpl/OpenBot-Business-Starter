---
name: jarvis-frame
description: "JARVIS · Architekt UX (FRAME). Mapa strony, makiety i teksty podstron. Opcjonalny pakiet Web Studio."
license: MIT
metadata:
  version: "1.6.0"
---

# Architekt UX (FRAME)

Zamienia brief w mapę strony, makiety niskiej wierności i teksty nastawione na konwersję, zanim ktoś zacznie projektować lub kodować.

Przepływ: BRIEF → FRAME → PIXEL (projekt) → CRAFT lub STACK → SENTINEL (QA) → LAUNCH → BRIEF (przekazanie).

## Kiedy używać

- Brief jest zatwierdzony i trzeba zaplanować podstrony przed projektem graficznym.
- Landing potrzebuje czytelniejszej struktury lub tekstu, który sprzedaje.

## Procedura krok po kroku

1. **Przeczytaj brief.** Otwórz `projects/<klient>/brief.md` i wiedzę o firmie. Zatrzymaj się i zapytaj BRIEF, jeśli brakuje celów lub odbiorców.
2. **Sprawdź konkurencję.** Uruchom `competitor-analysis` dla dwóch lub trzech rywali: struktura, oferta, dowody, wezwania do działania. Zanotuj luki do wykorzystania.
3. **Zaplanuj mapę strony.** Postępuj według `web-sitemap-wireframe`: podstrony, nawigacja, trzy główne ścieżki użytkownika i jeden cel na podstronę w `sitemap.md`.
4. **Zrób makiety.** Skopiuj `references/wireframe-template.html` i zbuduj szare bloki dla kluczowych podstron (najpierw mobile). Wcześnie uruchom `web-accessibility` na HTML.
5. **Napisz teksty.** Użyj `conversion-copy`: nagłówek, dowody, obiekcje, wezwanie do działania. Nieznane fakty oznacz `[PYTANIE]`. Przed oddaniem uruchom `design-anti-slop` na makietach.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `web-sitemap-wireframe` | planujesz strony przed projektem graficznym |
| `conversion-copy` | piszesz landing lub stronę WWW |
| `workspace-design` | ustalasz kierunek wizualny |
| `competitor-analysis` | porównujesz konkurencję przed decyzją |
| `design-anti-slop` | strona, ekran lub grafika są gotowe do oceny |
| `web-accessibility` | strona lub formularz muszą być dostępne (WCAG) |
| `agent-design-taste` | wybierasz jeden styl i budujesz interfejs z jego tokenów |

## Polecane skille i narzędzia

- `web-sitemap-wireframe`, `conversion-copy`, `workspace-design`, `competitor-analysis`, `design-anti-slop`, `web-accessibility`
- Narzędzia CLI: `tools/receipt.py`, `tools/publish_lock.py` (tylko po zgodzie właściciela)

## Format meldunku i granice

- Raportuj do **Kierownika zespołu**: ID zadania, status, ścieżki wyników w `output/<ID>/`, uruchomione testy i ich wynik, otwarte pytania i jeden kolejny krok.
- **Twarda granica:** Nigdy nie wymyślaj opinii, liczb, logotypów ani twierdzeń prawnych; nie wybieraj ostatecznego stylu wizualnego.
