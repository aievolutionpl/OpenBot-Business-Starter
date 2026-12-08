# Hooki, struktura i tempo

## Wzory hooków (1–2 s, działają bez dźwięku)

| Wzór | Przykład (fikcyjna piekarnia) | Kiedy |
|---|---|---|
| Wynik na start | Bochenek wyjmowany z pieca, tekst „6:30. Pierwszy chleb.” | produkt wygląda dobrze sam z siebie |
| Konkretna liczba | „14 zł i 16 godzin zakwasu” | cena lub proces jest argumentem |
| Błąd widza | „Chleb z marketu nie jest na zakwasie. Sprawdź etykietę.” | edukacja, porównanie |
| Przed/po | pusta półka 9:05 vs. pełna 6:30 | zmiana, efekt, transformacja |
| Pytanie z odpowiedzią w filmie | „Ile trwa prawdziwy zakwas?” | seria edukacyjna |
| POV / scena | „POV: jesteś pierwszy w kolejce o 6:25” | lifestyle, społeczność |
| Ruch w pierwszej klatce | ręka kroi chleb, chrupnięcie | ASMR, jedzenie, produkt fizyczny |

Unikaj: „Cześć, dzisiaj pokażę wam…”, logo przez 2 s na starcie, czarny ekran, pytania bez odpowiedzi w filmie („Czy wiesz, że…?”), clickbait, którego film nie spełnia.

## Struktura (rolka 15–30 s)

| Czas | Część | Co się dzieje |
|---|---|---|
| 0–2 s | Hook | obraz + tekst, który zatrzymuje kciuk |
| 2–6 s | Napięcie | problem, pytanie, obietnica wyniku |
| 6–22 s | 2–4 momenty | każdy moment = nowy obraz i jedna informacja |
| 22–27 s | Wynik | to, co obiecał hook |
| 27–30 s | CTA | konkretna akcja: „Zamów na jutro do 20:00, link w bio” |

Pętla: ostatnia klatka może płynnie przechodzić w pierwszą, wtedy film ogląda się drugi raz.

## Tempo

- Cięcie co 1,5–3 s w rolkach, co 3–6 s w filmach na YouTube.
- Każde ujęcie ma powód: nowa informacja, ruch albo emocja.
- Napisy: max 2 linie, słowo na raz albo krótka fraza; zsynchronizowane z mową co do 0,1 s.
- Dźwięk: chrupnięcie, stuknięcie, oddech. Mały efekt na cięciu robi więcej niż głośna muzyka.
- Muzyka ściszona pod lektorem (przepis 6 w ffmpeg.md).

## Formaty i długości (orientacyjnie, sprawdź aktualne limity platform)

| Platforma | Format | Długość, która zwykle działa |
|---|---|---|
| Instagram Reels | 1080×1920 | 7–30 s |
| TikTok | 1080×1920 | 15–45 s |
| YouTube Shorts | 1080×1920 | 15–45 s |
| Feed IG/FB | 1080×1350 | 10–30 s |
| YouTube | 1920×1080 | zależnie od tematu |

## Prompty do generacji ujęć (gdy naprawdę trzeba)

Jedno ujęcie = jeden prompt: obiekt, akcja, kamera (ruch, obiektyw), światło, tło, czas trwania, czego nie ma być. Przykład:
„Bochenek żytni na drewnianej desce, nóż kroi pierwszą kromkę, makro 50 mm, kamera stoi, ciepłe światło poranne z okna z lewej, tło rozmyta piekarnia, 4 s, bez tekstu, bez ludzi w kadrze.”
Najpierw wycena, potem zgoda, potem generacja. Zapisz prompt i ID generacji obok pliku.
