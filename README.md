# OpenBot Business Starter

Pełny zespół JARVIS w OpenBot. Koordynator, jedenastu specjalistów, dwa narzędzia obrazowe i wspólny folder z zadaniami, projektami, wynikami oraz dowodami. Każdy profil ma własny portret lub ikonę oraz skill przypisany do swojej roli.

| Profil | Rola | Profil | Rola |
| --- | --- | --- | --- |
| <img src="assets/avatars/jarvis.png" alt="Portret Jaxa" width="56"> | Jax Szefowski · Koordynator | <img src="assets/avatars/atlas.png" alt="Portret Kaza" width="56"> | Kaz Młotek · Programista |
| <img src="assets/avatars/nova.png" alt="Portret Zoey" width="56"> | Zoey Pióro · Marketing | <img src="assets/avatars/pixel.png" alt="Portret Tami" width="56"> | Tami Kreska · Grafik |
| <img src="assets/avatars/vega.png" alt="Portret Babs" width="56"> | Babs Dealowska · Sprzedaż | <img src="assets/avatars/orion.png" alt="Portret Micka" width="56"> | Mick Orłowski · Research i SEO |
| <img src="assets/avatars/athena.png" alt="Portret Mary" width="56"> | Mara Książek · Wiedza firmy | <img src="assets/avatars/echo.png" alt="Portret Jaya" width="56"> | Jay Listowski · Organizator |
| <img src="assets/avatars/sentinel.png" alt="Portret Zacka" width="56"> | Zack Czarny · Kontrola jakości | <img src="assets/avatars/hermes.png" alt="Portret Iggy’ego" width="56"> | Iggy Trybik · Automatyzacje |
| <img src="assets/avatars/motion.png" alt="Portret Andy’ego" width="56"> | Andy Klatka · Wideo | <img src="assets/avatars/pulse.png" alt="Portret Loli" width="56"> | Lola Viralska · Social media |
| <img src="assets/avatars/image-gemini.png" alt="Ikona IMAGE GEMINI" width="56"> | IMAGE GEMINI · Generowanie obrazów | <img src="assets/avatars/image-gpt.png" alt="Ikona IMAGE GPT" width="56"> | IMAGE GPT · Generowanie obrazów |

## Instalacja z czatu

Wklej poniższy prompt w czacie lokalnego agenta OpenBot z dostępem do terminala i narzędzi zarządzania zespołem. To pakiet instalowany przez agenta z czatu. Obsługa natywnego importu pluginu z linku pozostaje niepotwierdzona. Użyj konta, które może tworzyć agentów i zatwierdzać dostęp do folderów. Instalator plików wymaga Pythona 3.12 lub nowszego i systemu plików obsługującego dowiązania twarde, np. NTFS.

> Zainstaluj OpenBot Business Starter z https://github.com/aievolutionpl/OpenBot-Business-Starter. Użyj INSTALL.md i manifest.json z tego samego commita. Skonfiguruj wspólny folder, zespół i narzędzia obrazowe z portretami oraz skillami, a potem uruchom próbę gotowości. Jeśli instalacja już się zaczęła, uzupełnij brakujące elementy.

OpenBot może pokazać karty zatwierdzenia dostępu do nowego wspólnego folderu. Po instalacji znajdziesz zespół w sekcji **JARVIS Workspace**. Zacznij rozmowę w **Sztabie JARVIS** albo napisz wprost do **Jaxa Szefowskiego**.

## Od czego zacząć

> Poproś Zoey o szkic posta dla fikcyjnej kawiarni Kłos. Niech Zack sprawdzi, czy tekst ma jedno jasne wezwanie do działania. Zapisz wynik i dowód sprawdzenia na tablicy zadań.

Zadanie próbne działa na fikcyjnych danych. Poczta, kalendarz i publikacje wymagają usług samodzielnie podłączonych przez właściciela.

**IMAGE GEMINI** i **IMAGE GPT** są osobnymi profilami narzędziowymi. Do generowania potrzebują dostępnego dostawcy i obsługującego obrazy narzędzia w danym profilu. Mogą przygotować gotowy prompt, gdy nie mają dostępu do generowania.

Portrety zespołu zachowują oryginalne tła. Wygląd czatu ustawia się w OpenBot, w **Ustawienia → Wygląd → Tło czatu**. Konfiguracja pakietu korzysta z bieżącego motywu użytkownika.

## Co sprawdzono

Pakiet jest kandydatem do pierwszego wydania. Testy plików uruchomisz poleceniem `python -m unittest discover -s tests`. Konfiguracja całego zespołu z jednego promptu wymaga jeszcze próby na czystym OpenBot.
