# Podłącz inne narzędzie AI do workspace

Ten wspólny folder (`jarvis-workspace`) jest gotowy nie tylko dla 16 profili OpenBot, ale także dla narzędzi terminalowych i edytorów, które czytają Markdown oraz katalog `.agents/skills/`.

## Wybierz tryb pracy

- **OpenBot (domyślny zespół):** kieruj zlecenia do **Kierownika zespołu** albo na kanał **Sztab**. Każdy z 16 profili ma ten folder w dozwolonych ścieżkach i korzysta ze wspólnej tablicy zadań.
- **Hermes Agent:** otwórz ten katalog w Hermesie, przeczytaj [START_HERE.md](START_HERE.md), przejrzyj `.agents/skills/` i dopiero potem uruchom `hermes skills trust`, aby włączyć lokalne skille.
- **Codex, Cursor, OpenCode lub Copilot:** otwórz ten folder jako projekt. Narzędzia automatycznie czytają [AGENTS.md](AGENTS.md) i odkrywają `.agents/skills/`.
- **Claude Code:** jeśli instalator był uruchomiony z flagą `--claude`, skille zostały skopiowane również do `.claude/skills/`, a [CLAUDE.md](CLAUDE.md) automatycznie dołącza `@AGENTS.md`.
- **Gemini CLI:** korzysta z [GEMINI.md](GEMINI.md) (dołącza `@AGENTS.md`) i katalogu `.agents/skills/`.
- **Dowolny czat bez bezpośredniego dostępu do dysku:** uruchom `py -3 tools/route.py --stdin --json` albo wybierz procedurę z [SKILL_MAP.md](SKILL_MAP.md), wklej jej `SKILL.md` z briefem i poproś o szkic oznaczony nazwą pliku docelowego.

## Pierwszy rytm pracy

1. Otwórz [ACTIVE_CONTEXT.md](ACTIVE_CONTEXT.md) i [TASKS.md](TASKS.md).
2. Zapisz brief projektu w `projects/<nazwa>/brief.md` (zobacz [templates/CONTEXT.md](templates/CONTEXT.md)).
3. Wyniki zapisuj w `output/<ID>/`, dowody w `evidence/<ID>/`, a paragon utwórz przez `py -3 tools/receipt.py <ID> --file ...`.
4. Pełny opis raportowania, dziennika aktywności i przeglądów znajdziesz w [GUIDE.md](GUIDE.md), zasady pamięci w [PROJECT_MEMORY.md](PROJECT_MEMORY.md), a zewnętrzne katalogi w [SKILL_CATALOG.md](SKILL_CATALOG.md).
