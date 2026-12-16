# Ready team workflows

All workflows run in the shared `jarvis-workspace` folder (`projects/`, `output/<ID>/`, `evidence/<ID>/`, `approvals/`). Recurring workflows stay off until the owner explicitly approves them.

| Trigger / need | Role order | Result |
| --- | --- | --- |
| Weekday morning | `ECHO` + `ORION` → `JARVIS` | Mail and calendar review, change radar and 3 priorities |
| A company joins the workspace | `JARVIS` (`tools/client.py add`, local) → `ATHENA` (same `auditTask`, website access only with approval) → `SENTINEL` (independent review) | Client card, readiness, evidence or a specific blocker. See `workspace-client-onboarding` for the OpenBot handoff. |
| New client brief | `VEGA` → `ATHENA` → `NOVA` → `SENTINEL` | Client fact base and a first campaign draft |
| New website or app | `ATLAS` + `ORION` → `PIXEL` → `SENTINEL` | Tested code, SEO audit and preview screenshots |
| Weekly content pack | `CONTENT-PLANNER` + `NOVA` → `PIXEL` + `MOTION` → `PULSE` → `SENTINEL` | Briefs, graphics, reels, calendar and QA |
| 3D modelling and scenes | `DESIGN-3D` → `PIXEL` → `SENTINEL` | 3D export (BLEND/GLB/STL), preview and verification |
| Failing tests or CI | `HERMES` → `ATLAS` → `SENTINEL` | Reproduced failure, fix and regression evidence |
| Sales follow-up | `VEGA` → `JARVIS` | Message draft ready for a decision (never auto-sent) |
| Monthly report | `ORION` + `NOVA` → `SENTINEL` → `JARVIS` | KPI report with definitions and source dates |

Before going to `SENTINEL`, every public file passes the matching scanner in `.agents/skills/` (`humanizer-pl`, `design-anti-slop` or `video-pro`).
