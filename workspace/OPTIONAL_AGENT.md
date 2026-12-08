# Dodawanie opcjonalnych ról po instalacji

Po potwierdzeniu gotowości podstawowego zespołu (16 profili) możesz rozszerzyć go o kolejne specjalizacje, na przykład:

- **Analityk finansów (`LEDGER`)** — analiza kosztów, marż i raportów CSV (domyślnie wyłącznie odczyt; zero przelewów i zmian rozliczeń).
- **Obsługa klienta (`CARE`)** — kategoryzacja zgłoszeń i szkice odpowiedzi (wysyłka wyłącznie po akceptacji).
- **Trener / Projektant szkoleń (`COACH`)** — materiały szkoleniowe, ćwiczenia i notatki trenera.
- **Analityk KPI (`METRIC`)** — tablice wyników, lejki i porównania okresów.

Aby dodać nową rolę, utwórz jej kartę w `agents/<id>.md`, dedykowany skill w `skills/jarvis-<id>/SKILL.md`, zaktualizuj `team.json` i zarejestruj profil w OpenBot dopiero po zatwierdzeniu zakresu przez właściciela.
