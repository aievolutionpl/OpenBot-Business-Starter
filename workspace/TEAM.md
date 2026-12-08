# The JARVIS team: who does what

The package holds **16 ready profiles**: 12 core roles in the **HQ** channel, 2 specialist makers (**3D Designer**, **Content Planner**) and 2 dedicated image tools (**IMAGE GEMINI**, **IMAGE GPT**).

> Not sure who should take it? Message **Jarvis Lead** or the **HQ** channel.

## Core team in the HQ channel (01–12)

| No. | Name in OpenBot | Code | Focus | Role card | Main skill |
| --- | --- | --- | --- | --- | --- |
| 01 | **Jarvis Lead** | `JARVIS` | Runs the shift. Plans work, assigns tasks, accepts results | [jarvis.md](agents/jarvis.md) | `jarvis-jarvis` |
| 02 | **Developer** | `ATLAS` | Apps, websites, scripts and integrations | [atlas.md](agents/atlas.md) | `jarvis-atlas` |
| 03 | **Marketing** | `NOVA` | Brand message, copywriting, posts and campaigns | [nova.md](agents/nova.md) | `jarvis-nova` |
| 04 | **Designer** | `PIXEL` | Ad creatives, thumbnails, banners and brand style | [pixel.md](agents/pixel.md) | `jarvis-pixel` |
| 05 | **Sales** | `VEGA` | Leads, offers and follow-ups | [vega.md](agents/vega.md) | `jarvis-vega` |
| 06 | **Research & SEO** | `ORION` | Dated sources, competitors and market analysis | [orion.md](agents/orion.md) | `jarvis-orion` |
| 07 | **Company Knowledge** | `ATHENA` | Facts, decisions, SOPs and FAQs | [athena.md](agents/athena.md) | `jarvis-athena` |
| 08 | **Organizer** | `ECHO` | Mail, calendar, daily priorities and drafts | [echo.md](agents/echo.md) | `jarvis-echo` |
| 09 | **Quality Control** | `SENTINEL` | Independent tests, QA scanners and sign-off | [sentinel.md](agents/sentinel.md) | `jarvis-sentinel` |
| 10 | **Automation** | `HERMES` | Recurring processes, schedules and dry runs | [hermes.md](agents/hermes.md) | `jarvis-hermes` |
| 11 | **Video** | `MOTION` | Reels, Shorts, scripts, SRT captions and editing | [motion.md](agents/motion.md) | `jarvis-motion` |
| 12 | **Social Media** | `PULSE` | Content calendar and per-channel post adaptation | [pulse.md](agents/pulse.md) | `jarvis-pulse` |

## Extra specialists and image tools (13–16)

| No. | Name in OpenBot | Code | Focus | Role card | Main skill |
| --- | --- | --- | --- | --- | --- |
| 13 | **3D Designer** | `DESIGN-3D` | 3D models, icons, characters and scenes (Blender, GLB, STL) | [design-3d.md](agents/design-3d.md) | `jarvis-design-3d` |
| 14 | **Content Planner** | `CONTENT-PLANNER` | Editorial briefs for Google and AI answers (SEO/GEO) | [content-planner.md](agents/content-planner.md) | `jarvis-content-planner` |
| 15 | **IMAGE GEMINI** | `IMAGE-GEMINI` | Image tool · generates images or writes Gemini prompts | [image-gemini.md](agents/image-gemini.md) | `jarvis-image-gemini` |
| 16 | **IMAGE GPT** | `IMAGE-GPT` | Image tool · generates images or writes GPT Image prompts | [image-gpt.md](agents/image-gpt.md) | `jarvis-image-gpt` |

## Optional Web Studio pack (17–21, only when the owner asks)

| No. | Name in OpenBot | Code | Focus | Role card | Main skill |
| --- | --- | --- | --- | --- | --- |
| 17 | **Client Producer** | `BRIEF` | Discovery, brief, proposal, hand-over | [brief.md](packs/web-studio/agents/brief.md) | `jarvis-brief` |
| 18 | **UX Architect** | `FRAME` | Sitemap, wireframes, page copy | [frame.md](packs/web-studio/agents/frame.md) | `jarvis-frame` |
| 19 | **Frontend Developer** | `CRAFT` | Fast, accessible pages | [craft.md](packs/web-studio/agents/craft.md) | `jarvis-craft` |
| 20 | **CMS & Shop Builder** | `STACK` | WordPress, WooCommerce, Shopify, Webflow | [stack.md](packs/web-studio/agents/stack.md) | `jarvis-stack` |
| 21 | **Launch & Performance** | `LAUNCH` | Go-live checklist, SEO, speed | [launch.md](packs/web-studio/agents/launch.md) | `jarvis-launch` |

Details: [packs/web-studio/README.md](packs/web-studio/README.md).

## How work flows

```mermaid
flowchart LR
  W[Owner] --> J[Jarvis Lead]
  J --> S[Specialists<br/>max 3 at once]
  S --> Q[3 quality scanners]
  Q --> K[Quality Control<br/>verify.md + receipt.json]
  K --> J
  J --> W2[Owner: decision or external approval]
```

Hand-off rules and sign-off gates: [TASK_PROTOCOL.md](TASK_PROTOCOL.md) and [WORKFLOWS.md](WORKFLOWS.md).
