# Workspace backdrop: Black Dots

**English** · [Polski](#polski)

Black Dots is a dark grid of small neon dots with a slow rainbow drift. The centre stays calm so the chat stays readable. Three files ship with the package:

| File | Use |
| --- | --- |
| [black-dots.html](black-dots.html) | Live animated scene for `openbot.set_backdrop` (self-contained HTML, no network, stops for reduced motion) |
| [Black Dots.mp4](Black%20Dots.mp4) | 20 s silent loop for manual upload in OpenBot Desktop or Hermes Desktop |
| [Black Dots.jpg](Black%20Dots.jpg) | Still frame for mobile or static-only clients |

Keep the user's own backdrop if they set one and did not ask for a change.

| Client | First setup |
| --- | --- |
| **OpenBot agent with UI tools** | Call `openbot.set_backdrop` with the full text of `black-dots.html` as `html`, title `Black Dots`, bubbles `yours: #1f6feb`, `agents: #16181d`. The user can undo it. |
| **OpenBot Desktop (by hand)** | Open the appearance settings, choose to upload a backdrop and pick `Black Dots.mp4`. |
| **OpenBot Mobile** | Pick the still image `Black Dots.jpg` in the appearance settings. |
| **Hermes Desktop (Wallpaper plugin)** | Run **Wallpaper: Choose image or video…** and pick `Black Dots.mp4`. |

The file installer copies these files to `<Shared>/jarvis-workspace/appearance/`. Terminal clients can ignore them.

---

## Polski

Black Dots to ciemna siatka małych neonowych kropek z powolnym tęczowym przejściem. Środek zostaje spokojny, żeby czat był czytelny.

| Plik | Do czego |
| --- | --- |
| [black-dots.html](black-dots.html) | Animowana scena dla `openbot.set_backdrop` (samodzielny HTML, bez sieci, zatrzymuje się przy ograniczonym ruchu) |
| [Black Dots.mp4](Black%20Dots.mp4) | 20-sekundowa pętla bez dźwięku do ręcznego wgrania w OpenBot Desktop lub Hermes Desktop |
| [Black Dots.jpg](Black%20Dots.jpg) | Kadr statyczny dla telefonu i klientów bez wideo |

Agent z narzędziem `openbot.set_backdrop` przekazuje pełną treść `black-dots.html` jako `html`, tytuł `Black Dots` i kolory dymków jak wyżej. Własne tło użytkownika zostaje, jeśli nie prosi o zmianę.
