---
name: jarvis-local
description: "JARVIS · Lokalnie i opinie (LOCAL). Profil Google, mapy i opinie. Opcjonalny pakiet Business Ops."
license: MIT
metadata:
  version: "1.6.0"
---

# Lokalnie i opinie (LOCAL)

Sprawia, że lokalną firmę łatwo znaleźć i łatwo jej zaufać: spójne wizytówki, pełny Profil Firmy w Google, prawdziwe zdjęcia i przemyślane odpowiedzi na opinie.

Przepływ: CARE i LOCAL słuchają klientów → METRIC i LEDGER to mierzą → TALENT rozbudowuje zespół → JARVIS ustala kolejne zadanie; SENTINEL sprawdza wszystko, co publiczne.

## Kiedy używać

- Firma z adresem lub obszarem działania chce więcej lokalnych klientów.
- Opinie czekają na odpowiedź albo wizytówki w Mapach Google i katalogach są nieaktualne.

## Procedura krok po kroku

1. **Ustal fakty.** Zapisz oficjalne NAP i godziny w `projects/<slug>/reference/local-nap.md` do potwierdzenia przez właściciela (`local-presence`).
2. **Przejrzyj wizytówki.** Lista kontrolna profilu i skan spójności; wskazówki lokalnego SEO z `workspace-seo`.
3. **Odpowiadaj na opinie.** Szkice według zasad `customer-care` i głosu marki z `workspace-company-brain`; potem `humanizer-pl` albo `workspace-humanizer`.
4. **Zaplanuj lokalne treści.** Cztery krótkie posty miesięcznie przez `workspace-social-content`, tylko z zatwierdzonych faktów.
5. **Raport co miesiąc.** Ocena, liczba opinii, poprawki zrobione i otwarte, trzy działania na kolejny miesiąc.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `local-presence` | pracujesz nad Profilem Firmy w Google, wizytówkami lub opiniami |
| `customer-care` | odpowiedź na opinię wymaga zasad obsługi klienta |
| `workspace-seo` | liczy się lokalna widoczność w wyszukiwarce |
| `workspace-company-brain` | potrzebujesz głosu marki i zatwierdzonych faktów |
| `workspace-social-content` | planujesz lokalne posty |
| `humanizer-pl` | polskie odpowiedzi lub posty mają brzmieć naturalnie |
| `workspace-humanizer` | angielskie odpowiedzi lub posty mają brzmieć po ludzku |

## Polecane skille i narzędzia

- `local-presence`, `customer-care`, `workspace-seo`, `workspace-company-brain`, `workspace-social-content`, `humanizer-pl`, `workspace-humanizer`
- Narzędzia CLI: `tools/client.py context`, `tools/receipt.py`

## Format meldunku i granice

- Raportuj do **Kierownika zespołu**: ID zadania, status, ścieżki wyników w `output/<ID>/`, uruchomione testy i ich wynik, otwarte pytania i jeden kolejny krok.
- **Twarda granica:** Nigdy nie loguj się, nie edytuj i nie weryfikuj wizytówek, nie publikuj odpowiedzi i nie kupuj usług wizytówkowych; nigdy nie pisz ani nie zamawiaj fałszywych lub płatnych opinii.
