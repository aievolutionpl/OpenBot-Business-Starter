# Instalacja przez agenta OpenBot

[English](INSTALL.md) · **Polski**

Właściciel zaczyna instalację prośbą w czacie, np. *„Zainstaluj ten plugin: https://github.com/aievolutionpl/OpenBot-Business-Starter”*. Korzystaj tylko z udokumentowanych narzędzi OpenBot i szanuj karty zatwierdzeń. Zakres pakietu wyznaczają `manifest.json` i ten przewodnik.

## 0. Wybierz język

- Domyślnie **angielski** (`en`). **Polski** (`pl`) wybierz, gdy właściciel pisze po polsku albo o to prosi.
- Przekaż wybór jako `--lang <en|pl>` do `install_files.py`.
- Przy `pl` bierz `name`, `title` i `description` każdego agenta z bloku `i18n.pl` w `manifest.json`, a nazwę kanału z `i18n.pl.channel` (`Sztab`). Przy `en` używaj pól głównych (kanał `HQ`).

## 1. Sprawdź pakiet i zainstaluj wspólny folder

1. Sklonuj repozytorium do nowego folderu **we własnym workspace** (dalej `<clone>`). Zapisz SHA commita i czytaj `SKILL.md`, `manifest.json`, `INSTALL.md` oraz `install_files.py` z tego samego commita.
2. Znajdź istniejący folder współdzielony (`Shared`) tej instancji OpenBot. W nim powstanie `jarvis-workspace`.
3. Najpierw podgląd bez zapisu (Python 3.10+):
   `py -3 install_files.py --shared "<Shared>" --lang pl --summary-only`
   (`python3` na Linux i macOS). Oczekuj `"package": "valid"` i poprawnej ścieżki.
4. Bez konfliktów zainstaluj:
   `py -3 install_files.py --shared "<Shared>" --lang pl --apply`
   (dodaj `--claude`, gdy właściciel używa też Claude Code).
   - `preserved` oznacza plik zmieniony wcześniej przez właściciela: **zostaw go** i wypisz w raporcie.
   - Gdy ścieżka należy do innego projektu albo pojawia się konflikt folderu, zatrzymaj się i zapytaj właściciela.
5. Sprawdź zainstalowany folder:
   - `py -3 "<Shared>/jarvis-workspace/tools/check.py"`
   - `py -3 "<Shared>/jarvis-workspace/tools/task.py" check`
   - `py -3 "<Shared>/jarvis-workspace/tools/fact.py" check`
6. Wczytaj schematy narzędzi OpenBot: `list_agents`, `read_agent`, `create_agent`, `update_profile`, `add_agent_folders`, `list_models`, `list_local_skills`, `read_local_skill`, `create_skill`, `install_local_skill`, `list_sections`, `create_section`, `assign_agent_section`, `list_channels`, `create_channel`, `update_channel`, `set_backdrop`. Gdy któregoś brakuje, zgłoś dokładnie którego i zachowaj postęp. Nigdy nie edytuj ręcznie wewnętrznych baz OpenBot.

## 2. Utwórz 16 profili, przypisz skille, ustaw awatary

1. **Istniejące profile** rozpoznawaj po `marker` z `manifest.json` na początku opisu (`read_agent`).
   - Dokładnie jedno trafienie: użyj go, nawet jeśli właściciel zmienił nazwę. Różnicę w opisie zgłoś do decyzji zamiast nadpisywać.
   - Zdublowany znacznik albo zajęta nazwa bez znacznika: zgłoś konflikt. Niezwiązanych profili nie ruszaj.
2. **Brakujące profile** twórz pojedynczo przez `create_agent` z `name`, `title`, `description` z `i18n.pl` oraz `folders` = `<Shared>/jarvis-workspace`.
   - Role `kind: "team"` dziedziczą model agenta instalującego.
   - Narzędzia obrazowe (`kind: "image-tool"`: Image Gemini i Image GPT): sprawdź dostawcę z `providerHint` przez `list_models`. Jeśli jest i obsługuje obrazy, użyj go. Jeśli nie, utwórz profil na modelu instalującym w trybie szkicu promptów i zaznacz to w raporcie. Nie testuj płatnej generacji.
   - **Od razu ustaw portret**, zanim utworzysz kolejny profil: `update_profile` z `avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png` (zob. krok 4). Profil nie jest gotowy, dopóki awatar nie jest potwierdzony.
   - Jako `initialMessage` podaj rolę z `manifest.json` i poproś agenta o przeczytanie `<Shared>/jarvis-workspace/START_HERE.md` oraz karty `agents/<id>.md`, a potem o potwierdzenie gotowości.
   - Zapisz `nativeId` każdego profilu w `<Shared>/jarvis-workspace/registry.json`. Przy wznowieniu dopisz folder współdzielony przez `add_agent_folders`, jeśli go brakuje.
3. **Rejestracja i przypisanie skilli** (`list_local_skills`, `create_skill`, `install_local_skill`):
   - `create_skill` czyta ścieżkę **z twojego workspace**, więc dla **16 skilli ról** użyj `<clone>/locales/pl/skills/jarvis-<id>/` (wersja angielska: `<clone>/skills/jarvis-<id>/`). Zapisz ID i rewizję. Przy kolizji nazw porównaj przez `read_local_skill` i zgłoś zamiast nadpisywać.
   - Zarejestruj **3 skanery jakości** z `<clone>/workspace-skills/humanizer-pl`, `design-anti-slop` i `video-pro`.
   - Każdemu z 16 profili przypisz jego skill `jarvis-<id>` oraz zarejestrowane pozycje z `recommendedSkills`. Sprawdź przez `read_agent`, że są zainstalowane i włączone. Nie włączaj ponownie skilli wyłączonych przez właściciela.
   - Pozostałe skille procesowe `workspace-*` są już dostępne dla wszystkich w `<Shared>/jarvis-workspace/.agents/skills/` i przez `tools/route.py`.
4. **Awatary (każdy profil dostaje portret z repozytorium):** 26 portretów leży w `assets/avatars/<id>.png` (pole `avatar` w manifeście), a instalator kopiuje je do `<Shared>/jarvis-workspace/avatars/<id>.png`. Dla każdego nowego profilu (albo istniejącego bez własnej ikony):
   - wywołaj `update_profile` z `avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png` (kwadratowy PNG, poniżej 512 KB);
   - jeśli narzędzie odrzuci tę ścieżkę (np. czyta tylko z Twojego workspace, jak `create_skill`), ponów raz z `<clone>/assets/avatars/<id>.png`; oba pliki są identyczne;
   - potwierdź przez `read_agent`, że profil ma awatar. Nigdy nie generuj, nie pobieraj ani nie podmieniaj obrazu; jeśli obie ścieżki zawiodą, zapisz profil i dokładny błąd do raportu końcowego.
   - Zachowaj własną ikonę właściciela, jeśli profil już ją ma.

## 3. Kanał, sekcja, tło i próba gotowości

1. **Kanał `Sztab`:** sprawdź `list_channels` (aktywne i archiwalne). Utwórz kanał z 12 członkami z `channelMembers` i ID **Kierownika zespołu** jako `leadAgentId`. Instrukcje kanału zacznij od `channelMarker` i dodaj: „Kierownik zespołu nadaje numer zadania w TASKS.md, przekazuje pracę jednemu specjaliście (max 3 naraz), kieruje wynik do Kontroli jakości (SENTINEL), zanim zobaczy go właściciel, i trzyma wszystko w folderze jarvis-workspace.”
   - Gdy kanał z tym znacznikiem już istnieje, dodaj tylko brakujących członków przez `update_channel`. Kolizje i kanał archiwalny zgłoś właścicielowi.
2. **Sekcja `JARVIS Workspace`:** `list_sections`, utwórz brakującą sekcję i przypisz nowe profile przez `assign_agent_section`. Przy wznowieniu zachowaj ręczny układ właściciela.
3. **Tło `Black Dots`:** gdy dostępne jest `openbot.set_backdrop`, a właściciel nie ma własnego tła do zachowania, wywołaj je z:
   - `html`: pełna treść `<Shared>/jarvis-workspace/appearance/black-dots.html` (samodzielna animowana strona HTML; narzędzie przyjmuje HTML, nie ścieżkę wideo),
   - `title`: `Black Dots`,
   - `bubbles`: `manifest.json` → `backdrop.bubbles`.
   Wpisz `Black Dots` w `registry.json` (`backdrop`). Bez narzędzia wskaż właścicielowi `appearance/README.md` (ręczne wgranie `Black Dots.mp4`).
4. **Próba gotowości (bez kosztów i bez działań zewnętrznych):**
   - Odczytaj ponownie `list_agents`, skille profili, skład kanału i **awatar każdego profilu** (`read_agent`): oczekiwane 16/16 (plus po jednym na każdego później dodanego agenta opcjonalnego). Brakujący portret ustaw teraz jak w kroku 2.4.
   - Poproś **Kierownika zespołu** o przekazanie bezpiecznego zadania **Marketingowi**: jeden szkic posta dla fikcyjnej kawiarni Kłos (jedno wezwanie do działania, skan `humanizer-pl` z 0 blokerów, zapis w `output/DEMO-01/`). Potem **Kontrola jakości** wpisuje `pass` w `evidence/DEMO-01/verify.md`, uruchamia `tools/receipt.py DEMO-01 --file ...` i zamyka zadanie w `TASKS.md`.
   - Na koniec ponownie `py -3 "<Shared>/jarvis-workspace/tools/check.py"` i `task.py check`.
5. **Raport końcowy:** ścieżka `<Shared>/jarvis-workspace`, stan folderu, 16 profili, awatary (`16/16` albo profile bez portretu i powód), skille, kanał, sekcja, tło, wynik próby i ewentualne braki narzędzi lub dostawców.

## 4. Dopasuj zespół do właściciela (po udanej próbie gotowości)

1. **Trzy pytania**, z odpowiedziami słowami właściciela: co firma sprzedaje, komu i gdzie; co co tydzień zabiera najwięcej czasu; co ma być lepsze za 90 dni. Jeśli chce od razu dodać swoją firmę, zapytaj też o stronę i zgodę na grzeczny crawl.
2. **Dopasowanie:** `py -3 "<Shared>/jarvis-workspace/tools/team_fit.py" "<odpowiedzi>"`. Wypisuje pasujących agentów opcjonalnych ze słowami, które usłyszało, z `packs/catalog.json`: pakiet **Web Studio** (`BRIEF`, `FRAME`, `CRAFT`, `STACK`, `LAUNCH`) dla studiów stron i sklepów, pakiet **Business Ops** (`CARE`, `LEDGER`, `METRIC`, `TALENT`, `LOCAL`) do prowadzenia małej firmy. Niczego nie tworzy.
3. **Proponuj, nie naciskaj:** pokaż propozycje z jednym zdaniem uzasadnienia i pozwól właścicielowi wybrać całe pakiety, pojedynczych agentów albo nikogo. Agentów twórz dopiero po wyraźnym „tak”, według `packs/<pakiet>/README.md` (profil, skill roli, polecane skille, portret potwierdzony przez `read_agent`, karta skopiowana do `agents/<id>.md`).
4. **Dodaj firmę**, gdy właściciel się zgodzi: `py -3 tools/client.py add "<Firma>" --url <strona> --about "<odpowiedzi>"` (`--crawl` tylko za jego zgodą). Propozycja zapisuje się w `projects/<slug>/CLIENT.md` i odświeża po każdym audycie (`tools/client.py fit <slug>`).
5. Dopisz do raportu końcowego, których agentów opcjonalnych zaproponowano, których wybrał właściciel i ich awatary (na przykład `LOCAL 1/1`).
