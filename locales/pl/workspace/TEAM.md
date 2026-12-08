# Zespół JARVIS — kto co robi

Pakiet zawiera **16 gotowych profili**: 12 ról podstawowego zespołu w kanale **Sztab**, 2 wyspecjalizowanych twórców (**Projektant 3D**, **Content Planner**) oraz 2 dedykowane narzędzia obrazowe (**IMAGE GEMINI**, **IMAGE GPT**).

> Nie wiesz, do kogo skierować sprawę? Napisz do **Kierownika Jarvisa** albo do kanału **Sztab**.

## Rdzeń zespołu w kanale Sztab (01–12)

| Nr | Nazwa w OpenBot | Kod | Specjalizacja | Karta roli | Główny skill |
| --- | --- | --- | --- | --- | --- |
| 01 | **Kierownik Jarvis** | `JARVIS` | Szef zmiany. Plan pracy, przydział zadań i odbiór wyników | [jarvis.md](agents/jarvis.md) | `jarvis-jarvis` |
| 02 | **Programista** | `ATLAS` | Aplikacje, strony WWW, skrypty i integracje | [atlas.md](agents/atlas.md) | `jarvis-atlas` |
| 03 | **Marketing** | `NOVA` | Przekaz marki, copywriting, posty i kampanie | [nova.md](agents/nova.md) | `jarvis-nova` |
| 04 | **Grafik** | `PIXEL` | Kreacje reklamowe, miniatury, banery i styl marki | [pixel.md](agents/pixel.md) | `jarvis-pixel` |
| 05 | **Sprzedaż** | `VEGA` | Potencjalni klienci, oferty i dalszy kontakt | [vega.md](agents/vega.md) | `jarvis-vega` |
| 06 | **Research i SEO** | `ORION` | Źródła z datą, konkurencja i analiza rynku | [orion.md](agents/orion.md) | `jarvis-orion` |
| 07 | **Wiedza firmy** | `ATHENA` | Fakty, decyzje, procedury SOP i FAQ | [athena.md](agents/athena.md) | `jarvis-athena` |
| 08 | **Organizator** | `ECHO` | Poczta, kalendarz, priorytety dnia i szkice | [echo.md](agents/echo.md) | `jarvis-echo` |
| 09 | **Kontrola jakości** | `SENTINEL` | Niezależne testy, skanery QA i odbiór pracy | [sentinel.md](agents/sentinel.md) | `jarvis-sentinel` |
| 10 | **Automatyzacje** | `HERMES` | Procesy cykliczne, harmonogramy i próby na sucho | [hermes.md](agents/hermes.md) | `jarvis-hermes` |
| 11 | **Wideo** | `MOTION` | Rolki, Shorts, scenopisy, napisy SRT i montaż | [motion.md](agents/motion.md) | `jarvis-motion` |
| 12 | **Social media** | `PULSE` | Kalendarz treści i adaptacja postów pod kanały | [pulse.md](agents/pulse.md) | `jarvis-pulse` |

## Dodatkowi specjaliści i narzędzia obrazowe (13–16)

| Nr | Nazwa w OpenBot | Kod | Specjalizacja | Karta roli | Główny skill |
| --- | --- | --- | --- | --- | --- |
| 13 | **Projektant 3D** | `DESIGN-3D` | Modele, ikony, postacie i sceny 3D (Blender, GLB, STL) | [design-3d.md](agents/design-3d.md) | `jarvis-design-3d` |
| 14 | **Content Planner** | `CONTENT-PLANNER` | Briefy redakcyjne pod Google i odpowiedzi AI (SEO/GEO) | [content-planner.md](agents/content-planner.md) | `jarvis-content-planner` |
| 15 | **IMAGE GEMINI** | `IMAGE-GEMINI` | Narzędzie obrazowe · generowanie lub prompt dla Gemini | [image-gemini.md](agents/image-gemini.md) | `jarvis-image-gemini` |
| 16 | **IMAGE GPT** | `IMAGE-GPT` | Narzędzie obrazowe · generowanie lub prompt dla GPT Image | [image-gpt.md](agents/image-gpt.md) | `jarvis-image-gpt` |

## Opcjonalny pakiet Web Studio (17–21, tylko na prośbę właściciela)

| Nr | Nazwa w OpenBot | Kod | Zakres | Karta roli | Główny skill |
| --- | --- | --- | --- | --- | --- |
| 17 | **Opiekun klienta** | `BRIEF` | Rozpoznanie, brief, oferta, przekazanie | [brief.md](packs/web-studio/agents/brief.md) | `jarvis-brief` |
| 18 | **Architekt UX** | `FRAME` | Mapa strony, makiety, teksty podstron | [frame.md](packs/web-studio/agents/frame.md) | `jarvis-frame` |
| 19 | **Frontend developer** | `CRAFT` | Szybkie, dostępne strony | [craft.md](packs/web-studio/agents/craft.md) | `jarvis-craft` |
| 20 | **Specjalista CMS i sklepów** | `STACK` | WordPress, WooCommerce, Shopify, Webflow | [stack.md](packs/web-studio/agents/stack.md) | `jarvis-stack` |
| 21 | **Start i wydajność** | `LAUNCH` | Lista startowa, SEO, szybkość | [launch.md](packs/web-studio/agents/launch.md) | `jarvis-launch` |

Szczegóły: [packs/web-studio/README.md](packs/web-studio/README.md).

## Jak płynie praca

```mermaid
flowchart LR
  W[Właściciel] --> J[Kierownik Jarvis]
  J --> S[Specjaliści<br/>max 3 naraz]
  S --> Q[3 Skanery jakości]
  Q --> K[Kontrola jakości<br/>verify.md + receipt.json]
  K --> J
  J --> W2[Właściciel: decyzja lub zgoda zewnętrzna]
```

Szczegóły przekazywania zadań i bramek odbioru: [TASK_PROTOCOL.md](TASK_PROTOCOL.md) oraz [WORKFLOWS.md](WORKFLOWS.md).
