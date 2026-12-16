# Projekty

Załóż osobny podfolder dla każdego projektu lub klienta (`projects/<nazwa>/`). Zapisz cel, brief, materiały i źródła (najlepiej na bazie `templates/CONTEXT.md`). Dane dostępowe i hasła trzymaj wyłącznie w narzędziu do zarządzania sekretami OpenBot.

**Nową firmę** dodaj poleceniem `py -3 tools/client.py add "<Firma>" --url <strona>` ze skilla `workspace-client-onboarding`. Powstaną lokalne `client.json`, `CLIENT.md`, `CONTEXT.md`, `brief.md`, `reference/`, `assets/` i `brain/`. Pobranie strony wymaga wyraźnej zgody. `py -3 tools/client.py context <slug> --role <rola> --json` zwraca numer audytu, pliki i ostrzeżenia dla danej roli. `brain/` i `assets/` pozostają poza Gitem.
