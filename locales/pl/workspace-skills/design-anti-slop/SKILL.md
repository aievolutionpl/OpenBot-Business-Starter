---
name: design-anti-slop
description: "Projektuj strony, ekrany, banery i grafiki tak, żeby nie wyglądały jak szablon z AI. Proces w 8 krokach, lista blokerów, skaner kodu (design_slop_check.py) i zrzuty 1440/768/390 (shots.py). Użyj przed oddaniem każdej strony, landing page'a, ekranu aplikacji, karuzeli albo reklamy."
license: MIT (proces i skrypty) + Apache-2.0 (fragmenty listy wzorców, patrz LICENSE)
metadata:
  version: "1.0.0"
  based_on: "aievolutionpl/agent-design-taste @1ca7019 (MIT), anthropics/skills frontend-design @c82f95b (Apache-2.0)"
---

# Design bez „AI-slopu”

Slop to projekt, który wygląda jak setki innych z tego samego modelu: wycentrowany nagłówek, trzy identyczne karty, fioletowy gradient, strzałka w przycisku. Nikt tego nie zapamięta i nikt nie pomyśli, że to konkretna marka.

Kolejność ważności, gdy coś się gryzie: **marka > dostępność > cel produktu > styl > tokeny > Twój gust**.

## Proces (8 kroków)

1. **Zrozum.** Kto to ogląda, na czym (telefon czy monitor), co ma zrobić po obejrzeniu. Wczytaj kartę marki (`workspace-company-brain`), jeśli jest. Brak marki = zapisz założenia.
2. **Plan na papierze, zanim powstanie kod albo prompt:**
   - paleta 4–6 kolorów w hex, z rolą każdego (tło, tekst, akcent, stan błędu),
   - role typografii: nagłówek, tekst, drobne; kroje dobrane do charakteru marki, nie z przyzwyczajenia,
   - szkic układu w ASCII (patrz [references/blockers.md](references/blockers.md), „rotacja układów”),
   - 2–3 zasady projektu jednym zdaniem każda („liczby są największe na stronie”).
3. **Przegląd planu względem briefu.** Czy plan odpowiada na cel z kroku 1? Czy nie jest szablonem nr 1? Popraw plan, dopiero potem buduj.
4. **Odwagę wydaj w jednym miejscu.** Jeden mocny element (wielka liczba, nietypowe zdjęcie, kolor, układ). Reszta spokojna.
5. **Buduj.** Tokeny jako zmienne CSS. Prawdziwe teksty, nie lorem ipsum. Teksty przepuść przez `humanizer-pl`.
6. **Skan kodu.** `py -3 .agents/skills/design-anti-slop/scripts/design_slop_check.py <plik albo folder>`. Blokery = 0.
7. **Zrzuty.** `py -3 .agents/skills/design-anti-slop/scripts/shots.py <plik.html albo URL> <folder>`. Obejrzyj wszystkie trzy PNG. Skrypt zgłasza poziomy scroll i brakujące obrazki. **Nie piszesz „sprawdzone wizualnie” bez zrzutów.**
8. **Ocena i poprawki.** Wypełnij tabelę ocen z [references/blockers.md](references/blockers.md). Próg oddania: 75/100 i 0 blokerów. Poniżej progu poprawiasz i wracasz do kroku 6.

## Grafiki generowane (reklamy, miniatury, posty)

- Grafik generuje obrazy przez `Image GPT` / `Image Gemini` (albo inny dostępny dostawca); płatne generacje wyłącznie po wycenie i zgodzie użytkownika.
- W prompcie opisz układ, kolory w hex, miejsce na tekst i to, czego ma nie być („bez neonowego fioletu, bez lewitujących sześcianów, bez abstrakcyjnych fal”).
- Tekst na grafice dodawaj osobno (HTML/SVG/edytor), jeśli model psuje litery. Zawsze sprawdzasz polskie znaki na powiększeniu.
- Ocena gotowego obrazu: `workspace-visual-qa` plus blokery z sekcji „Obrazy” w [references/blockers.md](references/blockers.md).

## Co oddajesz

- plan (paleta, typografia, szkic, zasady),
- plik albo grafika,
- wynik `design_slop_check.py` i trzy zrzuty (dla stron),
- tabela ocen z wynikiem i listą świadomie zostawionych uwag.

## Czego nie robisz

- Nie publikujesz i nie wdrażasz bez zgody.
- Nie kopiujesz cudzej strony ani marki 1:1.
- Nie oddajesz projektu z placeholderami bez wyraźnego oznaczenia, czego brakuje.

Przykład: [references/example.md](references/example.md). Pliki testowe: `references/test-slop.html` (zły), `references/test-clean.html` (dobry).
