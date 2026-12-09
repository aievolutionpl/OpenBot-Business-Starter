# Blokery, uwagi, rotacja układów i ocena

## Blokery (projekt nie wychodzi, dopóki są)

| Bloker | Jak poznać | Co zamiast |
|---|---|---|
| Szablon nr 1 | wycentrowane hero → trzy identyczne karty → CTA → stopka | jeden z układów z rotacji niżej |
| Tekst zastępczy | lorem ipsum, „Twój nagłówek tutaj”, obrazki z placehold.co | prawdziwa treść albo jawny znacznik [BRAK: zdjęcie produktu] |
| Slogany z automatu | „Odkryj przyszłość”, „Unlock”, „Elevate”, „Przenieś na wyższy poziom” | co produkt robi, dla kogo, za ile |
| Zepsute polskie znaki | krzaki zamiast ą, ę, ż (brak `meta charset`) | `<meta charset="utf-8">` i sprawdzenie na zrzucie |
| Brak wersji mobilnej | brak `meta viewport`, poziomy scroll na 390 px | viewport, układ jednokolumnowy, test `shots.py` |
| Nieczytelny tekst | kontrast poniżej 4.5:1 dla zwykłego tekstu | ciemniejszy tekst albo jaśniejsze tło |
| Sprawdzone „na oko” | brak zrzutów, a raport mówi „wygląda dobrze” | `shots.py`, trzy PNG obejrzane |

## Uwagi (każda z osobna może być OK, kilka naraz to slop)

**Kolory**
- domyślny fiolet/indygo Tailwinda (#6366f1, #8b5cf6, #7c3aed)
- krem #F4F1EA + szeryf + terakota #D97757
- prawie-czerń #0B0B0B z kwaśnozielonym akcentem
- gradient w napisie, gradientowe „poświaty” w tle

**Szablonowe ozdobniki**
- etykieta WERSALIKAMI z rozstrzeleniem nad każdym nagłówkiem
- napisy „A · B · C” i „SŁOWO — fragment”
- strzałka → w każdym przycisku
- numeracja 01/02/03, gdy to nie są kolejne kroki
- akcent kolorem na jednym słowie nagłówka
- monospace w etykietach bez powodu
- emoji jako ikony

**Karty i głębia**
- identyczne zaokrąglone karty z cieniem rgba(0,0,0,.1)
- szklane karty (backdrop-blur) bez związku z marką
- trzy poziomy cieni na jednej stronie

**Ruch**
- fade-slide-up na każdej sekcji
- animacje, które niczego nie tłumaczą

**Tekst w interfejsie**
- przyciski typu „Zacznij teraz”, „Dowiedz się więcej” zamiast „Zamów chleb na jutro”
- błędy, które przepraszają zamiast mówić, co zrobić
- Każde Słowo Wielką Literą w nagłówkach
- linie tekstu dłuższe niż ok. 80 znaków

## Obrazy generowane (reklamy, miniatury)

| Bloker | Co zamiast |
|---|---|
| zniekształcone litery, błędne polskie znaki | tekst dodany osobno w edytorze |
| dłonie, twarze, produkty z błędami anatomii/kształtu | nowa generacja albo inny kadr |
| logo marki wymyślone przez model | prawdziwe logo z pliku klienta |
| neonowe fale, lewitujące kształty 3D, „cyfrowy mózg” jako tło | zdjęcie produktu, ludzi, miejsca albo prosta grafika z marki |
| obiecane na grafice coś, czego nie ma w ofercie | tylko zatwierdzone twierdzenia |

## Rotacja układów (wybierz inny niż w ostatnim projekcie)

```
A. Podział asymetryczny      B. Wielka liczba             C. Lista z obrazem
+------------+------+       +----------------------+     +------+---------------+
| Nagłówek   | foto |       |   14 zł              |     | foto | 1. krok       |
| tekst      |      |       |   chleb na jutro     |     |      | 2. krok       |
| [przycisk] |      |       |   [przycisk]         |     |      | 3. krok       |
+------------+------+       +----------------------+     +------+---------------+

D. Gazeta / magazyn          E. Porównanie (tabela)       F. Pełnoekranowe zdjęcie
+-----+-----+-----+         +--------+-------+------+    +----------------------+
| duży tytuł      |         |        | My    | Oni  |    |  zdjęcie             |
+-----+-----------+         | cena   | ✓     | —    |    |      tekst na dole   |
| kol | kol | kol |         | dowóz  | ✓     | ✓    |    |      [przycisk]      |
+-----+-----+-----+         +--------+-------+------+    +----------------------+
```

## Tabela ocen (0–10 za każdy punkt, wynik × 10 / 10 kryteriów = %)

| Kryterium | Pytanie |
|---|---|
| Cel | Czy w 5 sekund wiadomo, co to jest i co zrobić? |
| Marka | Czy bez logo da się zgadnąć, czyja to strona? |
| Hierarchia | Czy oko wie, gdzie patrzeć najpierw, potem, na końcu? |
| Typografia | Czy kroje i rozmiary mają powód? |
| Kolor | Czy paleta wynika z marki i ma ≤ 6 kolorów? |
| Układ | Czy to nie szablon nr 1? |
| Treść | Czy teksty przeszły humanizer (0 blokerów)? |
| Mobile | Czy na 390 px jest czytelnie i bez poziomego scrolla? |
| Dostępność | Kontrast, alt dla obrazków, fokus widoczny? |
| Detal | Odstępy, wyrównania, stany przycisków, brak literówek? |

Próg: **75%** i **0 blokerów**.
