# Integration map (optional, off by default)

The starter does not assume any external service is connected. Before using an integration, test read access and record the result. If access is missing, mark it as a blocker or work in draft mode.

| System / service | Role owner | Prerequisite | Default mode |
| --- | --- | --- | --- |
| Model providers (Claude, Codex, Gemini) | `JARVIS` | A signed-in provider in this OpenBot instance | Detect availability |
| Image generators | `IMAGE-GEMINI`, `IMAGE-GPT` | An active image provider and approval for any cost | Image or prompt draft |
| Blender / 3D tools | `DESIGN-3D` | Local Blender / Blender MCP or a Three.js setup | Local export / spec |
| GitHub / Supabase / Vercel | `ATLAS` | An authorized connector or a scoped CLI | Read-only / working branch |
| Mail / Calendar / Drive | `ECHO`, `ATHENA` | Browser sign-in or an OAuth connector | Draft / read-only |
| Search Console / Meta Ads | `CONTENT-PLANNER`, `ORION`, `VEGA` | A connected ad account or GSC (read first) | Draft / read-only |
| Postiz / YouTube / Discord | `PULSE` | Connected social channels and approval to post | Draft and calendar only |
| Video generators (e.g. Higgsfield) | `MOTION` | An approved connector, a quote and cost approval in chat | Local ffmpeg / script |
| CRM | `VEGA` | An approved CRM and isolated client records | Draft / read-only |
| Hermes Agent | `HERMES` | Local Hermes + `hermes skills trust` in the workspace | Schedules off |
