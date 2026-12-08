# Przykład (fikcyjna piekarnia, strona zamówień)

## Wersja „slop” (`test-slop.html`)

Wycentrowane hero, etykieta „NOWOŚĆ · AI · 2026”, gradient fiolet → purpura w nagłówku „Odkryj przyszłość pracy”, przycisk „Zacznij teraz →”, trzy identyczne karty z emoji i lorem ipsum, font Inter, tło #0B0B0B.

`design_slop_check.py`: 5 blokerów (szablon nr 1, slogan, lorem, brak charset, brak viewport), 12 uwag.

## Plan przed poprawką

- Cel: sąsiad z Mokotowa zamawia chleb na jutro w 20 sekund z telefonu.
- Paleta: papier #EEF1EC, tusz #1D2B24, zieleń zakwasu #2F7D4F (akcent, tylko przycisk), biały na przycisku.
- Typografia: Fraunces (szeryf z charakterem) do nagłówka i tekstu, nic więcej.
- Układ: A (podział asymetryczny), na telefonie jedna kolumna.
- Zasady: godzina i cena są w nagłówku; jeden przycisk; zero ozdobników.

## Wersja poprawiona (`test-clean.html`)

`design_slop_check.py`: 0 blokerów, 0 uwag.
`shots.py`: trzy zrzuty, bez poziomego scrolla; zgłoszony brak `chleb.jpg` (w przykładzie celowo, w prawdziwym projekcie to bloker do uzupełnienia).

Pierwsza wersja „czysta” miała dwa błędy widoczne dopiero na zrzucie: krzaki zamiast polskich liter i układ, który nie składał się na telefonie. Dlatego zrzuty są obowiązkowe.
