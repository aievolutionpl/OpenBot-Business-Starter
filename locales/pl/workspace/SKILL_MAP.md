# Mapa skilli (Skill Map)

Użyj lokalnego routera z [ROUTER.md](ROUTER.md) przed większym zadaniem, a następnie wczytaj **jeden** skill pasujący do bieżącego etapu pracy.

## Trzy skanery jakości (obowiązkowe przed oddaniem)

| Co sprawdzasz | Katalog skilla (`.agents/skills/`) | Wynik wymagany |
| --- | --- | --- |
| Tekst publiczny (PL/EN) | `humanizer-pl` | `slop_check.py`: 0 blokerów |
| Strona WWW, ekran, banner, grafika | `design-anti-slop` | `design_slop_check.py`: 0 blokerów, 3 zrzuty (`shots.py`), ocena >= 75/100 |
| Wideo pionowe, rolka, Shorts, reklama | `video-pro` | `video_qa.py`: `PASS` |

## 36 uniwersalnych skilli procesowych (`workspace-*`)

| Sytuacja / wąskie gardło | Skill | Co powstaje po wykonaniu |
| --- | --- | --- |
| Niejasny brief | `workspace-intake` | Zadanie z jasnymi kryteriami odbioru |
| Kilka zależnych etapów | `workspace-plan` | Kolejność kroków i najmniejszy użyteczny etap |
| Twierdzenia bez źródeł | `workspace-research` | Mapa twierdzenie–źródło z jawnym oznaczeniem luk |
| Proces do powtórzenia przez ludzi | `workspace-docs` | Instrukcja z wymaganiami i oczekiwanym wynikiem |
| Zmiany w kodzie do przeglądu | `workspace-git-review` | Lista uwag z lokalizacją w plikach i testami |
| Zanim oznaczysz zadanie jako gotowe | `workspace-verify` | Sprawdzenie rzeczywistego artefaktu z werdyktem |
| Zakończenie sesji lub przekazanie | `workspace-handoff` | Punkt wznowienia, dowody i otwarte pytania |
| Kilku wykonawców naraz | `workspace-coordinate` | Jednoznaczni właściciele i czyste granice plików |
| Trwały fakt projektu | `workspace-memory` | Zapis faktu ze źródłem i datą bez śmiecenia |
| Raport dzienny lub tygodniowy | `workspace-report` | Podsumowanie wyników z dowodami i kolejnym krokiem |
| Powtarzający się problem | `workspace-dreaming` | Jedna propozycja usprawnienia poparta dowodem |
| Kandydat na automatyzację | `workspace-automation-plan` | Plan z testem na sucho, zgodami i warunkiem stopu |
| Kierunek wizualny | `workspace-design` | Specyfikacja wizualna i lista kontrolna |
| Kampania lub oferta | `workspace-marketing` | Mapa przekazu, plan kanałów i miara sukcesu |
| Scenopis krótkiego wideo 9:16 | `workspace-reels` | Scenariusz z czasami, lista ujęć i napisy |
| Firma dołącza do workspace | `workspace-client-onboarding` | Foldery `projects/<slug>/`, zadanie audytu, mózg firmy, kontekst dla każdej roli |
| Praca dla prawdziwej firmy | `workspace-company-brain` | Fakty klienta, zatwierdzone twierdzenia, tokeny marki |
| Reklamy Meta (FB/IG) | `workspace-meta-ads` | Warianty kreacji i plan testu (bez wydatków) |
| Widoczność w wyszukiwarkach | `workspace-seo` | Audyt SEO z dowodami i listą priorytetów |
| Budowa działającej funkcji | `workspace-build` | Małe wdrożenie z powtarzalnymi testami |
| Jeden bezpieczny dodatek po odbiorze | `workspace-step-beyond` | Odwracalne ulepszenie po weryfikacji całości |
| Przegląd kodu przez Codex CLI | `workspace-codex-cli` | Ograniczone zadanie z niezależnym sprawdzeniem |
| Wybór narzędzia CLI | `workspace-agent-cli` | Zadanie dopasowane do konkretnego agenta CLI |
| Wznowienie w nowej sesji | `workspace-continuity` | Jasny właściciel, dowody i następny krok |
| Szukanie zewnętrznego skilla | `workspace-skill-scout` | Przegląd źródła, licencji i test na danych fikcyjnych |
| Ryzykowny lub kosztowny plan | `workspace-grill` | Twarde pytania testujące założenia przed startem |
| Bałagan w istniejącym folderze | `workspace-restructure` | Mapa przenosin, migracja i `tools/check.py` |
| Rozrzucone notatki | `workspace-knowledge` | Powiązane notatki ze źródłami i indeksem |
| Tekst brzmi jak z szablonu AI | `workspace-humanizer` | Naturalna redakcja z zachowaniem wszystkich faktów |
| Ulepszanie istniejącego projektu | `workspace-improve` | Backlog oparty na dowodach i pierwszy bezpieczny krok |
| Grafiki i koncepcje reklamowe | `workspace-ad-creative` | Koncepcje wizualne, teksty i prompty pod formaty |
| Posty i karuzele organiczne | `workspace-social-content` | Szkice i briefy slajdów pod konkretne platformy |
| Kontrola jakości grafik i zrzutów | `workspace-visual-qa` | Wykaz usterek na obrazie, poprawki i werdykt |
| Wyniki kampanii i KPI | `workspace-campaign-measurement` | Porównywalne sumy KPI, luki pomiarowe i decyzja |
| Awaria buildu lub CI | `workspace-ci-triage` | Błędny krok, przyczyna i komenda weryfikacyjna |
| Priorytetyzacja backlogu | `workspace-backlog-triage` | Kolejność ID zadań według wpływu i zależności |
| Dobór kolejnego skilla | `workspace-router` | Jedna następna procedura i ścieżka |

## 18 skilli dla studia WWW i biznesu

| Sytuacja / wąskie gardło | Skill | Co dostajesz |
| --- | --- | --- |
| Nowy projekt strony lub sklepu | `web-discovery-brief` | Brief z 9 sekcjami w `projects/<klient>/brief.md` |
| Klient prosi o wycenę | `client-proposal` | Trzy warianty z cenami; agent nigdy ich nie wysyła |
| Trzeba zaplanować podstrony przed projektem | `web-sitemap-wireframe` | Mapa strony, ścieżki użytkownika i szare makiety |
| Landing lub podstrona ma sprzedawać | `conversion-copy` | Nagłówek, dowody, obiekcje i jedno wezwanie do działania |
| WordPress, WooCommerce, Shopify lub Webflow | `web-cms-commerce` | Wybór platformy i plan konfiguracji najpierw na kopii testowej |
| Strona ma być dostępna dla wszystkich | `web-accessibility` | `a11y_check.py`: PASS (podzbiór WCAG 2.2) |
| Strona jest wolna lub ciężka | `web-performance` | `perf_budget.py`: PASS, cele Core Web Vitals |
| Strona ma zaraz wystartować | `web-launch-checklist` | `launch_check.py`: READY plus ręczna lista startowa |
| Przed wydaniem lub przekazaniem | `security-review-lite` | `secrets_scan.py`: CLEAN |
| Projekt jest skończony | `client-handover` | Lista dostępów (bez haseł), instrukcja edycji, warunki wsparcia |
| Marka potrzebuje systemu | `brand-kit` | `brand.md` i `brand-tokens.json` |
| Porównanie z konkurencją | `competitor-analysis` | Datowana tabela porównawcza i luki do wykorzystania |
| Szukanie leadów i pierwszy kontakt | `sales-outreach` | Lista leadów i wyłącznie szkice (z myślą o RODO) |
| Poczta i kalendarz się piętrzą | `inbox-triage` | Uporządkowana skrzynka i szkice odpowiedzi, nic nie wysłane |
| Klienci czekają na odpowiedź | `customer-care` | Szkice odpowiedzi według pilności, wpisy FAQ, playbook odpowiedzi, nic nie wysłane |
| Na co idą pieniądze? | `business-numbers` | `numbers.py`: miesięczne przychody, koszty, marża lub trendy KPI z CSV |
| Zespół musi urosnąć | `hiring-kit` | Profil roli, uczciwe ogłoszenie, arkusz ocen, pytania na rozmowę |
| Mapy, wizytówki i opinie | `local-presence` | Lista kontrolna Profilu Firmy w Google, szkice odpowiedzi na opinie, raport lokalny |

## 7 dołączonych skilli specjalistycznych

Pełne skille z repozytoriów AI Evolution i z vercel-labs/skills, dołączone razem z materiałami i skryptami. Każdy kończy się sekcją „In the OpenBot workspace”, która mówi, kto go używa i jak go uruchomić.

| Sytuacja / wąskie gardło | Skill | Co dostajesz |
| --- | --- | --- |
| Grafiki reklamowe wymagają pełnej reżyserii | `meta-ads-designer` | Koncepcje oparte na researchu, gotowe prompty, kontrole `prompt_lint.py` i `qa.py` |
| Interfejs nie może wyglądać szablonowo | `agent-design-taste` | Jeden wybrany styl, tokeny, wyrenderowana strona i ocena |
| Nowy klient ma tylko stronę WWW | `company-brain-builder` | `projects/<klient>/brain/` z faktami, zatwierdzonymi tezami i księgą marki |
| Animowana strona produktu | `epic-motion-sites` | Jednoplikowa strona z ruchem i raport `verify.py` |
| Przegląd bezpieczeństwa własnego kodu, agentów lub strony | `cyber-defense` | Dowody w ustalonym zakresie, ustalenia z priorytetami i raport HTML |
| Reżyseria filmu motion lub animowanego interfejsu | `creative-director` | Wybrany styl, plan ujęć i przeglądy jakości |
| Żaden dołączony skill nie pasuje | `find-skills` | Sprawdzona lista ze skills.sh; nic nie jest instalowane bez zgody |

## 26 playbooków ról zespołu (`skills/jarvis-*/`)

Każdy z 16 profili ma własny playbook roli przypisany w OpenBot (`skills/jarvis-jarvis/` … `skills/jarvis-image-gpt/`). Pięć kolejnych (`jarvis-brief`, `jarvis-frame`, `jarvis-craft`, `jarvis-stack`, `jarvis-launch`) należy do opcjonalnego [pakietu Web Studio](packs/web-studio/README.md), a pięć (`jarvis-care`, `jarvis-ledger`, `jarvis-metric`, `jarvis-talent`, `jarvis-local`) do opcjonalnego [pakietu Business Ops](packs/business-ops/README.md). `py -3 tools/team_fit.py "<czego potrzebuje firma>"` podpowiada, którzy pasują. Każdy playbook ma tabelę **Który skill kiedy**. Zewnętrzne katalogi skilli opisuje [SKILL_CATALOG.md](SKILL_CATALOG.md), a połączenie nowych klientów opisuje [BOOTSTRAP.md](BOOTSTRAP.md).
