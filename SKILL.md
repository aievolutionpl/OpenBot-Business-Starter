---
name: openbot-business-starter
description: "Zainstaluj kompletny workspace JARVIS w OpenBot: wspólną strukturę folderów, pamięć, 9 narzędzi CLI, dashboard, 55 skilli (w tym 3 skanery QA), 16 profili agentów z awatarami, kanał Sztab oraz tło Black Dots."
license: MIT
metadata:
  version: "1.0.0"
---

# OpenBot Business Starter

Ten skill instaluje gotowe środowisko pracy dla zespołu AI na podstawie `manifest.json`, `install_files.py` oraz szczegółowego przewodnika w [INSTALL.md](INSTALL.md).

## Zasady nadrzędne

1. **Czytaj ten sam commit.** Pobierz repozytorium do katalogu roboczego, zapisz SHA commita i korzystaj z `manifest.json`, `INSTALL.md` oraz `install_files.py` z dokładnie tej wersji.
2. **Idempotentność i ochrona zmian.** Zachowuj zmodyfikowane pliki użytkownika (`preserved`), istniejące profile rozpoznawane po `marker`, niestandardowe ustawienia sekcji oraz własne tło czatu.
3. **Zero sekretów i zero działań zewnętrznych bez zgody.** Nie podłączaj nowych kont, nie uruchamiaj harmonogramów, nie wykonuj płatnych generacji obrazów przy próbie gotowości i nie zapisuj tokenów w plikach.

## Skrócony przebieg instalacji

1. Zlokalizuj istniejący katalog `Shared` bieżącej instancji OpenBot (w nim powstanie podkatalog `jarvis-workspace`).
2. Uruchom podgląd bez zapisu: `py -3 install_files.py --shared "<Shared>"` (lub `python3`). Zweryfikuj poprawność pakietu i ścieżkę docelową.
3. Zainstaluj strukturę i 55 skilli: `py -3 install_files.py --shared "<Shared>" --apply` (opcjonalnie `--claude`, jeśli użytkownik korzysta też z Claude Code).
4. Zweryfikuj zainstalowany folder narzędziami: `py -3 "<Shared>/jarvis-workspace/tools/check.py"`, `task.py check`, `fact.py check`.
5. Przeprowadź pełną konfigurację natywnych profili (16 ról z `manifest.json`), skilli ról i skanerów jakości, awatarów (`<Shared>/jarvis-workspace/avatars/<id>.png`), kanału **Sztab** (12 członków), sekcji **JARVIS Workspace**, tła **Black Dots** oraz próby gotowości zgodnie z dokładnymi krokami w [INSTALL.md](INSTALL.md).
