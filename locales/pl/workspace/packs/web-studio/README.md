# Pakiet Web Studio (opcjonalny)

Pięciu dodatkowych agentów dla firmy, która buduje strony i sklepy internetowe dla klientów. Pakiet jest **domyślnie wyłączony**. Dodaj go tylko na prośbę właściciela, gdy podstawowy zespół 16 profili przejdzie test gotowości.

| Agent | Kod | Robi | Główne skille |
| --- | --- | --- | --- |
| [Opiekun klienta](agents/brief.md) | `BRIEF` | rozpoznanie, brief, oferta w trzech wariantach, przekazanie | `web-discovery-brief`, `client-proposal`, `client-handover` |
| [Architekt UX](agents/frame.md) | `FRAME` | mapa strony, szare makiety, teksty podstron | `web-sitemap-wireframe`, `conversion-copy`, `competitor-analysis` |
| [Frontend developer](agents/craft.md) | `CRAFT` | szybkie, dostępne, responsywne strony | `workspace-build`, `web-accessibility`, `web-performance` |
| [Specjalista CMS i sklepów](agents/stack.md) | `STACK` | WordPress, WooCommerce, Shopify, Webflow na kopii testowej | `web-cms-commerce`, `security-review-lite` |
| [Start i wydajność](agents/launch.md) | `LAUNCH` | lista startowa, SEO, szybkość, kontrolowany start | `web-launch-checklist`, `web-performance`, `workspace-seo` |

## Jak płynie projekt klienta

```mermaid
flowchart LR
  B[BRIEF<br/>brief + oferta] --> F[FRAME<br/>mapa + makiety]
  F --> P[PIXEL<br/>projekt graficzny]
  P --> C[CRAFT<br/>kod na miarę]
  P --> S[STACK<br/>CMS / sklep]
  C --> Q[SENTINEL<br/>QA]
  S --> Q
  Q --> L[LAUNCH<br/>start po zgodzie]
  L --> H[BRIEF<br/>przekazanie]
```

JARVIS nadaje każdemu krokowi ID zadania. PIXEL (projekt) i SENTINEL (kontrola jakości) pochodzą z podstawowego zespołu.

## Testy pakietu (bez internetu, standardowy Python)

| Skrypt | Skill | Wynik pozytywny |
| --- | --- | --- |
| `a11y_check.py <folder>` | `web-accessibility` | brak blokerów WCAG w HTML |
| `perf_budget.py <folder>` | `web-performance` | strona i obrazy mieszczą się w budżecie |
| `launch_check.py <folder>` | `web-launch-checklist` | READY: tytuły, meta, robots, sitemap, brak zaślepek |
| `secrets_scan.py <folder>` | `security-review-lite` | CLEAN: brak kluczy, haseł i ryzykownych plików |

Wszystkie skrypty są w `.agents/skills/<skill>/scripts/`. Uruchamiaj je przez `py -3` (Windows) albo `python3`.

## Dodanie pakietu

1. Przeczytaj `optionalPacks` w `manifest.json` z zainstalowanego commita startera.
2. Dla każdego agenta utwórz profil przez `create_agent` (nazwa, tytuł i opis w wybranym języku, folder `<Shared>/jarvis-workspace`), podepnij skill roli `jarvis-<id>` i jego `recommendedSkills` oraz od razu ustaw portret przez `update_profile` (`avatarPath` = `<Shared>/jarvis-workspace/avatars/<id>.png`, zapasowo `<clone>/assets/avatars/<id>.png`). Potwierdź przez `read_agent`; pakiet jest dodany dopiero, gdy wszystkie 5 profili ma portrety.
3. Umieść profile w sekcji **JARVIS Workspace**. **Nie** dołączają do kanału Sztab; JARVIS woła je do konkretnych zadań.
4. Skopiuj każdą kartę z `packs/web-studio/agents/<id>.md` do `agents/<id>.md`, żeby dashboard je pokazał.
5. Powtórz test gotowości na jednym fikcyjnym kliencie (bez kosztów, nic nie wychodzi na zewnątrz).

Zasady bezpieczeństwa są te same: żadnych publikacji, wysyłek, wdrożeń, zakupów, zmian DNS ani prawdziwych płatności bez wyraźnej zgody właściciela.
