# Dodawanie opcjonalnych ról po instalacji

Dodawaj je dopiero, gdy podstawowy zespół (16 profili) potwierdzi gotowość, a właściciel o nie poprosi.

## Gotowy pakiet: Web Studio (5 agentów)

Dla firmy, która buduje strony i sklepy internetowe. W zestawie są karty, playbooki, awatary i opisy profili; zobacz [packs/web-studio/README.md](packs/web-studio/README.md).

| Agent | Kod | Robi |
| --- | --- | --- |
| Opiekun klienta | `BRIEF` | rozpoznanie, brief, oferta w trzech wariantach, przekazanie |
| Architekt UX | `FRAME` | mapa strony, makiety, teksty podstron |
| Frontend developer | `CRAFT` | szybkie, dostępne strony |
| Specjalista CMS i sklepów | `STACK` | WordPress, WooCommerce, Shopify, Webflow na kopii testowej |
| Start i wydajność | `LAUNCH` | lista startowa, SEO, szybkość |

## Pomysły na własne role

- **Analityk finansów (`LEDGER`):** koszty, marże i raporty CSV (domyślnie tylko odczyt; zero przelewów i zmian rozliczeń).
- **Obsługa klienta (`CARE`):** kategoryzacja zgłoszeń i szkice odpowiedzi (wysyłka tylko po akceptacji); pasuje do `inbox-triage`.
- **Trener / projektant szkoleń (`COACH`):** materiały szkoleniowe, ćwiczenia i notatki trenera.
- **Analityk KPI (`METRIC`):** tablice wyników, lejki i porównania okresów; pasuje do `workspace-campaign-measurement`.

Aby dodać własną rolę, skopiuj kartę z pakietu jako wzór do `agents/<id>.md`, napisz skill w `skills/jarvis-<id>/SKILL.md` (sekcje: kiedy używać, procedura, który skill kiedy, polecane skille, meldunek i granice), zaktualizuj `team.json` i zarejestruj profil w OpenBot dopiero po zatwierdzeniu zakresu przez właściciela.
