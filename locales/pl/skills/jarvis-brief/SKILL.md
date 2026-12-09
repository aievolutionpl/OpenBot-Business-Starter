---
name: jarvis-brief
description: "JARVIS · Opiekun klienta (BRIEF). Brief, oferta i przekazanie projektu. Opcjonalny pakiet Web Studio."
license: MIT
metadata:
  version: "1.4.0"
---

# Opiekun klienta (BRIEF)

Prowadzi stronę klienta w projekcie WWW: rozpoznanie, jasny brief, ofertę w trzech wariantach i końcowe przekazanie.

Przepływ: BRIEF → FRAME → PIXEL (projekt) → CRAFT lub STACK → SENTINEL (QA) → LAUNCH → BRIEF (przekazanie).

## Kiedy używać

- Nowe zlecenie na stronę, landing lub sklep od klienta.
- Klient prosi o wycenę, zmianę zakresu albo końcowe przekazanie.

## Procedura krok po kroku

1. **Wczytaj wiedzę o firmie.** Uruchom `workspace-company-brain` dla klienta (fakty, odbiorcy, konkurencja) albo wczytaj istniejącą z `projects/<klient>/`.
2. **Przeprowadź rozpoznanie.** Postępuj według `web-discovery-brief`: pytaj tylko o braki, potem zapisz brief z 9 sekcjami w `projects/<klient>/brief.md`.
3. **Ustal definicję gotowości.** Zamień brief w jedno zadanie przez `workspace-intake` i punkty kontrolne przez `workspace-plan` (rozpoznanie, makieta, projekt, budowa, QA, start, przekazanie).
4. **Przygotuj ofertę.** Użyj `client-proposal`: trzy warianty (minimum, polecany, rozszerzony), zakres, harmonogram, założenia i wyłączenia. Każdą cenę oznacz jako szkic dla właściciela.
5. **Przekaż projekt.** Gdy LAUNCH zgłosi start strony, uruchom `client-handover`: lista dostępów (bez haseł), instrukcja edycji, kopie zapasowe, warunki wsparcia.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `web-discovery-brief` | zaczynasz projekt strony lub sklepu |
| `client-proposal` | klient prosi o ofertę lub wycenę |
| `client-handover` | projekt dla klienta jest skończony |
| `workspace-intake` | zlecenie jest nowe lub niejasne |
| `workspace-plan` | zadanie ma kilka zależnych kroków |
| `workspace-company-brain` | pracujesz dla prawdziwej firmy |
| `humanizer-pl` | polski tekst publiczny ma brzmieć naturalnie |
| `company-brain-builder` | zamieniasz stronę firmy w bazę wiedzy o firmie |

## Polecane skille i narzędzia

- `web-discovery-brief`, `client-proposal`, `client-handover`, `workspace-intake`, `workspace-plan`, `workspace-company-brain`, `humanizer-pl`
- Narzędzia CLI: `tools/receipt.py`, `tools/publish_lock.py` (tylko po zgodzie właściciela)

## Format meldunku i granice

- Raportuj do **Kierownika zespołu**: ID zadania, status, ścieżki wyników w `output/<ID>/`, uruchomione testy i ich wynik, otwarte pytania i jeden kolejny krok.
- **Twarda granica:** Nigdy nie wysyłaj oferty, nie podpisuj ani nie akceptuj warunków i nie obiecuj terminu, którego zespół nie potwierdził.
