<p align="center"><img src="assets/readme/hero.pl.png" alt="OpenBot Business Starter: jeden link, cała firma AI. 16 agentów + 10 opcjonalnych, 91 skilli, bramka jakości." width="100%"></p>

<p align="center"><a href="README.md"><img alt="English description: read in English" src="assets/readme/buttons/read-english.svg" height="40"></a></p>

<h1 align="center">OpenBot Business Starter</h1>

<p align="center"><b>Pierwszy plugin do <a href="https://openbot.run">OpenBot</a>. Wklejasz jeden link i masz całą firmę gotową do pracy.</b><br>16 agentów z portretami, dwa opcjonalne pakiety po 5 agentów dobierane do Twojej firmy (Web Studio, Business Ops), 91 skilli, 3 automatyczne skanery jakości, wspólna pamięć, 11 narzędzi CLI, lokalny dashboard i tło Black Dots. Domyślnie po angielsku, polski wbudowany.</p>

<p align="center">
  <a href="https://openbot.run"><img alt="Dla OpenBot" src="assets/readme/badges/openbot.pl.svg"></a>
  <a href="CHANGELOG.md"><img alt="Wersja 1.6.0" src="assets/readme/badges/version.pl.svg"></a>
  <img alt="16 agentów + 10 opcjonalnych" src="assets/readme/badges/agents.pl.svg">
  <img alt="91 skilli" src="assets/readme/badges/skills.pl.svg">
  <img alt="Języki EN i PL" src="assets/readme/badges/languages.pl.svg">
  <a href="LICENSE"><img alt="Licencja MIT" src="assets/readme/badges/license.pl.svg"></a>
</p>

<p align="center"><a href="#szybki-start">Szybki start</a> · <a href="#zespół-16-agentów">Zespół</a> · <a href="#architektura">Architektura</a> · <a href="#przepływ-pracy-i-bramka-jakości">Bramka jakości</a> · <a href="#języki">Języki</a> · <a href="#wygląd-i-dashboard">Wygląd</a> · <a href="#status">Status</a> · <a href="#linki">Linki</a></p>

---

## Co to jest?

Ręczne ustawienie zespołu agentów AI zajmuje całe popołudnie: profile, instrukcje, skille, wspólny folder, kanał, zasady kto za co odpowiada. To repo robi to za Ciebie.

Wklejasz do czatu OpenBot **jeden prompt z linkiem do tego repo**. Twój agent czyta [SKILL.md](SKILL.md), uruchamia instalator i stawia kompletną firmę AI:

- **16 specjalistów** (kierownik, programista, marketing, grafik, sprzedaż, research, wideo, kontrola jakości i inni), każdy z portretem, kartą roli i własnym playbookiem
- **jeden wspólny workspace**, który czyta każdy agent: tablica zadań, pamięć firmy, decyzje, wyniki i dowody
- **bramkę jakości**: nic nie jest „Gotowe”, dopóki Kontrola jakości tego nie sprawdzi i nie powstanie paragon
- **twarde zasady bezpieczeństwa**: żadnych publikacji, wysyłek, wydatków ani harmonogramów bez Twojej zgody w czacie

Bazuje na jednofolderowej architekturze [aievolutionpl/agent-workspace](https://github.com/aievolutionpl/agent-workspace), więc OpenBot, Codex, Claude Code, Gemini CLI, Cursor i Hermes czytają te same zadania, fakty i dowody.

> **O słowie „plugin”:** OpenBot nie ma jeszcze importu repozytoriów GitHub jednym kliknięciem (stan na dziś niepotwierdzony). „Plugin” oznacza tu repo, które Twój agent instaluje z jednego promptu w czacie, korzystając z `SKILL.md`, `INSTALL.pl.md` i `manifest.json`.

---

## Szybki start

Wklej to do czatu lokalnego agenta OpenBot (potrzebuje dostępu do terminala i narzędzi do zarządzania zespołem; Python 3.10+):

```text
Zainstaluj plugin OpenBot Business Starter z https://github.com/aievolutionpl/OpenBot-Business-Starter.
Przeczytaj SKILL.md, INSTALL.pl.md i manifest.json z pobranego commita. Użyj wersji polskiej (--lang pl).
Przygotuj wspólny folder jarvis-workspace, zainstaluj 91 skilli, utwórz 16 agentów z portretami,
kanał Sztab, sekcję JARVIS Workspace i tło Black Dots, a potem uruchom test gotowości.
Potem zadaj mi trzy pytania o moją firmę i zaproponuj, którzy agenci opcjonalni pasują.
Zachowaj moje istniejące pliki i profile. Żadnych harmonogramów ani płatnych akcji bez mojej zgody.
```

<p align="center"><img src="assets/readme/install-flow.pl.svg" alt="Instalacja jednym promptem w czterech krokach" width="100%"></p>

### Co dzieje się po wklejeniu

1. **Bezpieczny podgląd.** Agent klonuje repo do swojego workspace'u i uruchamia `install_files.py --shared "<Shared>" --lang pl` na sucho. Nic jeszcze nie jest zapisywane.
2. **Wspólny folder.** Z `--apply` (i `--claude`, jeśli używasz też Claude Code) tworzy `jarvis-workspace`: strukturę folderów, pamięć, 11 narzędzi CLI, dashboard i wszystkie **91 skilli** (26 playbooków ról + 62 skille procesowe + 3 skanery QA).
3. **16 agentów OpenBot.** Tworzy brakujące profile (istniejące rozpoznaje po `marker`), wgrywa portrety, podpina skille, zakłada kanał **Sztab** (12 ról głównych) i sekcję **JARVIS Workspace** oraz ustawia tło **Black Dots**.
4. **Test gotowości.** **Kierownik zespołu** zleca **Marketingowi** bezpieczne zadanie próbne (szkic posta dla fikcyjnej kawiarni Kłos). **Kontrola jakości** sprawdza je skanerem tekstu i zamyka paragonem. Dostajesz raport z dowodami.

<details>
<summary><b>Instalacja samych plików z terminala</b></summary>

```bash
git clone https://github.com/aievolutionpl/OpenBot-Business-Starter.git
cd OpenBot-Business-Starter
py -3 install_files.py --shared "/sciezka/do/OpenBot/Shared" --lang pl --summary-only   # na sucho
py -3 install_files.py --shared "/sciezka/do/OpenBot/Shared" --lang pl --apply          # instalacja
py -3 "/sciezka/do/OpenBot/Shared/jarvis-workspace/tools/check.py"
```

Na Linuksie i macOS użyj `python3`. Skrypt buduje cały folder `jarvis-workspace` ze skillami, portretami, tłem i dashboardem. Natywnych agentów OpenBot nadal tworzy prompt w czacie.

</details>

---

## Zespół (16 agentów)

Każdy agent ma portret w [assets/avatars/](assets/avatars/), kartę roli w [locales/pl/workspace/agents/](locales/pl/workspace/agents/) i własny playbook w [locales/pl/skills/](locales/pl/skills/).

### Zespół główny w kanale Sztab (12)

| | Agent | Czym się zajmuje | Playbook i skanery |
| :---: | --- | --- | --- |
| <img src="assets/avatars/jarvis.png" alt="Kierownik zespołu" width="52"> | **Kierownik zespołu**<br>`JARVIS` | Prowadzi zmianę. Zamienia Twój cel na zadania w `TASKS.md`, deleguje (maks. 3 naraz) i oddaje wyniki po QA. | `jarvis-jarvis` · `workspace-coordinate` |
| <img src="assets/avatars/atlas.png" alt="Programista" width="52"> | **Programista**<br>`ATLAS` | Aplikacje, strony, skrypty, integracje, testy i naprawy CI. | `jarvis-atlas` · `design-anti-slop` |
| <img src="assets/avatars/nova.png" alt="Marketing" width="52"> | **Marketing**<br>`NOVA` | Przekaz marki, teksty, posty, newslettery i kampanie oparte na potwierdzonych faktach. | `jarvis-nova` · `humanizer-pl` · `workspace-humanizer` |
| <img src="assets/avatars/pixel.png" alt="Grafik" width="52"> | **Grafik**<br>`PIXEL` | Miniatury, kreacje reklamowe, banery, materiały marki i wizualne QA (wynik min. 75/100). | `jarvis-pixel` · `design-anti-slop` |
| <img src="assets/avatars/vega.png" alt="Sprzedaż" width="52"> | **Sprzedaż**<br>`VEGA` | Kwalifikacja leadów, oferty, szkice follow-upów i plany testów reklam. | `jarvis-vega` · `workspace-meta-ads` |
| <img src="assets/avatars/orion.png" alt="Research i SEO" width="52"> | **Research i SEO**<br>`ORION` | Analiza rynku i konkurencji, audyty SEO, liczby poparte datowanym URL. | `jarvis-orion` · `workspace-seo` |
| <img src="assets/avatars/athena.png" alt="Wiedza firmy" width="52"> | **Wiedza firmy**<br>`ATHENA` | Fakty (`tools/fact.py`), decyzje, procedury, FAQ i baza wiedzy marki. | `jarvis-athena` · `workspace-memory` |
| <img src="assets/avatars/echo.png" alt="Organizator" width="52"> | **Organizator**<br>`ECHO` | Przegląd poczty i kalendarza, priorytety dnia, kolizje terminów i szkice odpowiedzi. | `jarvis-echo` · `workspace-report` |
| <img src="assets/avatars/sentinel.png" alt="Kontrola jakości" width="52"> | **Kontrola jakości**<br>`SENTINEL` | Niezależne sprawdzanie plików, faktów i bezpieczeństwa (`verify.md` + `receipt.json`). | `jarvis-sentinel` · wszystkie 3 skanery |
| <img src="assets/avatars/hermes.png" alt="Automatyzacje" width="52"> | **Automatyzacje**<br>`HERMES` | Procesy cykliczne i harmonogramy, zawsze najpierw z próbą na sucho. | `jarvis-hermes` · `workspace-automation-plan` |
| <img src="assets/avatars/motion.png" alt="Wideo" width="52"> | **Wideo**<br>`MOTION` | Rolki 9:16, Shorts, scenariusze z czasami, napisy SRT i lokalny montaż w `ffmpeg`. | `jarvis-motion` · `video-pro` |
| <img src="assets/avatars/pulse.png" alt="Social media" width="52"> | **Social media**<br>`PULSE` | Kalendarz treści i posty gotowe pod YouTube, Instagram, Facebook i Discord. | `jarvis-pulse` · `workspace-social-content` |

### Dodatkowi specjaliści i narzędzia obrazowe (4, w sekcji JARVIS Workspace)

| | Agent | Czym się zajmuje | Playbook |
| :---: | --- | --- | --- |
| <img src="assets/avatars/design-3d.png" alt="Projektant 3D" width="52"> | **Projektant 3D**<br>`DESIGN-3D` | Filmy, ikony, postacie i sceny 3D (Blender, GLB, STL) z kontrolą geometrii i renderami podglądu. | `jarvis-design-3d` |
| <img src="assets/avatars/content-planner.png" alt="Planer treści" width="52"> | **Planer treści**<br>`CONTENT-PLANNER` | Briefy treści pod Google i odpowiedzi AI (SEO/GEO) z fraz lub Search Console. | `jarvis-content-planner` |
| <img src="assets/avatars/image-gemini.png" alt="Image Gemini" width="52"> | **Image Gemini**<br>`IMAGE-GEMINI` | Narzędzie obrazowe na Gemini. Zwraca obraz albo gotowy prompt i status, gdy generator nie jest podłączony. | `jarvis-image-gemini` |
| <img src="assets/avatars/image-gpt.png" alt="Image GPT" width="52"> | **Image GPT**<br>`IMAGE-GPT` | Narzędzie obrazowe na GPT Image. Zwraca obraz albo gotowy prompt i status, gdy generator nie jest podłączony. | `jarvis-image-gpt` |

### Opcjonalny pakiet Web Studio (5, tworzony tylko na Twoją prośbę)

Dla firmy, która buduje strony i sklepy internetowe. Domyślnie wyłączony; zobacz [przewodnik pakietu](locales/pl/workspace/packs/web-studio/README.md).

| | Agent | Co robi | Playbook i testy |
| :---: | --- | --- | --- |
| <img src="assets/avatars/brief.png" alt="Opiekun klienta" width="52"> | **Opiekun klienta**<br>`BRIEF` | Rozpoznanie, jasny brief, oferta w trzech wariantach (nigdy nie wysyła jej sam) i przekazanie klientowi. | `jarvis-brief` · `web-discovery-brief` |
| <img src="assets/avatars/frame.png" alt="Architekt UX" width="52"> | **Architekt UX**<br>`FRAME` | Mapa strony, ścieżki użytkownika, szare makiety i teksty, które sprzedają. | `jarvis-frame` · `web-sitemap-wireframe` |
| <img src="assets/avatars/craft.png" alt="Frontend developer" width="52"> | **Frontend developer**<br>`CRAFT` | Szybkie, dostępne i responsywne strony z zatwierdzonego projektu. | `jarvis-craft` · `a11y_check.py` · `perf_budget.py` |
| <img src="assets/avatars/stack.png" alt="Specjalista CMS i sklepów" width="52"> | **Specjalista CMS i sklepów**<br>`STACK` | WordPress, WooCommerce, Shopify lub Webflow, najpierw na kopii testowej. | `jarvis-stack` · `secrets_scan.py` |
| <img src="assets/avatars/launch.png" alt="Start i wydajność" width="52"> | **Start i wydajność**<br>`LAUNCH` | Lista startowa, podstawy SEO i szybkość; start dopiero po Twojej zgodzie. | `jarvis-launch` · `launch_check.py` |

Przepływ: `BRIEF → FRAME → PIXEL → CRAFT lub STACK → SENTINEL → LAUNCH → BRIEF`.

### Opcjonalny pakiet Business Ops (5, tworzony tylko na Twoją prośbę)

Do codziennego prowadzenia małej firmy: klienci, pieniądze, liczby, ludzie i lokalna mapa. Domyślnie wyłączony; zobacz [przewodnik pakietu](locales/pl/workspace/packs/business-ops/README.md).

| | Agent | Co robi | Playbook i testy |
| :---: | --- | --- | --- |
| <img src="assets/avatars/care.png" alt="Obsługa klienta" width="52"> | **Obsługa klienta**<br>`CARE` | Szkice odpowiedzi według pilności, FAQ, playbook odpowiedzi i brief chatbota. Cierpliwa i ciepła; sama niczego nie wysyła. | `jarvis-care` · `customer-care` |
| <img src="assets/avatars/ledger.png" alt="Analityk finansów" width="52"> | **Analityk finansów**<br>`LEDGER` | Miesięczne przychody, koszty, zysk i marża z Twoich eksportów CSV oraz jedna zmiana, która ma znaczenie. Tylko odczyt. | `jarvis-ledger` · `numbers.py` |
| <img src="assets/avatars/metric.png" alt="Analityk KPI" width="52"> | **Analityk KPI**<br>`METRIC` | Mała, uczciwa tablica KPI, lejki i konwersje oraz jeden test do każdego wniosku. | `jarvis-metric` · `numbers.py --kpi` |
| <img src="assets/avatars/talent.png" alt="Rekruter" width="52"> | **Rekruter**<br>`TALENT` | Profil roli, uczciwe ogłoszenie, arkusz ocen, ustrukturyzowane rozmowy i plan pierwszego tygodnia. Bez danych kandydatów. | `jarvis-talent` · `hiring-kit` |
| <img src="assets/avatars/local.png" alt="Lokalnie i opinie" width="52"> | **Lokalnie i opinie**<br>`LOCAL` | Lista kontrolna Profilu Firmy w Google, spójne wizytówki, spokojne odpowiedzi na opinie i lokalne posty. | `jarvis-local` · `local-presence` |

**Którzy agenci pasują do Ciebie?** Po instalacji agent zadaje trzy pytania (co sprzedajesz, co zjada Ci tydzień, co ma być lepsze za 90 dni) i uruchamia `tools/team_fit.py`, które dopasowuje odpowiedzi do pakietów i mówi dlaczego. Nic nie powstaje bez Twojego „tak”. Dla dołączanej firmy `tools/client.py add --about "..."` i `client.py fit <slug>` zapisują propozycję na jej karcie klienta. Możesz też dodać własne role z [OPTIONAL_AGENT.md](locales/pl/workspace/OPTIONAL_AGENT.md).

### Skille studyjne od AI Evolution (6)

Sześć pełnych skilli z naszych repozytoriów trafia do `.agents/skills/` razem z materiałami i skryptami. Każda rola ma je na swojej karcie i w tabeli „Który skill kiedy”.

| Skill | Co daje | Kto używa |
| --- | --- | --- |
| [`meta-ads-designer`](workspace-skills/meta-ads-designer/SKILL.md) | Reżyseria, prompty i kontrola grafik reklamowych | Sprzedaż, Marketing, Grafik, Social media, Image Gemini, Image GPT |
| [`agent-design-taste`](workspace-skills/agent-design-taste/SKILL.md) | 17 stylów projektowych z tokenami, renderem i oceną | Grafik, Programista, Kontrola jakości, Web Studio |
| [`company-brain-builder`](workspace-skills/company-brain-builder/SKILL.md) | Silnik, który zamienia stronę firmy w bazę wiedzy o firmie | Wiedza firmy, Research i SEO, Marketing, Sprzedaż, Planer treści, Opiekun klienta |
| [`epic-motion-sites`](workspace-skills/epic-motion-sites/SKILL.md) | Animowane strony produktów w stylu nagradzanych serwisów, w jednym pliku HTML | Programista, Wideo, Projektant 3D, Frontend developer |
| [`cyber-defense`](workspace-skills/cyber-defense/SKILL.md) | Defensywne przeglądy bezpieczeństwa z lokalnym CLI do dowodów | Kontrola jakości, Automatyzacje, Programista, Start i wydajność |
| [`creative-director`](workspace-skills/creative-director/SKILL.md) | Reżyseria i przegląd filmów motion oraz animowanych interfejsów | Wideo, Social media, Projektant 3D |

**Kierownik zespołu** ma też [`find-skills`](workspace-skills/find-skills/SKILL.md) z [vercel-labs/skills](https://github.com/vercel-labs/skills). Gdy żaden dołączony skill nie pasuje, szuka na [skills.sh](https://skills.sh/) i proponuje sprawdzoną listę. Nic nie instaluje się bez Twojej zgody.

---

## Architektura

<p align="center"><img src="assets/readme/architecture.pl.svg" alt="Architektura wspólnego folderu jarvis-workspace" width="100%"></p>

Instalacja tworzy `<Shared>/jarvis-workspace/`:

```text
jarvis-workspace/
├── AGENTS.md, CLAUDE.md, GEMINI.md   # Punkt wejścia i zasady dla każdego klienta AI
├── START_HERE.md, TEAM.md            # Przewodnik właściciela i mapa 16 agentów
├── ACTIVE_CONTEXT.md, TASKS.md       # Bieżący stan i tablica zadań z bramką QA
├── agents/                           # 16 kart ról (jarvis.md ... image-gpt.md)
├── skills/                           # 26 playbooków ról (16 + 5 Web Studio + 5 Business Ops)
├── .agents/skills/                   # 65 skilli (62 procesowe + 3 skanery QA)
├── memory/                           # FACTS.md (indeks), DECISIONS.md, SOP.md, ACTIVITY.json
├── templates/                        # Szablony briefu, zadania, przekazania, decyzji i raportu
├── projects/, output/, evidence/     # Briefy, wyniki i dowody pod jednym ID zadania
├── approvals/, workflows/, learning/ # Zgody właściciela, automatyzacje i pomysły na ulepszenia
├── 3d/                               # Sceny i eksporty Projektanta 3D (.blend, .glb, .stl)
├── avatars/, appearance/             # 16 portretów PNG i tło Black Dots
├── tools/                            # 11 narzędzi CLI w czystym Pythonie
└── dashboard/                        # Lokalny podgląd zespołu
```

OpenBot trzyma obok w `Shared/` własne pliki systemowe (np. `Data/` i `Transfers/`). Instalator ich nie rusza.

### 11 lokalnych narzędzi CLI (`tools/`)

Wszystkie korzystają wyłącznie z biblioteki standardowej Pythona.

| Narzędzie | Co robi |
| --- | --- |
| `task.py` | Prowadzi tablicę `TASKS.md` (`add`, `set`, `list`, `next`, `check`) i odmawia `done` bez poprawnego dowodu. Obsługuje tablice po angielsku i po polsku. |
| `receipt.py` | Zapisuje `evidence/<ID>/receipt.json` z hashami SHA-256 plików i opcjonalnym sprawdzeniem URL. |
| `check.py` | Test całego workspace'u: linki względne, wejścia projektów, limity plików, luki w dowodach i daty faktów. |
| `fact.py` | Zapisuje pojedyncze fakty ze źródłem i datą w `memory/facts/` i odświeża indeks `FACTS.md` bez sprzeczności. |
| `route.py` | Dwujęzyczny (EN/PL) router wybierający właściwy skill procesowy z `.agents/skills/`, z bezpiecznym trybem `--stdin --json`. |
| `team_route.py` | Wybiera najlepszego specjalistę do krótkiego opisu zadania. |
| `publish_lock.py` | Blokada publikacji, żeby dwóch agentów nie nadpisało tego samego celu wdrożenia. |
| `review.py` | Raporty dzienne i tygodniowe oraz propozycje ulepszeń z `memory/ACTIVITY.json`. |
| `index.py` | Buduje lekki indeks słów kluczowych z plików projektów i faktów. |
| `client.py` | Dołącza firmę do workspace: tworzy `projects/<slug>/` (karta, kontrakt, brief, `reference/`, `assets/`, `brain/`), zakłada zadanie audytu, uruchamia audyt mózgu firmy (capture, validate, build, score) i wypisuje dokładną listę plików dla każdego subagenta (`context <slug> --role <rola>`). |
| `team_fit.py` | Dopasowuje potrzeby firmy (słowa właściciela, brief albo mózg firmy) do agentów opcjonalnych z `packs/catalog.json` i podaje usłyszane słowa jako powód. Tylko doradza: niczego nie tworzy. |

---

## Przepływ pracy i bramka jakości

<p align="center"><img src="assets/readme/workflow.pl.svg" alt="Przepływ od Kierownika zespołu przez specjalistów do Kontroli jakości" width="100%"></p>

Zanim **Kontrola jakości (`SENTINEL`)** przepuści pracę do Ciebie, przechodzi ona przez automatyczne skanery z [workspace-skills/](workspace-skills/):

| Skaner | Kiedy | Co sprawdza |
| --- | --- | --- |
| **humanizer-pl** | Publiczny tekst po polsku: posty, maile, oferty, strony, podpisy | `slop_check.py` wyłapuje szablony AI, puste frazy, kalki i nadmiar myślników. Wymaga **0 blokerów**. Tekst angielski idzie przez `workspace-humanizer`. |
| **design-anti-slop** | Strony, landingi, UI, banery, miniatury | `design_slop_check.py` + `shots.py` (zrzuty 1440 / 768 / 390 px) i checklista. Wymaga **0 blokerów** i wyniku min. **75/100**. |
| **video-pro** | Rolki 9:16, Shorts, TikToki i krótkie reklamy | `video_qa.py`: 1080×1920, H.264, głośność ok. -14 LUFS, strefa bezpieczna napisów i tempo cięć. Wymaga **PASS**. |

---

## Języki

Główna wersja jest po angielsku. Polski to pełny drugi język, a nie maszynowa kopia.

| | Angielski (domyślnie) | Polski (`--lang pl`) |
| --- | --- | --- |
| Nazwy i opisy agentów | `manifest.json` | `manifest.json` → `i18n.pl` |
| Dokumenty workspace'u i karty ról | `workspace/` | `locales/pl/workspace/` |
| Playbooki ról | `skills/jarvis-*` | `locales/pl/skills/jarvis-*` |
| Kanał zespołu | HQ | Sztab |
| Tablica zadań | Goal, Owner, Due… | Cel, Właściciel, Termin… |
| Instrukcja instalacji | [INSTALL.md](INSTALL.md) | [INSTALL.pl.md](INSTALL.pl.md) |

Agenci zawsze odpowiadają w języku, w którym piszesz. Instalator sprawdza, czy każdy polski plik ma angielski oryginał, więc obie wersje nie rozjadą się niezauważone.

---

## Wygląd i dashboard

<table>
  <tr>
    <td width="46%" valign="top">
      <img src="assets/appearance/Black%20Dots.jpg" alt="Podgląd tła Black Dots" width="100%">
    </td>
    <td valign="top">
      <h3>Tło Black Dots</h3>
      <p>Ciemna siatka neonowych kropek z powolnym tęczowym przejściem. Agent ustawia je narzędziem tła OpenBot z samodzielnej sceny <a href="assets/appearance/black-dots.html">black-dots.html</a>. Do ręcznej konfiguracji jest 20-sekundowa pętla <a href="assets/appearance/Black%20Dots.mp4">Black Dots.mp4</a> i kadr <a href="assets/appearance/Black%20Dots.jpg">Black Dots.jpg</a>. Twoje własne tło zostaje, chyba że poprosisz o zmianę.</p>
      <h3>Lokalny dashboard</h3>
      <p>Lekki podgląd zespołu, skilli i postępu zadań w Node.js (bez zależności npm):</p>
      <pre><code>cd jarvis-workspace/dashboard
npm start</code></pre>
      <p>Potem otwórz <code>http://127.0.0.1:4173</code>.</p>
    </td>
  </tr>
</table>

<p align="center"><img src="assets/readme/dashboard.pl.jpg" alt="Lokalny dashboard zespołu z 16 agentami, rolami i skillami" width="100%"></p>
<p align="center"><sub>Lokalny dashboard po instalacji po polsku: galeria zespołu, role i polecane skille każdego agenta, czytane prosto z Twoich plików.</sub></p>

<p align="center"><img src="assets/brand/wordmark.png" alt="Logo OpenBot Business Starter" width="70%"></p>

---

## Pierwsze zadanie próbne

Po instalacji wypróbuj bezpieczne zadanie, bez kosztów i bez wysyłania czegokolwiek poza komputer:

> Poproś Marketing o jeden szkic posta dla fikcyjnej kawiarni Kłos z jednym jasnym wezwaniem do działania, sprawdzony skanerem humanizer. Niech Kontrola jakości go zweryfikuje, zapisze werdykt w `evidence/` i zamknie zadanie paragonem.

## Zasady bezpieczeństwa

1. Żaden agent nie publikuje, nie wysyła maili, nie wdraża na produkcję, nie usuwa plików i nie uruchamia harmonogramów bez Twojej wyraźnej zgody w czacie.
2. Płatne generowanie obrazów i wideo wymaga najpierw wyceny i Twojej zgody. `Image Gemini` i `Image GPT` mówią otwarcie, gdy zwracają tylko prompt.
3. Hasła, tokeny i dane osobowe klientów nie trafiają do `jarvis-workspace` (ich miejsce to bezpieczne ustawienia OpenBot).

---

## Status

- **Testowane automatycznie** (`python -m unittest discover -s tests -v`, w CI na Windows i Linux z Pythonem 3.10 i 3.12): spójność manifestu, format wszystkich 91 skilli, 26 różnych portretów, oba opcjonalne pakiety i ich katalog, wiersz charakteru w każdej karcie, podsumowania pieniędzy i KPI z `numbers.py`, skrypty kontroli stron, pliki tła, instalacja angielska i polska, zgodność polskiej nakładki z angielską bazą, powtarzalna i równoległa instalacja, brak sekretów i zaszytych ścieżek użytkownika, narzędzia CLI (`check.py`, `task.py`, `fact.py`, `route.py`, `team_route.py`, `client.py`, `team_fit.py`), skanery `humanizer-pl` i `design-anti-slop` oraz dashboard czytający 16 profili.
- **Jeszcze niezweryfikowane:** pełne przejście jednego promptu, które tworzy 16 natywnych agentów i kanał na czystej instancji OpenBot, oraz natywny „import pluginu” w OpenBot. Jeśli instalacja gdzieś stanie, otwórz issue.

---

## Linki

| | |
| --- | --- |
| Strona **OpenBot** | [openbot.run](https://openbot.run) |
| Kod źródłowy **OpenBot** | [github.com/nightly-labs/openbot](https://github.com/nightly-labs/openbot) |
| **OpenBot** na X | [@OpenBot_](https://x.com/OpenBot_) |
| Ten plugin | [github.com/aievolutionpl/OpenBot-Business-Starter](https://github.com/aievolutionpl/OpenBot-Business-Starter) |
| Architektura workspace'u | [github.com/aievolutionpl/agent-workspace](https://github.com/aievolutionpl/agent-workspace) |

---

<p align="center"><img src="assets/brand/logo.png" alt="AI Evolution Polska" width="72"></p>

<h3 align="center">Contribution by AI Evolution Polska</h3>

<p align="center">Zaprojektowane, zbudowane i utrzymywane przez <b>AI Evolution Polska</b>, polską społeczność i studio praktycznych agentów AI.<br>
<a href="https://aievolutionpolska.pl">aievolutionpolska.pl</a> · <a href="https://x.com/AiEvolutionPL">X @AiEvolutionPL</a> · <a href="https://github.com/aievolutionpl">GitHub @aievolutionpl</a></p>

<p align="center"><sub>Licencja MIT · OpenBot to projekt jego autorów; to jest plugin społeczności.</sub></p>
