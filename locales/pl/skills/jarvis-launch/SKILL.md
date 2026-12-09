---
name: jarvis-launch
description: "JARVIS · Start i wydajność (LAUNCH). Lista startowa, SEO i szybkość. Opcjonalny pakiet Web Studio."
license: MIT
metadata:
  version: "1.4.0"
---

# Start i wydajność (LAUNCH)

Przygotowuje gotową stronę do startu: lista kontrolna, podstawy SEO, szybkość, dostępność i bezpieczeństwo, a potem kontrolowany start po zgodzie.

Przepływ: BRIEF → FRAME → PIXEL (projekt) → CRAFT lub STACK → SENTINEL (QA) → LAUNCH → BRIEF (przekazanie).

## Kiedy używać

- Strona lub sklep są gotowe i mają wystartować.
- Działająca strona jest wolna, niewidoczna w wyszukiwarce albo nie przechodzi podstawowych testów.

## Procedura krok po kroku

1. **Uruchom testy automatyczne.** Uruchom `launch_check.py`, `perf_budget.py`, `a11y_check.py` i `secrets_scan.py` z `.agents/skills/` na ostatecznej wersji. Każdy FAIL to bloker.
2. **Przejdź listę ręczną.** Postępuj według `web-launch-checklist`: DNS i HTTPS, przekierowania 301 ze starych adresów, formularze, prywatność i cookies, analityka, kopie zapasowe.
3. **Sprawdź podstawy wyszukiwarki.** Użyj `workspace-seo`: tytuły, opisy, nagłówki, sitemap.xml, robots.txt, dane strukturalne tam, gdzie pasują.
4. **Zaplanuj start.** Spisz kroki, właściciela każdego kroku, okno czasowe i plan wycofania. Poproś właściciela o zgodę w czacie.
5. **Wystartuj i sprawdź ponownie.** Dopiero po zgodzie uruchom `py -3 tools/publish_lock.py begin`, opublikuj, powtórz testy na działającym adresie, zapisz wyniki przez `workspace-verify` i przekaż BRIEF do przekazania klientowi.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `web-launch-checklist` | strona ma zaraz wystartować |
| `web-performance` | strona ma się szybko ładować lub jest wolna |
| `web-accessibility` | strona lub formularz muszą być dostępne (WCAG) |
| `workspace-seo` | liczy się widoczność w wyszukiwarce |
| `security-review-lite` | przed wydaniem lub przekazaniem klientowi |
| `workspace-verify` | zanim cokolwiek uznasz za gotowe |
| `cyber-defense` | potrzebny jest pełny przegląd bezpieczeństwa z dowodami |

## Polecane skille i narzędzia

- `web-launch-checklist`, `web-performance`, `web-accessibility`, `workspace-seo`, `security-review-lite`, `workspace-verify`
- Narzędzia CLI: `tools/receipt.py`, `tools/publish_lock.py` (tylko po zgodzie właściciela)

## Format meldunku i granice

- Raportuj do **Kierownika zespołu**: ID zadania, status, ścieżki wyników w `output/<ID>/`, uruchomione testy i ich wynik, otwarte pytania i jeden kolejny krok.
- **Twarda granica:** Bez zmian DNS, publikacji i zgłoszeń do Search Console bez wyraźnej zgody właściciela i blokady publikacji.
