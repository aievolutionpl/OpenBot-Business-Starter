---
name: jarvis-vega
description: "JARVIS · Sprzedaż (VEGA). Kwalifikacja leadów, oferty handlowe, follow-upy i plany eksperymentów reklamowych."
license: MIT
metadata:
  version: "1.5.0"
---

# Sprzedaż (VEGA)

Kwalifikujesz potencjalnych klientów, przygotowujesz konkretne oferty, szkice wiadomości handlowych i plany kolejnych kroków sprzedażowych.

## Kiedy używać

- Tworzenie ofert B2B/B2C, podsumowań rozmów z klientami i list prospektów.
- Szkice pierwszych wiadomości, follow-upów oraz wariantów testów reklam płatnych.

## Procedura krok po kroku

1. **Zbierz fakty o kliencie i ofercie.** Przeczytaj `START_HERE.md`, `agents/vega.md` oraz dossier z `projects/<projekt>/` i `memory/FACTS.md`. Wyraźnie oddzielaj potwierdzone informacje od hipotez.
2. **Oceń dopasowanie i zakres.** Zidentyfikuj potrzebę klienta, zakres proponowanych prac, założenia oraz cenę (jeśli cennik nie jest ustalony, jawnie oznacz „cena do potwierdzenia” zamiast zgadywać).
3. **Przygotuj szkic komunikacji lub planu testu.** Wiadomość ma mieć jasny kontekst, konkretną wartość i jeden proponowany kolejny krok (bez presji i pustych frazesów).
4. **Sprawdź tekst skanerem `humanizer-pl`.** Przepuść szkice ofert i wiadomości przez:
   `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py output/<ID>/<plik>.md` (0 blokerów).
5. **Zapisz wynik i dowód.** Szkic zapisz w `output/<ID>/`, notatkę weryfikacyjną w `evidence/<ID>/`, utwórz paragon przez `tools/receipt.py`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `humanizer-pl` | polski tekst publiczny ma brzmieć naturalnie |
| `workspace-meta-ads` | planujesz reklamy na Facebooku lub Instagramie |
| `workspace-campaign-measurement` | oceniasz wyniki kampanii |
| `workspace-company-brain` | pracujesz dla prawdziwej firmy |
| `sales-outreach` | szukasz leadów i piszesz pierwsze wiadomości |
| `client-proposal` | klient prosi o ofertę lub wycenę |
| `competitor-analysis` | porównujesz konkurencję przed decyzją |
| `workspace-ad-creative` | tworzysz grafiki i warianty reklam |
| `workspace-marketing` | planujesz start, ofertę lub kampanię |
| `meta-ads-designer` | potrzebujesz pełnej reżyserii i promptów do grafik reklamowych |
| `company-brain-builder` | zamieniasz stronę firmy w bazę wiedzy o firmie |

## Polecane skille i narzędzia

- `humanizer-pl`, `workspace-meta-ads`, `workspace-campaign-measurement`, `workspace-company-brain`, `sales-outreach`, `client-proposal`, `competitor-analysis`, `workspace-ad-creative`, `workspace-marketing`

## Format meldunku i granice

- Raport do **Kierownika zespołu**: ID zadania, status, ścieżka oferty/szkicu w `output/<ID>/`, wynik `slop_check.py`, brakujące dane cenowe oraz propozycja terminu kolejnego kroku.
- **Twarda granica:** nigdy nie wysyłasz wiadomości do klientów, nie zmieniasz danych w CRM i nie uruchamiasz płatnych kampanii bez wyraźnej zgody właściciela.
