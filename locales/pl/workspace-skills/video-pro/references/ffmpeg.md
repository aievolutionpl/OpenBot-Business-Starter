# Przepisy ffmpeg (sprawdzone na Windows, ffmpeg z WinGet)

Wszystkie polecenia uruchamiaj **w folderze z plikami**. Wtedy ścieżka do napisów jest krótka i nie trzeba escapować `C:\`.
Wszystkie 10 przepisów przetestowano 2026-12-07 na plikach testowych. Przepisy 1–4 na klipie 16:9 z czarnym startem i cichym dźwiękiem: `video_qa.py` przeszedł z FAIL na PASS (1080x1920, -14.0 LUFS, polskie znaki w napisach poprawne).

## 1. Poziome 16:9 → pionowe 9:16 z rozmytym tłem

```bash
ffmpeg -i wejscie.mp4 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -movflags +faststart pion.mp4
```
Przycięcie do środka zamiast rozmytego tła: `-vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=yuv420p"`.

## 2. Wycięcie początku (czarny ekran, „eee”)

`-ss 1` **przed** `-i` przeskakuje pierwszą sekundę. Koniec: `-t 30` (długość) albo `-to 00:00:30`.

## 3. Wypalone napisy z polskimi znakami, nad dolną strefą interfejsu

```bash
ffmpeg -i pion.mp4 -vf "subtitles=napisy.srt:force_style='FontName=Arial,FontSize=13,Bold=1,Outline=2,Shadow=0,Alignment=2,MarginV=70'" -c:v libx264 -crf 20 -c:a copy -movflags +faststart z_napisami.mp4
```
- Plik `.srt` zapisz w UTF-8.
- `FontSize` i `MarginV` są w skali 288 px wysokości (domyślna skala SRT). `MarginV=70` to ok. 24% od dołu, czyli nad opisem posta.
- Max 2 linie, ok. 32 znaki na linię. Słowo kluczowe możesz wyróżnić osobnym plikiem `.ass`.

## 4. Głośność pod social media (-14 LUFS)

```bash
ffmpeg -i z_napisami.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k glosnosc.mp4
```
Przepisy 1–4 można złączyć w jedno polecenie (filtry obrazu w `-filter_complex`, dźwięk w `-af`), jak w teście.

## 5. Zdjęcia → film (pokaz slajdów, 2,5 s na zdjęcie, lekki zoom)

```bash
ffmpeg -framerate 1/2.5 -i zdj%02d.jpg -vf "scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,zoompan=z='min(zoom+0.0008,1.1)':d=75:s=1080x1920:fps=30,format=yuv420p" -c:v libx264 -crf 20 -r 30 slajdy.mp4
```

## 6. Muzyka pod lektorem (ściszanie, gdy ktoś mówi)

```bash
ffmpeg -i film_z_lektorem.mp4 -i muzyka.mp3 -filter_complex "[1:a]volume=0.5[m];[m][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[duck];[0:a][duck]amix=inputs=2:duration=first:dropout_transition=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k z_muzyka.mp4
```

## 7. Sklejanie klipów (te same parametry)

Plik `lista.txt`: linie `file 'klip1.mp4'`, `file 'klip2.mp4'`, potem:
```bash
ffmpeg -f concat -safe 0 -i lista.txt -c copy calosc.mp4
```
Klipy z różnych źródeł najpierw przepuść przez przepis 1, żeby miały ten sam rozmiar i fps.

## 8. Klatki kontrolne (co 2 s, do obejrzenia)

```bash
ffmpeg -i film.mp4 -vf "fps=1/2,scale=270:-2,tile=6x2" -frames:v 1 stykowka.png
```
Jedna stykówka z 12 klatkami. Obejrzyj ją przed oddaniem.

## 9. Okładka z wybranej sekundy

```bash
ffmpeg -ss 3.2 -i film.mp4 -frames:v 1 -q:v 2 okladka.jpg
```

## 10. Pierwsze 3 sekundy jako GIF do podglądu w czacie

```bash
ffmpeg -t 3 -i film.mp4 -vf "fps=12,scale=320:-2:flags=lanczos" podglad.gif
```
