# Projekty

Załóż osobny podfolder dla każdego projektu lub klienta (`projects/<nazwa>/`). Zapisz cel, brief, materiały i źródła (najlepiej na bazie `templates/CONTEXT.md`). Dane dostępowe i hasła trzymaj wyłącznie w narzędziu do zarządzania sekretami OpenBot.

**Firmy-klienci** dostają folder poleceniem `py -3 tools/client.py add "<Firma>" --url <strona> --crawl` (skill `workspace-client-onboarding`): `client.json`, `CLIENT.md`, `CONTEXT.md`, `brief.md`, `reference/`, `assets/` i `brain/` (mózg firmy). Audyt rusza automatycznie; `py -3 tools/client.py context <slug> --role <rola>` mówi każdemu subagentowi, co wczytać. `brain/` i `assets/` nie trafiają do Gita.
