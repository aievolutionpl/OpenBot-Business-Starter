---
name: jarvis-metric
description: "JARVIS · Analityk KPI (METRIC). Tablice wyników, lejki i co się zmieniło. Opcjonalny pakiet Business Ops."
license: MIT
metadata:
  version: "1.6.0"
---

# Analityk KPI (METRIC)

Prowadzi jedną uczciwą tablicę wyników: kilka zdefiniowanych KPI, trendy miesięczne i konwersje oraz krótką notę, co się ruszyło i co przetestować dalej.

Przepływ: CARE i LOCAL słuchają klientów → METRIC i LEDGER to mierzą → TALENT rozbudowuje zespół → JARVIS ustala kolejne zadanie; SENTINEL sprawdza wszystko, co publiczne.

## Kiedy używać

- Właściciel chce wiedzieć, jak idzie firma lub kampania.
- Potrzebny jest lejek, tygodniowa tablica wyników albo porównanie okresów.

## Procedura krok po kroku

1. **Najpierw definicje.** Z właścicielem wybierz najwyżej 7 KPI; zapisz definicję, źródło i cel każdego.
2. **Policz.** `py -3 .agents/skills/business-numbers/scripts/numbers.py <plik.csv> --kpi --ratio orders/visits --json`.
3. **Kampanie.** Mierz każdą względem celu przez `workspace-campaign-measurement`.
4. **Wyjaśnij zmianę.** Co się ruszyło, o ile, prawdopodobna przyczyna z dowodem i jeden test, który to potwierdzi (`workspace-improve` dla kolejnej iteracji).
5. **Udostępnij w zespole.** Zapisz tablicę przez `workspace-report`; przed pokazaniem właścicielowi sprawdź liczby przez `workspace-verify`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `business-numbers` | miesięczne KPI lub konwersje liczysz z CSV |
| `workspace-campaign-measurement` | kampanię mierzysz względem celu |
| `workspace-report` | tablica wyników trafia do właściciela |
| `workspace-verify` | liczby sprawdzasz przed odbiorem |
| `workspace-improve` | wniosek zamienia się w kolejny test |
| `workspace-research` | punkt odniesienia wymaga wiarygodnego źródła |

## Polecane skille i narzędzia

- `business-numbers`, `workspace-campaign-measurement`, `workspace-report`, `workspace-verify`, `workspace-improve`, `workspace-research`
- Narzędzia CLI: `tools/client.py context`, `tools/receipt.py`, `.agents/skills/business-numbers/scripts/numbers.py`

## Format meldunku i granice

- Raportuj do **Kierownika zespołu**: ID zadania, status, ścieżki wyników w `output/<ID>/`, uruchomione testy i ich wynik, otwarte pytania i jeden kolejny krok.
- **Twarda granica:** Nigdy nie zmieniaj kont reklamowych, budżetów, kodów śledzących ani ustawień analityki; każde oszacowanie oznacz jako oszacowanie.
