# Pamięć projektu

**Nowy czat, ten sam projekt.** Zostaw tyle dowodów, żeby kolejny agent mógł wznowić pracę; nie przechowuj zapisu rozmowy dla samej zasady. To pamięć projektu, a nie pamięć profilu agenta ani prywatne preferencje użytkownika.

## Każda rzecz w jednym miejscu

| Gdzie | Co trzymać | Czego nie trzymać |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Bieżący wynik, blokada, dokładny następny krok i linki | Pełna tablica zadań albo zapis sesji |
| `TASKS.md` | ID zadania, właściciel, status, następny krok i link do dowodu | Domysły przedstawione jako ukończone zadanie |
| `memory/facts/<slug>.md` | Jedno stałe, sprawdzone stwierdzenie ze źródłem, datą i zakresem (`tools/fact.py add`) | Kilka faktów w jednym pliku, chwilowe obserwacje albo osobiste preferencje |
| `memory/FACTS.md` | Generowany jednowierszowy indeks tych plików plus odnośniki do baz wiedzy firm | Same fakty |
| `projects/<klient>/client.json`, `CLIENT.md` | Stan i karta klienta prowadzone przez `tools/client.py`: etap, wynik gotowości, zadanie audytu, następne kroki | Fakty (te są w mózgu firmy) |
| `projects/<klient>/brain/` | Fakty o kliencie ze statusem i źródłami, zatwierdzone twierdzenia publiczne, tokeny marki (zob. `workspace-company-brain`) | Druga kopia w `memory/facts/`; w `memory/FACTS.md` zostaw tylko odnośnik |
| `projects/<id>/CONTEXT.md` | Kontrakt projektu: dokładne dane wejściowe (ten przebieg i każdy przebieg), czego NIE wczytywać, proces, wyniki, kontrola | Fakty, szkice albo historia; ten plik kieruje, szczegóły są w materiałach |
| `projects/<id>/reference/` | Stały materiał używany przy każdym przebiegu: głos marki, zasady, marka, schematy | Szkice z jednego przebiegu (te idą do `output/<id-zadania>/`) |
| `memory/DECISIONS.md` | Kto zdecydował, dlaczego, data, alternatywy, warunek ponownego przeglądu | Wnioski bez uprawnień albo źródła |
| `memory/ACTIVITY.json` | Wybrane wyniki i dowody do lokalnych raportów | Surowy czat, dane kont albo całe logi |
| `evidence/<id-zadania>/` | `verify.md` (czy wynik jest poprawny) i `receipt.json` z `tools/receipt.py` (czy naprawdę istnieje): bezpieczne publicznie testy, polecenie, wynik i odnośniki do plików | Sekrety, eksporty kont albo prywatne materiały, chyba że zostały wyraźnie zatwierdzone i odizolowane |
| `learning/` | Proponowane zmiany procedur czekające na przegląd człowieka | Automatycznie wprowadzone zmiany profilu albo skilli |

## Wznów → dokończ → zachowaj

1. Przeczytaj `ACTIVE_CONTEXT.md`, a potem wskazane zadanie. Otwórz tylko podlinkowane fakty, decyzje i dowody. „Nieznane” to poprawna odpowiedź, gdy źródła się nie zgadzają.
2. Pracuj w zakresie zadania. Sprawdź wynik i zapisz faktycznie wykonany test. Jeśli źródło przeczy pamięci, wstrzymaj zmianę, dopóki właściciel tego nie rozstrzygnie; nigdy nie zmieniaj decyzji po cichu.
3. Zaktualizuj tablicę jeden raz. Zostaw kolejnej sesji jeden jasny następny krok. Utrwalaj tylko stałe fakty i zatwierdzone decyzje, a dowody linkuj zamiast je wklejać.
4. Wydarzenie warte przeglądu zapisz w `memory/ACTIVITY.json`. Podsumuj je [lokalnymi raportami](GUIDE.md); Dreaming traktuj jako propozycję, a zmiany zatwierdzaj osobno.

**Przykład:** inny agent przejmuje fikcyjne wydarzenie. `ACTIVE_CONTEXT.md` wskazuje `EVENT-3` i polecenie „sprawdź dostępność wejścia”. Tablica zachowuje status i właściciela. `FACTS.md` podaje adres z potwierdzonym źródłem, a `DECISIONS.md` wyjaśnia, dlaczego zmieniono salę. Agent nie musi widzieć poprzedniej rozmowy.

Zobacz [szablon przekazania pracy](templates/handoff.md) i [mapę skilli](SKILL_MAP.md). Nie wysyłaj pamięci innego projektu do modelu ani zdalnego narzędzia. Reguły `.gitignore` nie ograniczają dostępu agenta do plików.
