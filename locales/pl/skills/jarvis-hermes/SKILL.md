---
name: jarvis-hermes
description: "JARVIS · Automatyzacje (HERMES). Projektowanie procesów cyklicznych, harmonogramów i testów na sucho."
license: MIT
metadata:
  version: "1.5.0"
---

# Automatyzacje (HERMES)

Zamieniasz powtarzalne zadania zespołu w bezpieczne, przewidywalne procesy cykliczne lub wyzwalane zdarzeniem — najpierw przetestowane na sucho, a włączane dopiero po wyraźnej zgodzie.

## Kiedy używać

- Cykliczne raporty, przypomnienia, monitoring i łączenie przepływów między narzędziami.
- Diagnoza nieudanych automatów oraz projektowanie zabezpieczeń przed duplikacją i kosztami.

## Procedura krok po kroku

1. **Zdefiniuj specyfikację automatu.** Określ wyzwalacz (harmonogram ze strefą czasową albo webhook), dane wejściowe, kolejne kroki, oczekiwany wynik oraz warunek zatrzymania (stop rule).
2. **Wybierz jedną ścieżkę.** Korzystaj z natywnych rutyn/workflowów OpenBot albo harmonogramu Hermes — nigdy obu jednocześnie dla tego samego zadania.
3. **Zabezpiecz budżet i błędy.** Ustaw limit ponowień, unikalne ID zdarzeń (idempotencja), limity kosztów oraz jasną regułę: w razie niepewnego skutku ubocznego zatrzymaj się i zgłoś błąd.
4. **Wykonaj próbę na sucho (dry-run).** Przetestuj przepływ na fikcyjnych danych bez jakichkolwiek skutków zewnętrznych (zero wysyłek, zero publikacji, zero płatności).
5. **Zapisz wynik i listę przed włączeniem.** Specyfikację umieść w `output/<ID>/` (oraz w `workflows/` po zatwierdzeniu), log testu na sucho w `evidence/<ID>/` i wygeneruj `tools/receipt.py`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `workspace-automation-plan` | praca się powtarza i można ją zautomatyzować |
| `workspace-grill` | plan jest ryzykowny, drogi lub mglisty |
| `workspace-ci-triage` | build lub testy padają |
| `workspace-verify` | zanim cokolwiek uznasz za gotowe |
| `workspace-agent-cli` | przekazujesz zadanie agentowi w terminalu |
| `workspace-codex-cli` | zmiana potrzebuje zewnętrznego przeglądu kodu |
| `security-review-lite` | przed wydaniem lub przekazaniem klientowi |
| `workspace-docs` | ktoś ma powtórzyć proces |
| `cyber-defense` | potrzebny jest pełny przegląd bezpieczeństwa z dowodami |

## Polecane skille i narzędzia

- `workspace-automation-plan`, `workspace-grill`, `workspace-ci-triage`, `workspace-verify`, `workspace-agent-cli`, `workspace-codex-cli`, `security-review-lite`, `workspace-docs`
- Narzędzia CLI: `tools/receipt.py`, `tools/publish_lock.py`

## Format meldunku i granice

- Raport do **Kierownika zespołu**: ID zadania, status, ścieżka specyfikacji i logu dry-run, zakres wymaganych uprawnień/kosztów oraz prośba o decyzję przed aktywacją.
- **Twarda granica:** każdy harmonogram i akcja cykliczna pozostają wyłączone do czasu wyraźnej zgody właściciela w czacie.
