# Tło workspace: Black Dots

Domyślnym tłem pakietu OpenBot Business Starter jest zapętlone, bezdźwiękowe wideo [Black Dots.mp4](Black%20Dots.mp4) (pętla 20 s). Dla klientów obsługujących tylko obrazy statyczne (np. aplikacja mobilna lub tryb oszczędny) dołączony jest kadr [Black Dots.jpg](Black%20Dots.jpg).

Podczas pierwszej konfiguracji ustaw tło bieżącego urządzenia. Zachowaj własne tło użytkownika, jeśli je wcześniej ustawił i nie prosi o zmianę. Jeśli pliki `Black Dots` są już na liście w ustawieniach, użyj istniejącego wyboru zamiast dodawać duplikat.

| Klient | Pierwsza konfiguracja |
| --- | --- |
| **OpenBot (agent z narzędziami UI)** | Jeśli dostępne jest narzędzie `openbot.set_backdrop`, ustaw wideo z pliku `Black Dots.mp4` w tym folderze i potwierdź nazwę wybranego tła w raporcie. |
| **OpenBot Desktop (ręcznie)** | Otwórz **Ustawienia → Wygląd → Tło** (**Settings → Appearance → Backdrop**), kliknij **Prześlij…** i wybierz `Black Dots.mp4`. Ustawienie obejmuje okno aplikacji na tym urządzeniu. |
| **OpenBot Mobile** | W ustawieniach wyglądu wybierz obraz statyczny `Black Dots.jpg`. |
| **Hermes Desktop (wtyczka Wallpaper)** | Otwórz paletę poleceń, uruchom **Wallpaper: Choose image or video…** i wskaż `Black Dots.mp4`. |

Instalator plików kopiuje te pliki lokalnie do `<Shared>/jarvis-workspace/appearance/`. Klienci terminalowi mogą z nich nie korzystać i działać bez tła.
