# Start tutaj — Twój workspace JARVIS

Ten wspólny folder trzyma cały zespół OpenBot oraz inne podłączone narzędzia AI (Codex, Claude Code, Gemini CLI, Cursor, Hermes) w jednym rytmie pracy: te same zadania, pamięć projektów, procedury, wyniki i dowody weryfikacji.

Napisz do **Kierownika zespołu**, podając **cel, termin i materiały**. Kierownik zespołu nada numer zadania w tablicy, przekaże pracę właściwym specjalistom i odbierze wynik przez Kontrolę jakości.

## Co gdzie leży

| Folder / plik | Co zawiera | Zaglądasz, gdy… |
| --- | --- | --- |
| [TEAM.md](TEAM.md) | Skład zespołu (16 profili) i przepływ pracy | chcesz wiedzieć, komu zlecić zadanie |
| `agents/` | Karta każdej z 16 ról (`jarvis.md` … `image-gpt.md`) | sprawdzasz szczegóły konkretnej roli |
| [TASKS.md](TASKS.md) | Tablica zadań prowadzona przez `tools/task.py` | sprawdzasz postęp, terminy i dowody |
| [ACTIVE_CONTEXT.md](ACTIVE_CONTEXT.md) | Bieżący stan pracy i jeden kolejny krok | wracasz po przerwie lub w nowej sesji |
| [projects/](projects/README.md) | Briefy projektów; osobny folder każdej firmy-klienta z jej mózgiem (`tools/client.py`) | zaczynasz projekt, dodajesz firmę lub wczytujesz kontekst |
| [output/](output/README.md) | Gotowe rezultaty (`output/<ID>/`) | odbierasz wynik zadania |
| [evidence/](evidence/README.md) | Dowody testów (`verify.md` i `receipt.json`) | sprawdzasz, co naprawdę zweryfikowano |
| [approvals/](approvals/README.md) | Zapisy zgód właściciela na działania zewnętrzne | coś ma wyjść poza zespół |
| [3d/](3d/README.md) | Sceny, modele i eksporty 3D (`.blend`, `.glb`, `.stl`) | pracuje Projektant 3D |
| `memory/` | [Fakty](memory/FACTS.md), [decyzje](memory/DECISIONS.md), [procedury](memory/SOP.md) | szukasz ustaleń lub zapisujesz nowy fakt |
| `skills/` | 21 playbooków ról (`jarvis-*`; 5 należy do opcjonalnego [pakietu Web Studio](packs/web-studio/README.md)) | agent wykonuje zadanie swojej roli |
| `.agents/skills/` | 61 skilli roboczych, w tym 3 skanery jakości i 4 skrypty kontroli stron | [router](ROUTER.md) lub [mapa](SKILL_MAP.md) wskazuje metodę |
| `tools/` | 10 skryptów CLI (tylko standardowa biblioteka Pythona) | zarządzasz tablicą, faktami, paragonami i routingiem |
| `templates/` | 7 gotowych szablonów notatek, decyzji i przekazań | zakładasz nowy projekt lub raport |
| [appearance/](appearance/README.md) | Tło `Black Dots` (wideo MP4 i obraz JPG) | konfigurujesz wygląd aplikacji OpenBot |
| `dashboard/` | Lokalny podgląd zespołu w stylu Obsidian Glass | chcesz obejrzeć karty zespołu i wyniki w przeglądarce |

## Trzy żelazne zasady

1. **Nic nie wychodzi na zewnątrz bez wyraźnej zgody właściciela** (publikacje, wysyłki, płatności, wdrożenia, usuwanie danych, zmiana kont i uprawnień).
2. **Każde zadanie ma numer, wynik i dowód** w `output/<ID>/` oraz `evidence/<ID>/`, a wyniki publiczne lub ryzykowne sprawdza **Kontrola jakości**.
3. **Żadnych sekretów w plikach.** Hasła, klucze API i prywatne dane klientów trzymaj wyłącznie w bezpiecznych narzędziach OpenBot.

## Trzy skanery jakości przed oddaniem

| Co oddajesz | Polecenie (z katalogu głównego workspace) | Wymagany wynik |
| --- | --- | --- |
| Tekst publiczny | `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py <plik.md>` | `0 blokerów` |
| Strona, HTML, UI | `py -3 .agents/skills/design-anti-slop/scripts/design_slop_check.py <folder>` + `shots.py` | `0 blokerów`, 3 zrzuty obejrzane |
| Wideo | `py -3 .agents/skills/video-pro/scripts/video_qa.py <film.mp4> --platform reels` | `PASS` |

## Pierwsza próba i przydatne komendy

Poproś w czacie **Kierownika zespołu** lub kanał **Sztab**:
> Przekaż Marketingowi przygotowanie jednego szkicu posta dla fikcyjnej kawiarni Kłos. Poproś Kontrolę jakości o sprawdzenie CTA oraz uruchomienie skanera tekstu i zapisz wynik oraz dowód w workspace.

Przydatne polecenia lokalne:

```bash
py -3 tools/check.py                          # sprawdza spójność linków i dowodów
py -3 tools/task.py check                     # sprawdza tablicę TASKS.md
py -3 tools/route.py "Napisz post na IG"      # dobiera skill roboczy
py -3 tools/team_route.py "Zrób stronę WWW"   # wskazuje właściwego specjalistę
py -3 tools/team_fit.py "piekarnia, dużo opinii w Google, rekrutacja"   # którzy agenci opcjonalni pasują
py -3 tools/client.py add "Kłos" --url https://klos.example   # lokalna karta i zadanie audytu
py -3 tools/client.py context klos --role athena --json       # sprawdź auditTask, pliki i ostrzeżenia
# Dopiero po zgodzie właściciela na pobranie strony uruchom tools/client.py audit klos --crawl.
```

Podgląd zespołu w przeglądarce: wejdź do folderu `dashboard/` i uruchom `npm start` (otwiera `http://127.0.0.1:4173`).
