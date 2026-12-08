<p align="center"><img src="assets/readme/hero.png" alt="OpenBot Business Starter: 16 profili, 55 skilli, wspólna pamięć i kontrola jakości" width="100%"></p>

<h1 align="center">OpenBot Business Starter</h1>

<p align="center"><b>Kompletny zespół AI i wspólny workspace firmowy z jednego promptu w OpenBot.</b><br>16 profili z portretami, 55 skilli, 3 automatyczne skanery jakości, 9 narzędzi CLI, tło Black Dots i lokalny dashboard.</p>

<p align="center"><a href="#szybki-start-w-czacie-openbot">Szybki start</a> · <a href="#zespół-16-profili">Zespół (16)</a> · <a href="#architektura-wspólnego-workspace">Architektura</a> · <a href="#obieg-pracy-i-3-skanery-jakości">Skanery QA</a> · <a href="#wygląd-i-lokalny-dashboard">Wygląd i dashboard</a> · <a href="#co-sprawdzono">Status</a></p>

> Pakiet łączy gotowy zespół **JARVIS** z architekturą jednoźródłowego folderu z [aievolutionpl/agent-workspace](https://github.com/aievolutionpl/agent-workspace). Każda sesja i każde narzędzie AI (OpenBot, Codex, Claude Code, Gemini CLI, Cursor, Hermes) czyta dokładnie te same zadania, fakty, decyzje i dowody.

---

## Szybki start w czacie OpenBot

Wklej poniższy prompt w czacie lokalnego agenta OpenBot z dostępem do terminala i narzędzi zarządzania zespołem. Użyj konta, które może tworzyć profile i zatwierdzać dostęp do wspólnego folderu. Wymagany jest Python 3.10 lub nowszy.

```text
Zainstaluj OpenBot Business Starter z https://github.com/aievolutionpl/OpenBot-Business-Starter.
Otwórz SKILL.md, INSTALL.md i manifest.json z pobranego commita.
Skonfiguruj wspólny folder jarvis-workspace, zainstaluj 55 skilli, utwórz 16 profili z portretami,
kanał Sztab, sekcję JARVIS Workspace oraz tło Black Dots, a na końcu uruchom próbę gotowości.
Zachowaj istniejące pliki i profile użytkownika. Nie włączaj harmonogramów ani płatnych akcji bez zgody.
```

<p align="center"><img src="assets/readme/install-flow.svg" alt="Instalacja z jednego promptu w czterech krokach" width="100%"></p>

### Co dzieje się automatycznie po wklejeniu promptu

1. **Pobranie i podgląd bez ryzyka:** agent klonuje repozytorium do katalogu roboczego i uruchamia `install_files.py --shared "<Shared>"` w trybie podglądu (bez nadpisywania plików).
2. **Budowa `jarvis-workspace`:** flaga `--apply` (oraz opcjonalnie `--claude`) tworzy strukturę folderów, pamięć projektu, 9 skryptów CLI, dashboard i wszystkie **55 skilli** (`16` ról + `36` roboczych + `3` skanery jakości).
3. **Konfiguracja 16 profili OpenBot:** agent tworzy brakujące profile (istniejące wykrywa po znaczniku `marker`), wgrywa ich awatary, przypisuje dedykowane skille, zakłada kanał **Sztab** (12 głównych ról), sekcję **JARVIS Workspace** oraz ustawia tło **Black Dots**.
4. **Próba gotowości:** **Kierownik Jarvis** przekazuje testowe zadanie dla fikcyjnej kawiarni Kłos do **Marketingu**, a **Kontrola jakości** sprawdza efekt skanerem tekstu i wystawia werdykt z paragonem.

<details>
<summary>Instalacja samych plików z terminala (opcja ręczna)</summary>

```bash
git clone https://github.com/aievolutionpl/OpenBot-Business-Starter.git
cd OpenBot-Business-Starter
py -3 install_files.py --shared "/sciezka/do/OpenBot/Shared" --summary-only
py -3 install_files.py --shared "/sciezka/do/OpenBot/Shared" --apply
py -3 "/sciezka/do/OpenBot/Shared/jarvis-workspace/tools/check.py"
```

Sam skrypt zakłada cały folder `jarvis-workspace`, kopiuje wszystkie 55 skilli, 16 awatarów, tło `Black Dots` oraz dashboard. Tworzenie natywnych profili w OpenBot wymaga wywołania agenta z promptem powyżej.

</details>

---

## Zespół (16 profili)

Każdy profil ma własny portret w [assets/avatars/](assets/avatars/), kartę roli w `workspace/agents/` oraz dedykowany playbook w [skills/](skills/).

### Rdzeń zespołu w kanale Sztab (12 ról)

| Portret | Nazwa w OpenBot | Rola i specjalizacja | Playbook i skanery |
| :---: | --- | --- | --- |
| <img src="assets/avatars/jarvis.png" alt="Kierownik Jarvis" width="52"> | **Kierownik Jarvis**<br>`JARVIS` | Szef zmiany. Zamienia cel na zadania w `TASKS.md`, deleguje pracę (max 3 naraz) i odbiera wyniki po kontroli jakości. | `jarvis-jarvis` · `workspace-coordinate` |
| <img src="assets/avatars/atlas.png" alt="Programista" width="52"> | **Programista**<br>`ATLAS` | Aplikacje, strony WWW, skrypty, integracje, testy i diagnoza awarii CI. | `jarvis-atlas` · `design-anti-slop` |
| <img src="assets/avatars/nova.png" alt="Marketing" width="52"> | **Marketing**<br>`NOVA` | Przekaz marki, copywriting, posty, newslettery i strategie kampanii oparte na faktach. | `jarvis-nova` · `humanizer-pl` |
| <img src="assets/avatars/pixel.png" alt="Grafik" width="52"> | **Grafik**<br>`PIXEL` | Miniatury, kreacje reklamowe, banery, identyfikacja i ocena jakości wizualnej (próg 75/100). | `jarvis-pixel` · `design-anti-slop` |
| <img src="assets/avatars/vega.png" alt="Sprzedaż" width="52"> | **Sprzedaż**<br>`VEGA` | Kwalifikacja leadów, oferty handlowe, szkice follow-upów i plany testów reklam. | `jarvis-vega` · `humanizer-pl` |
| <img src="assets/avatars/orion.png" alt="Research i SEO" width="52"> | **Research i SEO**<br>`ORION` | Analiza rynku, konkurencja, audyty SEO i liczby potwierdzone adresem URL z datą. | `jarvis-orion` · `humanizer-pl` |
| <img src="assets/avatars/athena.png" alt="Wiedza firmy" width="52"> | **Wiedza firmy**<br>`ATHENA` | Fakty (`tools/fact.py`), decyzje, procedury SOP, FAQ i baza wiedzy marki. | `jarvis-athena` · `workspace-memory` |
| <img src="assets/avatars/echo.png" alt="Organizator" width="52"> | **Organizator**<br>`ECHO` | Przegląd poczty i kalendarza, priorytety dnia, kolizje terminów i szkice odpowiedzi. | `jarvis-echo` · `humanizer-pl` |
| <img src="assets/avatars/sentinel.png" alt="Kontrola jakości" width="52"> | **Kontrola jakości**<br>`SENTINEL` | Niezależna weryfikacja plików, faktów i bezpieczeństwa (`verify.md` + `receipt.json`). | `jarvis-sentinel` · wszystkie 3 skanery |
| <img src="assets/avatars/hermes.png" alt="Automatyzacje" width="52"> | **Automatyzacje**<br>`HERMES` | Procesy cykliczne i harmonogramy projektowane najpierw z testem na sucho. | `jarvis-hermes` · `workspace-automation-plan` |
| <img src="assets/avatars/motion.png" alt="Wideo" width="52"> | **Wideo**<br>`MOTION` | Rolki 9:16, YouTube Shorts, scenopisy z czasami, napisy SRT i lokalny montaż `ffmpeg`. | `jarvis-motion` · `video-pro` |
| <img src="assets/avatars/pulse.png" alt="Social media" width="52"> | **Social media**<br>`PULSE` | Kalendarz publikacji i dopasowanie gotowych wpisów pod YouTube, IG, FB i Discord. | `jarvis-pulse` · `humanizer-pl` |

### Dodatkowi specjaliści i narzędzia obrazowe (4 profile w sekcji JARVIS Workspace)

| Portret | Nazwa w OpenBot | Rola i specjalizacja | Playbook |
| :---: | --- | --- | --- |
| <img src="assets/avatars/design-3d.png" alt="Projektant 3D" width="52"> | **Projektant 3D**<br>`DESIGN-3D` | Modele, ikony, postacie i sceny 3D (Blender, GLB, STL) z weryfikacją geometrii i renderem podglądu. | `jarvis-design-3d` |
| <img src="assets/avatars/content-planner.png" alt="Content Planner" width="52"> | **Content Planner**<br>`CONTENT-PLANNER` | Briefy pod Google i odpowiedzi AI (SEO/GEO) ze słów kluczowych lub Search Console. | `jarvis-content-planner` |
| <img src="assets/avatars/image-gemini.png" alt="IMAGE GEMINI" width="52"> | **IMAGE GEMINI**<br>`IMAGE-GEMINI` | Narzędzie obrazowe generujące grafiki przez Gemini lub zwracające gotowy prompt i status. | `jarvis-image-gemini` |
| <img src="assets/avatars/image-gpt.png" alt="IMAGE GPT" width="52"> | **IMAGE GPT**<br>`IMAGE-GPT` | Narzędzie obrazowe generujące grafiki przez GPT Image lub zwracające gotowy prompt i status. | `jarvis-image-gpt` |

Po potwierdzeniu gotowości zespołu właściciel może włączyć opcjonalne role z [OPTIONAL_AGENT.md](workspace/OPTIONAL_AGENT.md) (np. `LEDGER` dla finansów, `CARE` dla wsparcia, `COACH` dla szkoleń, `METRIC` dla analityki).

---

## Architektura wspólnego workspace

<p align="center"><img src="assets/readme/architecture.svg" alt="Architektura wspólnego folderu jarvis-workspace" width="100%"></p>

Po instalacji powstaje katalog `<Shared>/jarvis-workspace/` o poniższej strukturze:

```text
jarvis-workspace/
├── AGENTS.md, CLAUDE.md, GEMINI.md   # Punkt wejścia i zasady dla każdego klienta AI
├── START_HERE.md, TEAM.md            # Przewodnik startowy i mapa 16 profili
├── ACTIVE_CONTEXT.md, TASKS.md       # Biezacy stan oraz tablica zadań z bramką QA
├── agents/                           # 16 kart ról (jarvis.md ... image-gpt.md)
├── skills/                           # 16 playbooków ról (jarvis-*)
├── .agents/skills/                   # 39 skilli (36 z agent-workspace + 3 skanery QA)
├── memory/                           # FACTS.md (indeks), DECISIONS.md, SOP.md, ACTIVITY.json
├── templates/                        # 7 szablonów (brief, zadanie, handoff, decyzja, raport)
├── projects/, output/, evidence/     # Briefy, wyniki i dowody pod jednym ID zadania
├── approvals/, workflows/, learning/ # Zgody właściciela, automaty i propozycje usprawnień
├── 3d/                               # Sceny i eksporty Projektanta 3D (.blend, .glb, .stl)
├── avatars/, appearance/             # 16 portretów PNG oraz tło Black Dots (MP4 + JPG)
├── tools/                            # 9 narzędzi CLI w czystym Pythonie
└── dashboard/                        # Lokalny podgląd zespołu w stylu Obsidian Glass
```

Obok katalogu `jarvis-workspace/` sam OpenBot utrzymuje w `Shared/` własne zasoby systemowe takie jak `Data/agent-data.db` oraz `Transfers/` na pliki przekazywane między agentami. Instalator pakietu nigdy ich nie modyfikuje ani nie usuwa.

### 9 lokalnych narzędzi CLI (`tools/`)

Wszystkie narzędzia korzystają wyłącznie ze standardowej biblioteki Pythona i nie wymagają instalacji zewnętrznych paczek:

| Narzędzie | Zadanie |
| --- | --- |
| `task.py` | Prowadzi tablicę `TASKS.md` (`add`, `set`, `list`, `next`, `check`) i blokuje status `Zrobione` bez ważnych dowodów. |
| `receipt.py` | Wystawia paragon `evidence/<ID>/receipt.json` z sumami SHA-256 plików i opcjonalnym testem URL. |
| `check.py` | Walk-test całego workspace: sprawdza linki względne, wejścia projektów, limity plików, luki dowodów i daty faktów. |
| `fact.py` | Zapisuje pojedyncze fakty ze źródłem i datą w `memory/facts/` i odświeża indeks `FACTS.md` bez sprzeczności. |
| `route.py` | Dwujęzyczny (PL/EN) router skilli roboczych w `.agents/skills/` z bezpiecznym trybem `--stdin --json`. |
| `team_route.py` | Dobiera najwłaściwszego specjalistę zespołu (w tym `design-3d` i `content-planner`) do krótkiego opisu zadania. |
| `publish_lock.py` | Blokada publikacji chroniąca przed równoległym nadpisaniem wdrożenia na tym samym celu. |
| `review.py` | Generuje raporty dzienne, tygodniowe oraz propozycje Dreaming z `memory/ACTIVITY.json`. |
| `index.py` | Buduje lekki indeks słów kluczowych z plików i faktów projektu. |

---

## Obieg pracy i 3 skanery jakości

<p align="center"><img src="assets/readme/workflow.svg" alt="Obieg pracy od Kierownika Jarvisa przez Specjalistów do Kontroli jakości" width="100%"></p>

Zanim **Kontrola jakości (`SENTINEL`)** dopuści pracę do zamknięcia i przekazania właścicielowi, pliki przechodzą automatyczne skanery z katalogu [workspace-skills/](workspace-skills/):

| Skaner | Kiedy działa | Co sprawdza i jaki jest próg |
| --- | --- | --- |
| **humanizer-pl** | Każdy tekst publiczny: posty, maile, oferty, strony, napisy wideo | `slop_check.py`: wyłapuje szablony AI, puste frazesy, kalki językowe i nadmiar myślników. Wymagane **0 blokerów**. |
| **design-anti-slop** | Strony WWW, landingi, komponenty UI, banery, miniatury | `design_slop_check.py` + `shots.py` (zrzuty 1440 / 768 / 390 px) oraz lista kontrolna. Wymagane **0 blokerów** i min. **75/100**. |
| **video-pro** | Rolki 9:16, YouTube Shorts, TikToki i krótkie wideo reklamowe | `video_qa.py`: kontrola formatu (1080×1920, H.264, głośność ok. -14 LUFS), bezpiecznej strefy napisów i płynności cięć. Wymagane **PASS**. |

---

## Wygląd i lokalny dashboard

<table>
  <tr>
    <td width="46%" valign="top">
      <img src="assets/appearance/Black Dots.jpg" alt="Podgląd tła Black Dots" width="100%">
    </td>
    <td valign="top">
      <h3>Tło Black Dots</h3>
      <p>Pakiet zawiera zapętlone bezdźwiękowe wideo <a href="assets/appearance/Black%20Dots.mp4">Black Dots.mp4</a> (20 s) oraz kadr statyczny <a href="assets/appearance/Black%20Dots.jpg">Black Dots.jpg</a> dla klientów mobilnych.</p>
      <p>Podczas instalacji agent ustawia tło na bieżącym urządzeniu przez narzędzie wyglądu OpenBot (o ile nie zastępuje prywatnego wyboru użytkownika) lub podaje prostą instrukcję z <a href="assets/appearance/README.md">appearance/README.md</a>.</p>
      <h3>Dashboard Obsidian Glass</h3>
      <p>Do wspólnego folderu trafia lekki, lokalny podgląd zespołu, skilli i postępu zadań w Node.js (zero zależności npm):</p>
      <pre><code>cd jarvis-workspace/dashboard
npm start</code></pre>
      <p>Po uruchomieniu otwórz <code>http://127.0.0.1:4173</code> w przeglądarce.</p>
    </td>
  </tr>
</table>

---

## Pierwsze zadanie próbne

Po zakończeniu instalacji przetestuj współpracę zespołu na bezpiecznym zadaniu bez żadnych kosztów i bez wychodzenia na zewnątrz:

> Poproś Marketing o przygotowanie jednego szkicu posta dla fikcyjnej kawiarni Kłos z jednym jasnym wezwaniem do działania i sprawdzeniem skanerem `humanizer-pl`. Niech Kontrola jakości zweryfikuje wynik, zapisze werdykt w `evidence/` i wystawi paragon w tablicy zadań.

## Zasady bezpieczeństwa

1. Żadna rola nie publikuje postów, nie wysyła maili, nie wdraża kodu na produkcję, nie usuwa plików ani nie uruchamia harmonogramów bez wyraźnej zgody właściciela w czacie.
2. Płatne generacje obrazów i wideo wymagają wcześniejszej wyceny oraz akceptacji w rozmowie. Narzędzia `IMAGE GEMINI` i `IMAGE GPT` działają jawnie w trybie promptów, gdy profil nie ma aktywnego generatora.
3. Hasła, tokeny i dane osobowe klientów pozostają poza folderem `jarvis-workspace` (w bezpiecznych ustawieniach OpenBot).

---

## Co sprawdzono

- Testy automatyczne (`python -m unittest discover -s tests -v`) sprawdzają spójność manifestu, format 55 skilli, obecność 16 osobnych portretów i tła `Black Dots`, idempotentną i współbieżną instalację plików, brak sekretów i twardych ścieżek użytkownika, działanie narzędzi CLI (`check.py`, `task.py`, `fact.py`, `route.py`, `team_route.py`, skanery `humanizer-pl` i `design-anti-slop`) oraz skanowanie 16 profili przez lokalny dashboard.
- Tekst `README.md` przechodzi skaner `slop_check.py` z wynikiem `0 blokerów`.
- Do przetestowania z właścicielem pozostaje utworzenie 16 natywnych profili i konfiguracja kanału **Sztab** z jednego promptu na czystej instancji OpenBot. Obsługa bezpośredniego importu repozytorium jako pluginu Marketplace pozostaje niepotwierdzona.
