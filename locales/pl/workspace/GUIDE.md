# Jak korzystać z workspace'u

## Na co dzień

1. **Wznów.** Przeczytaj `ACTIVE_CONTEXT.md`, a potem właściwy wpis w `TASKS.md`. Użyj [routera skilli](ROUTER.md), żeby dobrać kolejny skill; wczytaj tylko ten, który pasuje do bieżącego wąskiego gardła.
2. **Dostarcz.** Zapisz wynik w `output/`, a w krótkiej notatce w `evidence/` opisz, jak go sprawdziłeś. Zanim uznasz zadanie za gotowe, utwórz paragon: `python3 tools/receipt.py <id-zadania> --file ...`. Publikuj tylko przez `tools/publish_lock.py`, żeby dwie sesje nie nadpisały sobie pracy. Podlinkuj oba pliki w zadaniu i odróżniaj sprawdzone wyniki od szkiców.
3. **Zamknij.** Zaktualizuj zadanie jeden raz i zostaw następny krok w `ACTIVE_CONTEXT.md`. Wpis do dziennika aktywności dodaj tylko wtedy, gdy ma trafić do raportów.

## Warstwy pamięci

| Pytanie | Gdzie zapisać |
| --- | --- |
| Co teraz? | `ACTIVE_CONTEXT.md`: tylko bieżące przekazanie pracy, nie pamiętnik. |
| Czy zadanie jest gotowe? | `TASKS.md`: wiążący aktualny status zadania i odnośnik do dowodu. |
| Co wiemy? | `memory/facts/`: jeden potwierdzony fakt na plik; `memory/FACTS.md` to ich jednowierszowy indeks (`tools/fact.py`). |
| Dlaczego ten wybór? | `memory/DECISIONS.md`: decyzja z datą i warunkiem ponownego przeglądu. |
| Co się wydarzyło? | `memory/ACTIVITY.json`: wybrane migawki historyczne, nie druga tablica zadań. |
| Jak to powtórzyć? | Przejrzany `SKILL.md`: procedura do ponownego użycia, nie historia sesji. |

Pamięć profilu Hermes to osobna warstwa. Te pliki otwiera się świadomie, nie są wstrzykiwane do każdej sesji. Zacznij bez drugiego dostawcy pamięci. Przy pracy wielu agentów każdy rekord ma jednego autora; pozostali zwracają odnośniki i propozycje zmian. Nigdy nie używaj wspólnego katalogu domowego Hermes do koordynacji.

## Raporty i Dreaming

Przeczytaj [format dziennika](templates/activity.md) i zapisuj ważne, sprawdzone wyniki w `memory/ACTIVITY.json` (tablica wpisów JSON) obok lokalnych notatek z dowodami. Potem uruchom w workspace `py -3 tools/review.py daily`, `py -3 tools/review.py weekly` albo `py -3 tools/review.py dreaming` (opcjonalnie `--through RRRR-MM-DD`). Nie potrzeba danych logowania, sieci, harmonogramu ani procesu Hermes. Wszystkie trzy polecenia tylko wypisują wynik w terminalu i niczego nie zmieniają. Okna to pełne dni kalendarzowe (1, 7 lub 30); raporty biorą najnowszy wpis **w oknie**, a nie żywą tablicę. Ścieżki dowodów muszą istnieć, ale skrypt nie czyta ich treści. Podsumowanie dla odbiorcy przygotuj według [szablonu raportu](templates/report.md).

Raz w tygodniu zrób przebieg Dreaming: przejrzyj cytowane notatki, sprawdź duplikaty i sprzeczne dowody, wybierz najwyżej jedną zmianę i napisz [propozycję zmiany](templates/learning-proposal.md) w `learning/`. Właściciel ją przegląda, zanim cokolwiek trafi do faktów, decyzji albo skilli. Brak dowodu oznacza brak nowej reguły. Przy kolejnych przebiegach sprawdzaj propozycje już przyjęte lub odłożone, żeby ta sama nie wracała jako nowa. Dreaming **proponuje**, nie nadpisuje, i nie czyta historii czatów ani ustawień profilu.

## Opcjonalne integracje

| Kiedy tego potrzebujesz | Następny krok |
| --- | --- |
| Przeglądanie projektu jak sejfu notatek | Otwórz folder workspace'u w Obsidian jako zwykły sejf Markdown; linki i pliki działają też bez niego. |
| Kilku agentów przy osobnych zadaniach | Zacznij od skilla coordinate. [Hermes Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) rozważ dopiero, gdy podział odpowiedzialności i przekazywanie pracy działają. Wybierz jedną żywą tablicę statusów. |
| Zatwierdzone raporty według harmonogramu | Zacznij od skilla automation-plan. [Hermes Cron](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron) sprawdź dopiero po ręcznym podglądzie, z opisanymi danymi wejściowymi, lokalnym dostarczeniem i planem pauzy oraz wycofania. |
| Dodatkowe skille | Użyj [mapy skilli](SKILL_MAP.md), żeby dobrać skille projektu i znaleźć oficjalne źródła. Zewnętrzne instalacje trzymaj poza domyślną ścieżką startera. |

Prawdziwa integracja może wprowadzić logowanie, koszty i udostępnianie danych. Najpierw oceń ją w jednorazowym, ograniczonym środowisku. Starter nie konfiguruje integracji, a instrukcje w plikach projektu nie są sandboxem dla agenta.
