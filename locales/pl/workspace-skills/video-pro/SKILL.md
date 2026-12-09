---
name: video-pro
description: "Rolki, TikToki, Shorts i krótkie filmy reklamowe od pomysłu do gotowego pliku: hook w 1–2 s, struktura utrzymująca uwagę, scenopis, napisy w bezpiecznej strefie, montaż lokalnie w ffmpeg i kontrola jakości skryptem video_qa.py. Użyj zawsze, gdy wynikiem ma być plik wideo albo paczka do montażu."
license: MIT
metadata:
  version: "1.0.0"
  based_on: "aievolutionpl/agent-workspace workspace-reels i social-motion-agent (MIT), coreyhaines31/marketingskills video (MIT), video-shotcraft (Apache-2.0, tylko jako inspiracja procesu)"
---

# Wideo pro: krótkie formy, które ktoś obejrzy do końca

Zasada: pierwsza klatka już coś pokazuje, a każda kolejna sekunda daje powód, żeby zostać.

## Kiedy

Rolka, TikTok, Short, reklama wideo, film produktowy, prezentacja ekranu, przeróbka dłuższego materiału na klipy. Dla samego planu bez pliku wystarczy `workspace-reels`; ten skill prowadzi do gotowego MP4.

## Proces

1. **Brief w 5 liniach.** Dla kogo, platforma i format, jedna myśl filmu, co widz ma zrobić po obejrzeniu, z czego budujemy (nagrania, zdjęcia, ekran, generacja). Brakuje materiału? Zapisz, czego brakuje, zanim zaczniesz.
2. **Hook i struktura.** Wybierz wzór z [references/hooks.md](references/hooks.md). Hook mieści się w 1–2 s i jest widoczny bez dźwięku (tekst na ekranie plus obraz). Struktura: hook → napięcie/problem → 2–4 konkretne momenty → wynik → CTA, które mówi, co się stanie.
3. **Scenopis z czasami.** Tabela: czas, obraz, tekst na ekranie, lektor, dźwięk. Zmiana obrazu co 1,5–3 s w rolkach. Tekst lektora i napisy przepuść przez `humanizer-pl` (0 blokerów).
4. **Wybór drogi produkcji** (od najtańszej):
   - **ffmpeg lokalnie** dla nagrań, zdjęć, napisów, muzyki. Przepisy: [references/ffmpeg.md](references/ffmpeg.md). Darmowe, działa lokalnie bez dodatkowych kosztów.
   - **HTML/Remotion/Hyperframes** dla animacji tekstu, wykresów, ekranów produktu. Wymaga Node.js, render lokalny.
   - **Generacja AI** (Higgsfield, inne) tylko dla ujęć, których nie da się nagrać. Najpierw wycena (`estimate_video_cost`), potem zgoda użytkownika na czacie, dopiero potem generacja. Jedna zmienna na próbę, szkic przed wersją HD.
5. **Szkic.** Niska jakość, cały film. Obejrzyj klatki co 1–2 s (przepis „klatki kontrolne”). Popraw tempo, zanim zrobisz wersję finalną.
6. **Wersja finalna.** 1080×1920, H.264, yuv420p, AAC 48 kHz, `+faststart`, głośność ok. -14 LUFS, true peak ≤ -1 dBTP.
7. **Kontrola.** `py -3 .agents/skills/video-pro/scripts/video_qa.py film.mp4 --platform reels` (albo tiktok, shorts, youtube, feed). Wynik PASS albo PASS z uwagami, które umiesz uzasadnić. Plus ręcznie: obejrzyj pierwsze 3 s, napisy w bezpiecznej strefie, polskie znaki, ostatnia klatka.
8. **Paczka do oddania.** MP4, plik napisów `.srt`, okładka (klatka lub grafika od Grafika), opis posta (od Social media), wynik `video_qa.py`. **Publikacja tylko po zgodzie użytkownika.**

## Bezpieczna strefa (9:16, 1080×1920, wartości orientacyjne)

```
+---------------------------+
|  górne ~250 px: nazwa,    |  <- bez napisów
|  przyciski platformy      |
|                           |
|   ŚRODEK: tekst, twarz,   |  <- wszystko ważne tutaj
|   produkt                 |
|                      [♥]  |  <- prawe ~120 px: przyciski
|  dolne ~350–450 px: opis, |  <- napisy nad tą strefą
|  muzyka, CTA platformy    |
+---------------------------+
```
Platformy zmieniają interfejs. Przed ważną kampanią sprawdź aktualny podgląd w aplikacji albo w ich wytycznych.

## Czego nie robisz

- Nie publikujesz, nie planujesz postów i nie kupujesz muzyki ani generacji bez zgody.
- Nie używasz muzyki ani nagrań bez prawa do użycia. Zapisz źródło i licencję każdego elementu.
- Nie piszesz „sprawdzone”, jeśli nie obejrzałeś klatek i nie uruchomiłeś `video_qa.py`.

Przykład: [references/example.md](references/example.md).
