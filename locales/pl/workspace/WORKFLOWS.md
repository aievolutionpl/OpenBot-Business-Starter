# Gotowe przepływy pracy zespołu

Wszystkie przepływy działają we wspólnym katalogu `jarvis-workspace` (`projects/`, `output/<ID>/`, `evidence/<ID>/`, `approvals/`). Przepływy cykliczne pozostają wyłączone do czasu wyraźnej zgody właściciela.

| Zdarzenie / potrzeba | Kolejność ról | Wynik |
| --- | --- | --- |
| Poranek w dni robocze | `ECHO` + `ORION` → `JARVIS` | Przegląd poczty, kalendarza, radar zmian i 3 priorytety |
| Firma dołącza do workspace | `JARVIS` (lokalne `tools/client.py add`) → `ATHENA` (ten sam `auditTask`, pobranie strony wyłącznie za zgodą) → `SENTINEL` (niezależna kontrola) | Karta firmy, stan gotowości i dowody lub opis blokady. Przekazanie w OpenBot opisuje `workspace-client-onboarding`. |
| Nowy brief klienta | `VEGA` → `ATHENA` → `NOVA` → `SENTINEL` | Baza faktów klienta i szkic pierwszej kampanii |
| Nowa strona lub aplikacja | `ATLAS` + `ORION` → `PIXEL` → `SENTINEL` | Przetestowany kod, audyt SEO i zrzuty podglądu |
| Pakiet treści tygodniowych | `CONTENT-PLANNER` + `NOVA` → `PIXEL` + `MOTION` → `PULSE` → `SENTINEL` | Briefy, grafiki, rolki, kalendarz i kontrola QA |
| Modelowanie i sceny 3D | `DESIGN-3D` → `PIXEL` → `SENTINEL` | Eksport 3D (BLEND/GLB/STL), podgląd i weryfikacja |
| Awaria testów lub CI | `HERMES` → `ATLAS` → `SENTINEL` | Odtworzenie błędu, poprawka i dowód regresji |
| Follow-up sprzedażowy | `VEGA` → `JARVIS` | Szkic wiadomości gotowy do decyzji (zero auto-wysyłki) |
| Raport miesięczny | `ORION` + `NOVA` → `SENTINEL` → `JARVIS` | Raport KPI z definicjami i datami źródeł |

Wszystkie pliki publiczne przed oddaniem do `SENTINEL` przechodzą przez właściwy skaner w `.agents/skills/` (`humanizer-pl`, `design-anti-slop` lub `video-pro`).
