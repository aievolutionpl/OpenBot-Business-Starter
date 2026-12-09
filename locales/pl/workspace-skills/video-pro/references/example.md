# Przykład (fikcyjna piekarnia, rolka 20 s)

## Brief

- Dla kogo: mieszkańcy Mokotowa i biura w promieniu 3 km.
- Platforma: Instagram Reels, 1080×1920.
- Jedna myśl: świeży chleb na zakwasie rano, z dowozem do biura.
- Akcja widza: zamówienie na jutro do 20:00.
- Materiał: 6 nagrań z telefonu (poziomych), muzyka z biblioteki bez tantiem.

## Scenopis

| Czas | Obraz | Tekst na ekranie | Dźwięk |
|---|---|---|---|
| 0–2 s | nóż kroi bochenek, zbliżenie | 6:30. Pierwszy chleb. | chrupnięcie |
| 2–5 s | piec, otwierane drzwiczki | 16 godzin zakwasu | szum pieca |
| 5–10 s | półki zapełniają się | Żytni, orkiszowy, pszenny | muzyka cicho |
| 10–15 s | kurier z torbą przy biurowcu | Dowozimy do biur do 3 km | kroki |
| 15–20 s | kanapka na biurku | Zamów do 20:00. Jutro rano u Ciebie. | muzyka |

## Produkcja

1. Każde nagranie przez przepis 1 (pion z rozmytym tłem) i przepis 2 (cięcie).
2. Sklejenie (przepis 7), napisy (przepis 3), muzyka z wyciszaniem (przepis 6), głośność (przepis 4).
3. Stykówka (przepis 8) obejrzana, poprawione jedno za długie ujęcie.

## Kontrola

`video_qa.py rolka.mp4 --platform reels` → PASS: h264 1080x1920, 30 fps, 20 s, -14 LUFS, true peak -1.6 dBTP.
(Liczby w tym przykładzie są ilustracyjne. Prawdziwy test przepisów: patrz nagłówek `ffmpeg.md`.)

## Oddane

`rolka.mp4`, `napisy.srt`, `okladka.jpg`, opis posta od Social media, wynik `video_qa.py`. Publikacja czeka na zgodę.
