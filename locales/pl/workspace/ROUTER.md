# Router skilli

Workspace używa jawnego kroku doboru skilla (tylko do odczytu) przy ważnych zadaniach i przy zmianie wąskiego gardła. Nakazuje to [AGENTS.md](AGENTS.md). To nie jest usługa w tle, natywny hook zdarzeń ani klasyfikator oparty na modelu.

Uruchamiaj z zainstalowanego folderu `jarvis-workspace` (narzędzie czyta skille z `.agents/skills/`):

```bash
python3 tools/route.py "Przygotuj Meta Ads dla klienta" --client
python3 tools/route.py "Napisz post na Facebooka" --json
python3 tools/route.py "Przeredaguj ten szkic"
python3 tools/route.py --skill workspace-design
python3 tools/route.py --skill web-performance
python3 tools/route.py --stdin --json
```

Ostatnie polecenie czyta UTF-8 do końca wejścia. Prywatny lub niezaufany tekst podawaj przez standardowe wejście, a nie w poleceniu powłoki ani w historii. Używaj krótkiego, niewrażliwego streszczenia, a nie rozmowy, danych klienta ani gotowego pliku. Router nie powtarza, nie zapisuje i nie wysyła opisu.

| Status | Znaczenie |
| --- | --- |
| matched | Sprawdź proponowaną ścieżkę względem intencji |
| ambiguous | Wybierz na podstawie znaczenia z [SKILL_MAP](SKILL_MAP.md) albo użyj intake |
| no_match | Odpowiedz bezpośrednio albo wybierz z mapy |
| explicit | Skill wybrany przez użytkownika (dowolny folder w `.agents/skills/`); zakres i wymagania nadal obowiązują |

JSON zawiera pola primary, next_skill, route, candidates, reason i advisory_only. Przy znanej, prawdziwej firmie dodaj `--client`: pasujące ścieżki zaczynają się od Company Brain. Nigdy nie zakładaj tej flagi ani zatwierdzonych twierdzeń na podstawie samych słów kluczowych.

| Zgłoszenie | Proponowana kolejność |
| --- | --- |
| Firma dołącza do workspace | client-onboarding → company-brain → verify → handoff |
| Meta Ads dla znanego klienta | company-brain → meta-ads → ad-creative → visual-qa → verify → handoff |
| Organiczny post w social media | social-content → humanizer → verify → handoff |
| Ulepszenie repozytorium | improve → kolejny skill wybrany po dowodach i w zatwierdzonym zakresie |
| Porównanie wyników kampanii | campaign-measurement → verify → handoff |
| Diagnoza nieudanego joba CI | ci-triage → verify → handoff |
| Priorytety backlogu | backlog-triage → handoff |
| Uczłowieczenie szkicu | humanizer → verify |
| Przegląd grafiki | visual-qa → verify |

Pomiar kampanii działa na zbiorczych eksportach. Porządkowanie backlogu działa na istniejących ID zadań. Oba kroki można uruchomić od razu przy pracy dla klienta, bo nie potrzebują tekstów marki ani materiałów kreatywnych.

Otwieraj instrukcje jednego etapu i potrzebne materiały, a nie wszystkie skille naraz. Po wykonaniu etapu sprawdź blokadę ponownie. Pomijaj zbędne etapy: na przykład plan reklamy bez grafiki nie potrzebuje kontroli wizualnej. Przy prostych, jednorazowych szkicach prowadzenie dokumentacji projektu może być zbędne.

Ścieżki ze słów kluczowych obejmują skille `workspace-*`; pozostałe zainstalowane skille są układane według nazw i opisów. Jawnie wybrane przez użytkownika skille i kontrakty projektów mogą prowadzić do lepszego wyboru. Przed każdą opcjonalną instalacją użyj [SKILL_CATALOG](SKILL_CATALOG.md) i workspace-skill-scout, żeby sprawdzić przypięte źródła, licencję, zależności i uprawnienia. Router nie nadaje uprawnień, nie zakłada kont, nie publikuje, nie wydaje pieniędzy, niczego nie instaluje i nie zmienia plików.

Router czyta polskie i angielskie opisy zadań: rozpoznaje słowa i frazy w obu językach.
