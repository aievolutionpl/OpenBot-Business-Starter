<p align="center"><img src="assets/readme/hero.pl.png" alt="OpenBot Business Starter: jeden link, cała firma AI. 16 agentów + 10 opcjonalnych, 91 skilli, bramka jakości." width="100%"></p>

<p align="center"><a href="README.md"><img alt="English description: read in English" src="assets/readme/buttons/read-english.svg" height="40"></a></p>

<h1 align="center">OpenBot Business Starter</h1>

<p align="center"><b>Wspólna przestrzeń pracy dla zespołu agentów w <a href="https://openbot.run">OpenBot</a>.</b><br>Od pierwszego zlecenia po kontrolę jakości. Każde zadanie ma wykonawcę, wynik i miejsce na dowody.</p>

<p align="center">
  <a href="https://openbot.run"><img alt="Dla OpenBot" src="assets/readme/badges/openbot.pl.svg"></a>
  <a href="CHANGELOG.md"><img alt="Wersja 1.6.0" src="assets/readme/badges/version.pl.svg"></a>
  <img alt="16 agentów + 10 opcjonalnych" src="assets/readme/badges/agents.pl.svg">
  <img alt="91 skilli" src="assets/readme/badges/skills.pl.svg">
  <img alt="Języki EN i PL" src="assets/readme/badges/languages.pl.svg">
  <a href="LICENSE"><img alt="Licencja MIT" src="assets/readme/badges/license.pl.svg"></a>
</p>

<p align="center"><a href="#szybki-start">Szybki start</a> · <a href="#dodawanie-firmy">Dodawanie firmy</a> · <a href="#zespół-16-agentów">Zespół</a> · <a href="#architektura">Architektura</a> · <a href="#przepływ-pracy-i-bramka-jakości">Bramka jakości</a> · <a href="#języki">Języki</a> · <a href="#wygląd-i-dashboard">Wygląd</a> · <a href="#status">Status</a> · <a href="#linki">Linki</a></p>

---

## Szybki start

Zespół w OpenBot korzysta ze wspólnej tablicy zadań i bazy wiedzy firmy. Kiedy dodajesz klienta, **JARVIS** zakłada zadanie, **ATHENA** zbiera informacje, a **SENTINEL** sprawdza wynik. W jednym folderze możesz prześledzić, kto wykonał pracę i na jakich danych się oparł.

**Potrzebujesz** Pythona 3.10 lub nowszego, Gita i istniejącego folderu `Shared` w OpenBot. Do utworzenia zespołu wybierz lokalnego agenta z dostępem do terminala i narzędzi zarządzania zespołem.

### Konfiguracja zespołu w OpenBot

Wklej tę wiadomość do czatu agenta.

```text
Zainstaluj OpenBot Business Starter z https://github.com/aievolutionpl/OpenBot-Business-Starter
Przeczytaj SKILL.md, INSTALL.pl.md i manifest.json z tego samego commita. Wybierz polski (--lang pl).
Najpierw pokaż podgląd zmian. Zachowaj moje pliki, profile, wyłączone skille i własne tło.
Przygotuj jarvis-workspace, 16 profili z portretami i skillami ról, kanał Sztab
oraz sekcję JARVIS Workspace. Uruchom test gotowości i pokaż wyniki.
Zapytaj mnie o zgodę przed dodaniem opcjonalnych agentów, pobieraniem stron,
wysyłką, wydatkami lub uruchomieniem harmonogramów.
```

Dostępne narzędzia i potrzebne uprawnienia opisuje [instrukcja instalacji](INSTALL.pl.md). Możesz też użyć [angielskiej wersji polecenia](README.md#quick-start).

<p align="center"><img src="assets/readme/install-flow.pl.svg" alt="Podgląd zmian, utworzenie folderu, konfiguracja zespołu i test gotowości" width="100%"></p>

| Etap | Co sprawdzić |
| --- | --- |
| Wspólny folder | W `<Shared>/jarvis-workspace/` są tablica zadań, pamięć firmy, 26 skilli ról, 62 procedury i 3 skanery jakości. |
| OpenBot | Agent potwierdza 16 profili z portretami i skillami ról, 12 agentów na kanale **Sztab** oraz sekcję **JARVIS Workspace**. Dwa pakiety opcjonalne czekają na Twój wybór. |
| Próba zespołu | Marketing przygotowuje szkic posta dla fikcyjnej kawiarni Kłos. Kontrola jakości ocenia tekst. Szkic znajdziesz w `output/DEMO-01/`, a werdykt i potwierdzenie w `evidence/DEMO-01/`. |

<details>
<summary><b>Instalacja samych plików z terminala</b></summary>

Wstaw ścieżkę do istniejącego folderu `Shared`. Na Linuksie i macOS zamień `py -3` na `python3`.

```shell
git clone https://github.com/aievolutionpl/OpenBot-Business-Starter.git
cd OpenBot-Business-Starter
py -3 install_files.py --shared "/sciezka/do/OpenBot/Shared" --lang pl --summary-only
```

Sprawdź, czy podgląd pokazuje `"package": "valid"` i właściwy folder. Następnie zainstaluj pliki i sprawdź wynik.

```shell
py -3 install_files.py --shared "/sciezka/do/OpenBot/Shared" --lang pl --apply
py -3 "/sciezka/do/OpenBot/Shared/jarvis-workspace/tools/check.py"
```

Skrypt zapisuje pliki lokalnie. Do utworzenia profili, przypisania skilli i konfiguracji kanału służą narzędzia OpenBot opisane w [INSTALL.pl.md](INSTALL.pl.md).

</details>

> **Aktualizujesz istniejący workspace?** Instalator dodaje brakujące pliki i zachowuje dotychczasowe. Uruchom podgląd bez `--summary-only`, aby zobaczyć pliki oznaczone jako `preserved`. Porównaj je z nową wersją przed połączeniem zmian. Wersje skilli przypisanych do profili sprawdź osobno w OpenBot.

## Dodawanie firmy

W nowym workspace wyślij Kierownikowi zespołu przykładowe polecenie.

> Dodaj firmę Kłos ze stroną klos.example. Pracuj lokalnie. Pokaż numer zadania, wykonawcę i brakujące dane. Nie pobieraj strony.

| Etap | Oczekiwany wynik |
| --- | --- |
| 1. JARVIS zakłada kartę | Powstaje `projects/klos/CLIENT.md` i jeden wpis `BRAIN-KLOS` na tablicy `TASKS.md`. |
| 2. ATHENA otrzymuje kontekst | Pole `auditTask` odpowiada numerowi na tablicy. Stan `new` pozwala na szkice wewnętrzne. W tym przykładzie audyt czeka na dane lub zgodę na pobranie strony. |
| 3. SENTINEL sprawdza wynik | Po przygotowaniu audytu kontroler dostaje własną listę plików i ten sam numer zadania. Zamknięcie wymaga werdyktu `pass` w `verify.md` i potwierdzenia `ok: true` w `receipt.json`. |

<details>
<summary><b>Jak sprawdzić proces lokalnie i wznowić zablokowany audyt</b></summary>

Uruchom polecenia z folderu `jarvis-workspace`. Jeśli agent założył już kartę w czacie, pomiń wiersz z `add`.

```shell
py -3 tools/client.py list
py -3 tools/client.py add "Kłos" --url klos.example
py -3 tools/client.py context klos --role athena --json
py -3 tools/client.py audit klos
```

- **Kod 3** to oczekiwany wynik tej próby. Brakuje lokalnych danych źródłowych. Możesz pracować na briefie właściciela. Przy rzeczywistej firmie dodaj `--crawl` dopiero po uzyskaniu zgody na pobranie strony i witryn wymienionych konkurentów w tej próbie.
- **Kod 2 z komunikatem o trybie ręcznym** oznacza brak danych lub niedostępny silnik audytu. Przejdź do [pracy ręcznej](workspace-skills/workspace-company-brain/SKILL.md). Silnik wymaga `jsonschema` i Pillow. CairoSVG umożliwia zapis planszy w PNG.
- **Kod 1 i pole `pending_task`** oznaczają problem z zapisem zadania. Zachowaj kartę i dotychczasowy wpis na tablicy. Wykonaj [kroki naprawcze](workspace-skills/workspace-client-onboarding/SKILL.md#repair-a-failed-task-write), ponów `audit` i sprawdź numer zadania przed przekazaniem pracy.

</details>

[Instrukcja przekazania pracy](workspace-skills/workspace-client-onboarding/SKILL.md#openbot-handoff) opisuje, jak JARVIS potwierdza identyfikator agenta i używa `channel_assign` na kanale lub `send_message` w czacie bezpośrednim. Lokalne narzędzia doboru skilla i specjalisty jedynie podpowiadają wybór.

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
├── avatars/, appearance/             # 26 portretów PNG i tło Black Dots
├── tools/                            # 11 narzędzi CLI w czystym Pythonie
└── dashboard/                        # Lokalny podgląd zespołu
```

OpenBot trzyma obok w `Shared/` własne pliki systemowe (np. `Data/` i `Transfers/`). Instalator ich nie rusza.

### 11 lokalnych narzędzi CLI (`tools/`)

Narzędzia CLI korzystają z biblioteki standardowej Pythona. Dodatkowe wymagania silnika audytu opisuje sekcja [Dodawanie firmy](#dodawanie-firmy).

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
| `client.py` | `add` tworzy lokalną kartę i zadanie audytu. `context <slug> --role <rola> --json` zwraca numer zadania, pliki i ostrzeżenia. `audit` przetwarza lokalne dane, a pobranie stron wymaga zgody i `--crawl`. |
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

Instalator domyślnie wybiera język angielski. Użyj `--lang pl`, aby otrzymać polskie karty ról, instrukcje i tablicę zadań.

| | Angielski (domyślnie) | Polski (`--lang pl`) |
| --- | --- | --- |
| Nazwy i opisy agentów | `manifest.json` | `manifest.json` → `i18n.pl` |
| Dokumenty workspace'u i karty ról | `workspace/` | `locales/pl/workspace/` |
| Playbooki ról | `skills/jarvis-*` | `locales/pl/skills/jarvis-*` |
| Kanał zespołu | HQ | Sztab |
| Tablica zadań | Goal, Owner, Due… | Cel, Właściciel, Termin… |
| Instrukcja instalacji | [INSTALL.md](INSTALL.md) | [INSTALL.pl.md](INSTALL.pl.md) |

Obie wersje korzystają ze wspólnych narzędzi. Część procedur specjalistycznych jest opisana po angielsku.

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

## Zasady bezpieczeństwa

1. Agenci mogą samodzielnie przygotowywać materiały w lokalnym folderze. Pobieranie stron, publikacja, wysyłka, wdrożenia, usuwanie danych i harmonogramy wymagają wyraźnej zgody.
2. Przed płatnym generowaniem obrazów lub wideo poproś o wycenę. Sprawdź, czy narzędzie zwróciło gotowy plik, czy sam prompt.
3. Nie zapisuj w `jarvis-workspace` haseł, tokenów ani danych osobowych klientów. Dostępy konfiguruj w ustawieniach OpenBot.

---

## Status

Uruchom `python -m unittest discover -s tests -v` w katalogu repozytorium.

| Zakres | Jak sprawdzamy |
| --- | --- |
| [Instalacja](tests/test_install.py) | Instalacja PL i EN, zachowanie zmian użytkownika, ponowne uruchomienie, narzędzia lokalne i dashboard. |
| [Dodawanie firmy](tests/test_client.py) | Dobór skilla i agenta, konflikt ID, wznowienie audytu, zgoda na pobranie stron i dowody wymagane przy zamknięciu zadania. Test budowania bazy wymaga dostępnego silnika. |
| [Role i skille](tests/test_pack_and_skills.py) | Zgodność kart ról z manifestem, oba pakiety opcjonalne, testy stron i obliczenia z plików CSV. |

**Do sprawdzenia w OpenBot** pozostaje pełna instalacja na czystej instancji, łącznie z utworzeniem profili, kanału i rzeczywistym przekazaniem pracy między agentami.

---

## Linki

| | |
| --- | --- |
| Strona **OpenBot** | [openbot.run](https://openbot.run) |
| Kod źródłowy **OpenBot** | [openbot-hub/openbot](https://github.com/openbot-hub/openbot) · [poprzedni adres](https://github.com/nightly-labs/openbot) |
| **OpenBot** na X | [@OpenBot_](https://x.com/OpenBot_) |
| Ten plugin | [github.com/aievolutionpl/OpenBot-Business-Starter](https://github.com/aievolutionpl/OpenBot-Business-Starter) |
| Architektura workspace'u | [github.com/aievolutionpl/agent-workspace](https://github.com/aievolutionpl/agent-workspace) |

---

<p align="center"><img src="assets/brand/logo.png" alt="AI Evolution Polska" width="72"></p>

<h3 align="center">Contribution by AI Evolution Polska</h3>

<p align="center">Zaprojektowane, zbudowane i utrzymywane przez <b>AI Evolution Polska</b>, polską społeczność i studio praktycznych agentów AI.<br>
<a href="https://aievolutionpolska.pl">aievolutionpolska.pl</a> · <a href="https://x.com/AiEvolutionPL">X @AiEvolutionPL</a> · <a href="https://github.com/aievolutionpl">GitHub @aievolutionpl</a></p>

<p align="center"><sub>Licencja MIT · OpenBot to projekt jego autorów; to jest plugin społeczności.</sub></p>
