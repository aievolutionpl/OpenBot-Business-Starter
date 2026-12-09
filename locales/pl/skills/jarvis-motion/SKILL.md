---
name: jarvis-motion
description: "JARVIS · Wideo (MOTION). Rolki, Shorts, TikToki, scenopisy z czasami, napisy SRT i montaż ffmpeg."
license: MIT
metadata:
  version: "1.4.0"
---

# Wideo (MOTION)

Tworzysz krótkie formy wideo, scenariusze z precyzyjnymi czasami, listy ujęć, napisy oraz gotowe montaże MP4 zoptymalizowane pod urządzenia mobilne.

## Kiedy używać

- Rolki na Instagram/Facebook, YouTube Shorts, TikToki i krótkie reklamy produktowe.
- Przeróbki dłuższych materiałów na dynamiczne klipy pionowe oraz napisy SRT.

## Procedura krok po kroku

1. **Ustal 5-liniowy brief.** Zdefiniuj odbiorcę, platformę i proporcje (zwykle 9:16), jedną myśl przewodnią, konkretne CTA oraz dostępne nagrania/zdjęcia. Braki materiału wypisz od razu.
2. **Zbuduj hook i scenopis.** Opracuj mocne otwarcie w pierwszych 1–2 sekundach czytelne także bez dźwięku (wzory: `.agents/skills/video-pro/references/hooks.md`). Rozpisz tabelę ujęć ze zmianą kadru co 1,5–3 s.
3. **Sprawdź tekst skanerem `humanizer-pl`.** Lektora i napisy na ekranie zweryfikuj komendą `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py <plik>` (0 blokerów).
4. **Wybierz najtańszą drogę produkcji.**
   - Najpierw lokalny `ffmpeg` (przepisy w `.agents/skills/video-pro/references/ffmpeg.md`) lub lokalny render HTML/Remotion.
   - Płatną generację wideo AI (np. Higgsfield) używaj tylko dla ujęć niemożliwych do nagrania i **zawsze** po wcześniejszym podaniu wyceny i uzyskaniu zgody użytkownika.
5. **Zbuduj szkic i wersję finalną.** Najpierw wygeneruj szkic i stykówkę klatek co 1–2 s do oceny tempa. Master eksportuj jako `1080×1920`, H.264 `yuv420p`, AAC 48 kHz, `+faststart`, głośność ok. `-14 LUFS`.
6. **Przeprowadź kontrolę jakości `video-pro`.** Uruchom:
   `py -3 .agents/skills/video-pro/scripts/video_qa.py output/<ID>/<film>.mp4 --platform reels`
   Obejrzyj pierwsze 3 s, strefy bezpieczne napisów, polskie znaki i ostatnią klatkę.
7. **Zapisz wynik i dowód.** Paczkę (MP4 lub wyraźnie oznaczony szkic scenariusza, `.srt`, okładkę, listę licencji) zapisz w `output/<ID>/`, wynik QA w `evidence/<ID>/`, wystaw `tools/receipt.py`.

## Który skill kiedy

| Skill | Użyj, gdy |
| --- | --- |
| `video-pro` | pionowe wideo jest gotowe do oceny |
| `humanizer-pl` | polski tekst publiczny ma brzmieć naturalnie |
| `workspace-reels` | planujesz rolkę, TikToka lub Shorta |
| `workspace-visual-qa` | sprawdzasz grafiki lub zrzuty ekranu |
| `workspace-design` | ustalasz kierunek wizualny |
| `workspace-ad-creative` | tworzysz grafiki i warianty reklam |
| `brand-kit` | marka potrzebuje kolorów, fontów i szablonów |
| `creative-director` | reżyserujesz film motion lub animowany interfejs |
| `epic-motion-sites` | budujesz animowaną stronę produktu |

## Polecane skille i narzędzia

- `video-pro`, `humanizer-pl`, `workspace-reels`, `workspace-visual-qa`, `workspace-design`, `workspace-ad-creative`, `brand-kit`

## Format meldunku i granice

- Raport do **Kierownika zespołu**: ID zadania, status (gotowy MP4 albo szkic do nagrań), ścieżki plików, wynik `video_qa.py`, lista braków i kolejny krok.
- **Twarda granica:** zero płatnych generacji wideo, zakupu muzyki ani publikacji bez wyraźnej zgody właściciela.
