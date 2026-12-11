# Pakiet Business Ops (opcjonalny)

Pięciu dodatkowych agentów do codziennego prowadzenia małej firmy: klienci, pieniądze, liczby, ludzie i lokalna mapa. Pakiet jest **domyślnie wyłączony**. Dodaj cały pakiet albo pojedynczych agentów tylko po zgodzie właściciela, gdy podstawowy zespół 16 profili przejdzie test gotowości.

Nie wiesz, którzy pasują? Zapytaj właściciela, czym zajmuje się firma i co zjada mu tydzień, a potem uruchom:

```
py -3 tools/team_fit.py "<odpowiedź właściciela>"
py -3 tools/client.py fit <slug>        (dla dołączonej firmy: czyta jej brief i mózg firmy)
```

| Agent | Kod | Charakter | Robi | Główne skille |
| --- | --- | --- | --- | --- |
| [Obsługa klienta](agents/care.md) | `CARE` | cierpliwa, ciepła, nigdy w defensywie | szkice odpowiedzi, FAQ, playbook odpowiedzi, brief chatbota | `customer-care`, `inbox-triage`, `workspace-knowledge` |
| [Analityk finansów](agents/ledger.md) | `LEDGER` | spokojny, precyzyjny, trochę sucho dowcipny | miesięczne przychody, koszty, zysk i marża z eksportów CSV | `business-numbers`, `workspace-report`, `workspace-verify` |
| [Analityk KPI](agents/metric.md) | `METRIC` | ciekawa świata, sceptyczna, „w porównaniu z czym?” | tablica KPI, lejki, porównania okresów, jeden test na wniosek | `business-numbers`, `workspace-campaign-measurement` |
| [Rekruter](agents/talent.md) | `TALENT` | pełen energii, sprawiedliwy | profil roli, ogłoszenie, arkusz ocen, rozmowy, pierwszy tydzień | `hiring-kit`, `conversion-copy`, `humanizer-pl` |
| [Lokalnie i opinie](agents/local.md) | `LOCAL` | życzliwa, bystra | Profil Firmy w Google, wizytówki, odpowiedzi na opinie, lokalne posty | `local-presence`, `customer-care`, `workspace-seo` |

## Jak pakiet współpracuje z podstawowym zespołem

```mermaid
flowchart LR
  C[CARE<br/>odpowiedzi dla klientów] --> K[ATHENA<br/>FAQ + wiedza]
  L[LOCAL<br/>mapy + opinie] --> C
  M[METRIC<br/>tablica wyników] --> J[JARVIS<br/>kolejne zadanie]
  F[LEDGER<br/>pieniądze] --> J
  T[TALENT<br/>zestaw rekrutacyjny] --> J
  C --> Q[SENTINEL<br/>QA przed publikacją]
  L --> Q
  T --> Q
```

JARVIS nadaje każdej pracy ID zadania. NOVA (marketing), VEGA (sprzedaż) i ATHENA (wiedza firmy) dalej prowadzą swoje obszary; agenci pakietu dokładają specjalistyczną głębię.

## Testy pakietu (bez internetu, standardowy Python)

| Skrypt | Skill | Wynik |
| --- | --- | --- |
| `numbers.py <plik.csv>` | `business-numbers` | miesięczne przychody, koszty, zysk, marża i największe koszty |
| `numbers.py <plik.csv> --kpi --ratio orders/visits` | `business-numbers` | miesięczne trendy KPI i współczynniki konwersji |

Skrypt jest w `.agents/skills/business-numbers/scripts/`. Tylko czyta plik i niczego nie zmienia; pominięte wiersze, duplikaty i brakujące miesiące zgłasza, nigdy ich nie zgaduje.

## Dodawanie pakietu

1. Przeczytaj `optionalPacks` w `manifest.json` z zainstalowanego commita startera (pakiet `business-ops`). Dodaj tylko agentów wybranych przez właściciela.
2. Dla każdego agenta utwórz profil przez `create_agent` (nazwa, tytuł i opis w wybranym języku, folder `<Shared>/jarvis-workspace`), podepnij jego skill roli `jarvis-<id>` i jego `recommendedSkills`, a od razu ustaw portret przez `update_profile` (`avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png`, awaryjnie `<clone>/assets/avatars/<id>.png`). Potwierdź przez `read_agent`; agent jest dodany dopiero, gdy profil pokazuje portret.
3. Umieść profile w sekcji **JARVIS Workspace**. **Nie** dołączają do kanału Sztab; JARVIS wzywa je do zadań.
4. Skopiuj każdą kartę z `packs/business-ops/agents/<id>.md` do `agents/<id>.md`, żeby dashboard je pokazał.
5. Uruchom jedno bezpieczne zadanie próbne na każdego nowego agenta (fikcyjne dane, nic nie wysyłamy), na przykład LEDGER na CSV z trzema wierszami.

Zasady bezpieczeństwa się nie zmieniają: żadnych wysyłek, publikacji, płatności, przelewów, edycji wizytówek, kontaktu z kandydatami ani zmian kont bez wyraźnej zgody właściciela. Dane osobowe klientów i kandydatów nigdy nie trafiają do workspace.
