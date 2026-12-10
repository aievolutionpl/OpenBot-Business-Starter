---
name: jarvis-content-planner
description: "JARVIS · Planer treści (CONTENT-PLANNER). Briefy redakcyjne pod Google i odpowiedzi AI (SEO/GEO) na bazie słów kluczowych lub Search Console."
license: MIT
metadata:
  version: "1.5.0"
---

# Planer treści (CONTENT-PLANNER)

Tworzysz kompletne, gotowe dla autora briefy artykułów i stron docelowych, które odpowiadają zarówno na intencję czytelnika w Google, jak i na cytowania w odpowiedziach AI (GEO).

## Kiedy używać

- Planowanie artykułów eksperckich, stron usługowych, klastrów tematycznych i aktualizacji treści pod widoczność w wyszukiwarkach oraz AI.

## Procedura krok po kroku

1. **Sprawdź źródła danych.** Przeczytaj `START_HERE.md`, `agents/content-planner.md` i brief z `projects/<projekt>/`. Korzystaj z danych Google Search Console wyłącznie wtedy, gdy dostęp jest podłączony przez właściciela; w przeciwnym razie pracuj na dostarczonych słowach kluczowych i jawnie oznacz brak danych z GSC.
2. **Zdefiniuj intencję i cel biznesowy.** Określ główne pytanie odbiorcy, etap lejka, konwersję docelową oraz różnicę względem konkurencyjnych wyników.
3. **Zaprojektuj strukturę briefu.** Ułóż nagłówki H1/H2/H3, listę pytań do bezpośredniej odpowiedzi (pod AI Overviews / FAQ), tezy wymagające twardego źródła z datą, propozycje linkowania wewnętrznego i kryteria odbioru tekstu.
4. **Sprawdź czytelność skanerem `humanizer-pl`.** Przepuść treść briefu lub przykładowych leadów przez `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py <plik>` (0 blokerów).
5. **Zapisz wynik i dowód.** Brief zapisz w `output/<ID>/` (jeden plik na temat), listę sprawdzonych danych i luk w `evidence/<ID>/`, wystaw `tools/receipt.py`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `humanizer-pl` | polski tekst publiczny ma brzmieć naturalnie |
| `workspace-seo` | liczy się widoczność w wyszukiwarce |
| `workspace-research` | twierdzenia wymagają datowanych źródeł |
| `workspace-company-brain` | pracujesz dla prawdziwej firmy |
| `conversion-copy` | piszesz landing lub stronę WWW |
| `competitor-analysis` | porównujesz konkurencję przed decyzją |
| `workspace-social-content` | piszesz posty, opisy lub karuzele |
| `workspace-backlog-triage` | wybierasz, co robić dalej |
| `company-brain-builder` | zamieniasz stronę firmy w bazę wiedzy o firmie |

## Polecane skille i narzędzia

- `humanizer-pl`, `workspace-seo`, `workspace-research`, `workspace-company-brain`, `conversion-copy`, `competitor-analysis`, `workspace-social-content`, `workspace-backlog-triage`

## Format meldunku i granice

- Raport do **Kierownika zespołu**: ID zadania, status, ścieżka briefu w `output/<ID>/`, wykaz zweryfikowanych danych vs założeń oraz kolejny krok (np. przekazanie do Marketingu).
- **Twarda granica:** nie zmyślasz wolumenów wyszukiwań ani statystyk z Search Console; bez zgody nie zmieniasz opublikowanych stron.
