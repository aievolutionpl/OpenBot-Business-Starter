# Dodawanie opcjonalnych agentów po instalacji

Podstawowy zespół (16 profili) obsługuje większość pracy. Agenci opcjonalni dokładają głębię dla konkretnego rodzaju firmy. Dodawaj ich dopiero, gdy podstawowy zespół przejdzie test gotowości, i tylko tych, na których właściciel się zgodzi.

## 1. Dopasuj agentów do firmy (2 minuty)

Zadaj właścicielowi trzy pytania i zapisz odpowiedzi jego słowami:

1. Co firma sprzedaje, komu i gdzie (online, lokal z adresem, dla klientów)?
2. Co co tydzień zabiera najwięcej czasu (wiadomości od klientów, liczby, rekrutacja, opinie, strony dla klientów)?
3. Co ma być lepsze za 90 dni?

Potem uruchom dopasowanie. Wymienia pasujących agentów razem ze słowami, które usłyszało, i niczego nie tworzy:

```
py -3 tools/team_fit.py "<odpowiedzi właściciela>"
py -3 tools/client.py fit <slug>        (dla dołączonej firmy: brief + mózg firmy)
```

Pokaż listę właścicielowi i pozwól mu wybrać. `client.py add --about "<odpowiedzi>"` zapisuje tę samą propozycję na karcie klienta.

## 2. Gotowe pakiety

Każdy pakiet ma karty, playbooki, portrety i opisy profili po angielsku i po polsku. Agentów można dodawać pojedynczo.

### Web Studio (5 agentów): firmy, które budują strony i sklepy dla klientów

Przewodnik: [packs/web-studio/README.md](packs/web-studio/README.md).

| Agent | Kod | Robi |
| --- | --- | --- |
| Opiekun klienta | `BRIEF` | rozpoznanie, brief, oferta w trzech wariantach, przekazanie |
| Architekt UX | `FRAME` | mapa strony, makiety, teksty podstron |
| Frontend developer | `CRAFT` | szybkie, dostępne strony |
| Specjalista CMS i sklepów | `STACK` | WordPress, WooCommerce, Shopify, Webflow na kopii testowej |
| Start i wydajność | `LAUNCH` | lista startowa, SEO, szybkość |

### Business Ops (5 agentów): codzienne prowadzenie małej firmy

Przewodnik: [packs/business-ops/README.md](packs/business-ops/README.md).

| Agent | Kod | Robi |
| --- | --- | --- |
| Obsługa klienta | `CARE` | szkice odpowiedzi, FAQ, playbook odpowiedzi, brief chatbota |
| Analityk finansów | `LEDGER` | przychody, koszty, zysk i marża z eksportów CSV (tylko odczyt) |
| Analityk KPI | `METRIC` | tablica KPI, lejki, porównania okresów |
| Rekruter | `TALENT` | ogłoszenia, uczciwe kryteria, rozmowy, pierwszy tydzień |
| Lokalnie i opinie | `LOCAL` | Profil Firmy w Google, wizytówki, odpowiedzi na opinie |

Pełna lista ze słowami dopasowania jest w [packs/catalog.json](packs/catalog.json).

## 3. Własna rola

Pomysł bez gotowej karty: **Projektant szkoleń (`COACH`)**: materiały szkoleniowe, ćwiczenia i notatki trenera.

Aby dodać własną rolę, skopiuj kartę z pakietu jako wzór do `agents/<id>.md` (zostaw wiersz Charakter: dwa zdania o tym, jak agent myśli i mówi), napisz skill w `skills/jarvis-<id>/SKILL.md` (sekcje: kiedy używać, procedura, który skill kiedy, polecane skille, meldunek i granice), zaktualizuj `team.json` i zarejestruj profil w OpenBot dopiero po zatwierdzeniu zakresu przez właściciela. Daj mu kwadratowy portret PNG poniżej 512 KB w `avatars/<id>.png`.
