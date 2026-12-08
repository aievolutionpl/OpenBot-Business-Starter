# Mapa integracji (opcjonalne, domyślnie niepodłączone)

Pakiet startowy nie zakłada, że zewnętrzne usługi są podłączone. Przed użyciem każdej integracji przetestuj dostęp w trybie odczytu i zapisz wynik, a brak dostępu oznacz jako blokadę lub pracuj w trybie szkicu.

| System / usługa | Właściciel roli | Wymaganie wstępne | Domyślny tryb |
| --- | --- | --- | --- |
| Dostawcy modeli (Claude, Codex, Gemini) | `JARVIS` | Zalogowany dostawca w tej instancji OpenBot | Wykrycie dostępności |
| Generatory obrazów | `IMAGE-GEMINI`, `IMAGE-GPT` | Aktywny dostawca obrazów i zgoda na ewentualny koszt | Obraz albo szkic promptu |
| Blender / narzędzia 3D | `DESIGN-3D` | Lokalny Blender / Blender MCP lub środowisko Three.js | Lokalny eksport / specyfikacja |
| GitHub / Supabase / Vercel | `ATLAS` | Autoryzowany łącznik lub CLI z ograniczonym zakresem | Tylko odczyt / gałąź robocza |
| Poczta / Kalendarz / Dysk | `ECHO`, `ATHENA` | Logowanie użytkownika w przeglądarce lub łącznik OAuth | Szkic / tylko odczyt |
| Search Console / Meta Ads | `CONTENT-PLANNER`, `ORION`, `VEGA` | Podpięte konto reklamowe lub GSC (najpierw odczyt) | Szkic / tylko odczyt |
| Postiz / YouTube / Discord | `PULSE` | Podłączone kanały społecznościowe i zgoda na wpis | Tylko szkic i kalendarz |
| Generatory wideo (np. Higgsfield) | `MOTION` | Zatwierdzony łącznik, wycena i zgoda na koszt w czacie | Lokalny ffmpeg / scenariusz |
| CRM | `VEGA` | Zatwierdzony CRM i odizolowane rekordy klientów | Szkic / tylko odczyt |
| Hermes Agent | `HERMES` | Lokalny Hermes + `hermes skills trust` w workspace | Harmonogramy wyłączone |
