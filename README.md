# OpenBot Business Starter

Gotowy zestaw JARVIS do instalacji z czatu OpenBot: Kierownik Jarvis, 13 specjalistów i dwa narzędzia obrazowe. Każdy profil ma własną grafikę i skill, czyli instrukcję wykonywania zadań. Wspólny folder zawiera tablicę zadań, projekty, wyniki i dowody sprawdzenia.

| Profil | Nazwa w OpenBot | Profil | Nazwa w OpenBot |
| --- | --- | --- | --- |
| <img src="assets/avatars/jarvis.png" alt="Kierownik Jarvis" width="56"> | **Kierownik Jarvis**<br>Szef zmiany. Plan pracy i odbiór wyników | <img src="assets/avatars/atlas.png" alt="Programista" width="56"> | **Programista**<br>Aplikacje, strony i integracje |
| <img src="assets/avatars/nova.png" alt="Marketing" width="56"> | **Marketing**<br>Przekaz marki, teksty i kampanie | <img src="assets/avatars/pixel.png" alt="Grafik" width="56"> | **Grafik**<br>Miniatury, reklamy i materiały marki |
| <img src="assets/avatars/vega.png" alt="Sprzedaż" width="56"> | **Sprzedaż**<br>Potencjalni klienci, oferty i dalszy kontakt | <img src="assets/avatars/orion.png" alt="Research i SEO" width="56"> | **Research i SEO**<br>Źródła, wyszukiwarki i analiza rynku |
| <img src="assets/avatars/athena.png" alt="Wiedza firmy" width="56"> | **Wiedza firmy**<br>Fakty, decyzje i procedury zespołu | <img src="assets/avatars/echo.png" alt="Organizator" width="56"> | **Organizator**<br>Poczta, kalendarz i plan dnia |
| <img src="assets/avatars/sentinel.png" alt="Kontrola jakości" width="56"> | **Kontrola jakości**<br>Niezależne testy i odbiór pracy | <img src="assets/avatars/hermes.png" alt="Automatyzacje" width="56"> | **Automatyzacje**<br>Procesy cykliczne i powtarzalne zadania |
| <img src="assets/avatars/motion.png" alt="Wideo" width="56"> | **Wideo**<br>Rolki, Shorts i montaż | <img src="assets/avatars/pulse.png" alt="Social media" width="56"> | **Social media**<br>Kalendarz treści i publikacje |
| <img src="assets/avatars/design-3d.png" alt="Projektant 3D" width="56"> | **Projektant 3D**<br>Filmy, Ikony, postacie, sceny | <img src="assets/avatars/content-planner.png" alt="Content Planner" width="56"> | **Content Planner**<br>Writer-ready briefs for search results and AI answers, from your keywords or Search Console |
| <img src="assets/avatars/image-gemini.png" alt="IMAGE GEMIN" width="56"> | **IMAGE GEMIN**<br>Narzędzie obrazowe · Gemini | <img src="assets/avatars/image-gpt.png" alt="IMAGE GPT" width="56"> | **IMAGE GPT**<br>Narzędzie obrazowe · GPT Image |

W kanale **Sztab** pracuje 12 osób z podstawowego zespołu. Projektant 3D, Content Planner i narzędzia obrazowe są dostępne jako osobne profile. Prywatne integracje wymagają własnej konfiguracji.

## Instalacja z czatu

Wklej poniższy prompt w czacie lokalnego agenta OpenBot z dostępem do terminala i narzędzi zarządzania zespołem. To pakiet instalowany przez agenta z czatu. Obsługa natywnego importu pluginu z linku pozostaje niepotwierdzona. Użyj konta, które może tworzyć agentów i zatwierdzać dostęp do folderów. Instalator plików wymaga Pythona 3.12 lub nowszego i systemu plików obsługującego dowiązania twarde, np. NTFS.

> Zainstaluj OpenBot Business Starter z https://github.com/aievolutionpl/OpenBot-Business-Starter. Użyj INSTALL.md i manifest.json z tego samego commita. Skonfiguruj wspólny folder, zespół i narzędzia obrazowe z portretami oraz skillami, a potem uruchom próbę gotowości. Jeśli instalacja już się zaczęła, uzupełnij brakujące elementy.

OpenBot może pokazać karty zatwierdzenia dostępu do nowego wspólnego folderu. Po instalacji znajdziesz zespół w sekcji **JARVIS Workspace**. Zacznij rozmowę w **Sztabie** albo napisz wprost do **Kierownika Jarvisa**.

## Od czego zacząć

> Poproś Marketing o szkic posta dla fikcyjnej kawiarni Kłos. Niech Kontrola jakości sprawdzi, czy tekst ma jedno jasne wezwanie do działania. Zapisz wynik i dowód sprawdzenia na tablicy zadań.

Zadanie próbne działa na fikcyjnych danych. Poczta, kalendarz i publikacje wymagają usług samodzielnie podłączonych przez właściciela.

**IMAGE GEMIN** (Gemini) i **IMAGE GPT** są osobnymi profilami narzędziowymi. Do generowania potrzebują dostępnego dostawcy i obsługującego obrazy narzędzia w danym profilu. Mogą przygotować gotowy prompt, gdy nie mają dostępu do generowania.

Portrety zespołu zachowują oryginalne tła. Tło czatu korzysta z ustawień użytkownika w OpenBot.

## Co sprawdzono

Wersja 0.3.0 odwzorowuje nazwy i grafiki profili JARVIS z OpenBot. Testy plików uruchomisz poleceniem `python -m unittest discover -s tests`. Konfiguracja całego zespołu z jednego promptu wymaga jeszcze próby na czystym OpenBot.
