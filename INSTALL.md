# Instalacja przez agenta OpenBot

Instalacja jest inicjowana przez prośbę użytkownika w czacie. Korzystaj wyłącznie z udokumentowanych narzędzi OpenBot i szanuj karty zatwierdzeń. Dane w `manifest.json` oraz w tym dokumencie opisują zakres pakietu.

## 1. Sprawdź pakiet i zainstaluj wspólny folder

1. Pobierz wskazane repozytorium do nowego katalogu roboczego we własnym workspace. Zapisz identyfikator (SHA) pobranego commita i czytaj `SKILL.md`, `manifest.json`, `INSTALL.md` oraz `install_files.py` z dokładnie tej samej wersji.
2. Zlokalizuj istniejący katalog współdzielony (`Shared`) bieżącej instancji OpenBot na podstawie swojego kontekstu. W nim powstanie podkatalog `jarvis-workspace`.
3. Najpierw uruchom podgląd bez zapisu (wymagany Python 3.10+):
   `py -3 install_files.py --shared "<istniejący katalog Shared>" --summary-only`
   (na Linux/macOS użyj `python3`). Sprawdź, czy `"package": "valid"` oraz poprawną ścieżkę docelową.
4. Jeśli podgląd nie zgłasza konfliktu, uruchom instalację z `--apply`:
   `py -3 install_files.py --shared "<istniejący katalog Shared>" --apply`
   (dodaj `--claude`, jeśli użytkownik korzysta równolegle z Claude Code).
   - Status `preserved` oznacza plik wcześniej zmieniony przez użytkownika — **zachowaj go** i wypisz różnicę w raporcie.
   - Jeśli ścieżka jest zajęta przez niezwiązany projekt lub występuje konflikt katalogu, zatrzymaj się i poproś właściciela o decyzję.
5. Zweryfikuj zainstalowany folder lokalnymi narzędziami:
   - `py -3 "<Shared>/jarvis-workspace/tools/check.py"`
   - `py -3 "<Shared>/jarvis-workspace/tools/task.py" check`
   - `py -3 "<Shared>/jarvis-workspace/tools/fact.py" check`
6. Przeczytaj schematy narzędzi OpenBot: `list_agents`, `read_agent`, `create_agent`, `update_profile`, `add_agent_folders`, `list_models`, `list_local_skills`, `read_local_skill`, `create_skill`, `install_local_skill`, `list_sections`, `create_section`, `assign_agent_section`, `list_channels`, `create_channel`, `update_channel` oraz `set_backdrop`. Gdy dostawca nie udostępnia któregoś z nich, zgłoś konkretny brak i zachowaj wykonany postęp. Nigdy nie edytuj wewnętrznych baz danych OpenBot ręcznie.

## 2. Utwórz 16 profili, przypisz skille i ustaw awatary

1. **Rozpoznawanie istniejących profili:** zidentyfikuj agentów po znaczniku `marker` z `manifest.json` na początku opisu (odczytanego przez `read_agent`).
   - Przy dokładnie jednym zgodnym znaczniku użyj istniejącego profilu (nawet jeśli użytkownik zmienił mu nazwę); przy różnicy w opisie zgłoś ją do decyzji właściciela zamiast nadpisywać w ciemno.
   - Przy duplikatach znacznika lub zajętej nazwie bez znacznika zgłoś konflikt. Cudze, niezwiązane profile zostaw bez zmian.
2. **Tworzenie brakujących profili:** twórz role pojedynczo przez `create_agent` z użyciem `name`, `title`, `description` oraz `folders` wskazującym na `<Shared>/jarvis-workspace`.
   - Dla ról typu `team` odziedzicz model po agencie instalującym.
   - Dla narzędzi obrazowych (`kind: "image-tool"`, czyli `IMAGE GEMINI` i `IMAGE GPT`) sprawdź najpierw dostępność dostawcy z `providerHint` przez `list_models`. Jeśli jest dostępny z obsługą obrazów — użyj go; jeśli brakuje dostawcy, utwórz profil na modelu instalującym z informacją o trybie szkicu promptów i zgłoś to w raporcie. Nie testuj płatnej generacji w ramach odbioru.
   - Jako `initialMessage` podaj rolę z `manifest.json` i poproś nowego agenta o przeczytanie `<Shared>/jarvis-workspace/START_HERE.md` oraz swojej karty w `agents/<id>.md` i potwierdzenie gotowości.
   - Zapisz przypisane `nativeId` każdego profilu w `<Shared>/jarvis-workspace/registry.json`. Przy wznowieniu, jeśli istniejący profil nie ma dostępu do wspólnego folderu, dopisz go przez `add_agent_folders`.
3. **Rejestracja i przypisanie skilli (`list_local_skills` / `create_skill` / `install_local_skill`):**
   - Zarejestruj wszystkie **16 skilli ról** z katalogu `skills/jarvis-<id>/` (zapisuj ID i rewizję; w razie kolizji porównaj przez `read_local_skill` i zgłoś zamiast nadpisywać).
   - Zarejestruj również **3 skanery jakości** z `workspace-skills/humanizer-pl`, `workspace-skills/design-anti-slop` oraz `workspace-skills/video-pro`.
   - Przypisz każdemu z 16 profili jego własny skill `jarvis-<id>` oraz przypisane skanery/skille z pola `recommendedSkills` w `manifest.json` (sprawdź przez `read_agent`, że są zainstalowane i włączone; ręcznych wyłączeń użytkownika nie cofaj).
   - Pozostałe skille procesowe `workspace-*` są już gotowe w `<Shared>/jarvis-workspace/.agents/skills/` dla wszystkich agentów oraz przez `tools/route.py`.
4. **Awatary:** dla każdego nowo utworzonego profilu (lub istniejącego bez własnej ikony użytkownika) ustaw portret przez `update_profile`, przekazując trwałą ścieżkę `<Shared>/jarvis-workspace/avatars/<id>.png` w `avatarPath`. Potwierdź zapis w odpowiedzi narzędzia.

## 3. Kanał Sztab, sekcja, tło Black Dots i próba gotowości

1. **Kanał `Sztab`:** sprawdź `list_channels` (aktywne i archiwalne). Utwórz kanał `Sztab` z 12 członkami z `channelMembers` i identyfikatorem **Kierownika Jarvisa** w `leadAgentId`. Instrukcje kanału rozpocznij od `channelMarker` i dodaj: „Koordynator nadaje numer zadania w TASKS.md, przekazuje pracę specjaliście (max 3 naraz), kieruje wynik do Kontroli jakości (SENTINEL) przed oddaniem właścicielowi i trzyma wszystko w katalogu jarvis-workspace.”
   - Jeśli kanał z tym znacznikiem już istnieje, dołóż tylko brakujących członków przez `update_channel`. Kolizje lub archiwalny kanał zgłoś właścicielowi.
2. **Sekcja `JARVIS Workspace`:** użyj `list_sections`, utwórz brakującą sekcję `JARVIS Workspace` i przypisz nowe profile przez `assign_agent_section` (zachowaj ręczne przestawienia użytkownika przy wznowieniu).
3. **Tło `Black Dots`:** jeśli dostępne jest narzędzie `openbot.set_backdrop` i użytkownik nie ma własnego tła wymagającego zachowania, ustaw tło wideo z `<Shared>/jarvis-workspace/appearance/Black Dots.mp4` i wpisz nazwę wybranego pliku w `registry.json` (`backdrop`). Jeśli narzędzie nie jest dostępne, podaj ścieżkę oraz instrukcję z `appearance/README.md`.
4. **Próba gotowości (bez kosztów i bez działań zewnętrznych):**
   - Odczytaj ponownie `list_agents`, skille profili i skład kanału `Sztab`.
   - Zleć **Kierownikowi Jarvisowi** przekazanie bezpiecznego zadania próbnego do **Marketingu**: napisanie jednego szkicu posta dla fikcyjnej kawiarni Kłos (jedno wezwanie do działania, skan `humanizer-pl` z 0 blokerów, zapis w `output/DEMO-01/`), a potem przekazanie do **Kontroli jakości** (werdykt `pass` w `evidence/DEMO-01/verify.md` i paragon `tools/receipt.py DEMO-01 --file ...` w `evidence/DEMO-01/receipt.json` oraz wpis w `TASKS.md`).
   - Po zakończeniu sprawdź oba pliki i uruchom `py -3 "<Shared>/jarvis-workspace/tools/check.py"` oraz `task.py check`.
5. **Raport końcowy:** przekaż ścieżkę `<Shared>/jarvis-workspace`, zestawienie stanu folderu, 16 profili, skilli, kanału `Sztab`, sekcji, tła, wyniku próby gotowości oraz ewentualnych braków narzędzi/dostawców. Dopiero po udanym odbiorze zapytaj właściciela, czy chce dodać opcjonalne role z `OPTIONAL_AGENT.md` (`LEDGER`, `CARE`, `COACH`, `METRIC`).
