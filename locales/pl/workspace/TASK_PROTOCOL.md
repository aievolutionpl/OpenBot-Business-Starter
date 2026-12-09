# Protokół zadań i przekazywania pracy

Wszystkie zadania, materiały projektowe, rezultaty, dowody i zgody zapisujemy wewnątrz wspólnego katalogu `jarvis-workspace`:

- projekty i briefy: `projects/<projekt>/`
- gotowe rezultaty: `output/<ID-zadania>/`
- dowody weryfikacji: `evidence/<ID-zadania>/`
- zgody właściciela: `approvals/`

**Kierownik zespołu (`JARVIS`)** nadaje unikalne ID zadania i wyznacza jednego właściciela na zadanie oraz na plik. Przekazanie pracy (handoff) opisuje zakres roboczy i nigdy samo nie stanowi zgody na działania zewnętrzne.

```json
{
  "taskId": "demo-001",
  "owner": "nova",
  "project": "fictional-demo",
  "objective": "Przygotuj szkic kampanii",
  "acceptance": ["Trzy warianty tekstu", "0 blokerów w humanizer-pl"],
  "allowedContext": ["projects/fictional-demo/"],
  "budget": {"externalSpend": 0, "currency": "PLN"},
  "status": "assigned",
  "artifact": null,
  "evidence": null,
  "nextAction": "Napisz szkic w output/demo-001/"
}
```

## Statusy i bramka zamknięcia

Dozwolone statusy w [TASKS.md](TASKS.md): `proposed`, `assigned`, `running`, `blocked`, `review`, `approved`, `done`, `cancelled` (skrypt `tools/task.py` tłumaczy je na etykiety polskie).

1. Zadanie **nie może** zostać oznaczone jako `Zrobione` (`done`), dopóki:
   - `evidence/<ID>/receipt.json` nie ma `"ok": true` (wygenerowane przez `py -3 tools/receipt.py <ID> --file ...`), oraz
   - `evidence/<ID>/verify.md` nie ma w pierwszej linii `pass` (albo `pass: <uwaga>`).
2. Działania publiczne lub zewnętrzne wymagają osobnego zapisu w `approvals/` z konkretnym celem i wersją artefaktu.
3. Każdy agent melduje Kierownikowi zespołu: ID zadania, status, ścieżkę w `output/<ID>/`, dowód w `evidence/<ID>/`, ograniczenia oraz jeden kolejny krok.

## Routing zadań

- Dobór skilla roboczego: `py -3 tools/route.py --stdin --json` (dodaj `--client` przy pracy dla istniejącego klienta).
- Dobór specjalisty dla prostego zgłoszenia: `py -3 tools/team_route.py "<krótki opis>"`.
- Przy zadaniach wieloetapowych Kierownik zespołu rozpisuje plan zależności i sprawdza go narzędziem `py -3 tools/task.py check`.
