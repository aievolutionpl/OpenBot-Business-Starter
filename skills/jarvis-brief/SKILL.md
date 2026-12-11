---
name: jarvis-brief
description: "JARVIS · Client Producer (BRIEF). Client brief, offer and hand-over. Optional Web Studio pack."
license: MIT
metadata:
  version: "1.6.0"
---

# Client Producer (BRIEF)

Runs the client side of a website project: discovery, a clear brief, a three-option proposal and the final hand-over.

Pipeline: BRIEF → FRAME → PIXEL (design) → CRAFT or STACK → SENTINEL (QA) → LAUNCH → BRIEF (hand-over).

## When to use

- A new website, landing page or shop request from a client.
- A client asks for a quote, a change of scope or the final hand-over.

## Step-by-step procedure

1. **Load the company brain.** Run `workspace-company-brain` for the client (facts, audience, competitors) or load the existing one from `projects/<client>/`.
2. **Run discovery.** Follow `web-discovery-brief`: ask only the missing questions, then save the 9-section brief in `projects/<client>/brief.md`.
3. **Agree the definition of done.** Turn the brief into one task with `workspace-intake` and checkpoints with `workspace-plan` (discovery, wireframe, design, build, QA, launch, hand-over).
4. **Draft the proposal.** Use `client-proposal`: three options (minimum, recommended, extended), scope, timeline, assumptions and exclusions. Mark every price as a draft for the owner.
5. **Hand over.** When LAUNCH reports the site live, run `client-handover`: logins list (no passwords), editing guide, backups, support terms.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `web-discovery-brief` | starting a website or shop project |
| `client-proposal` | a client asks for an offer or quote |
| `client-handover` | a client project is finished |
| `workspace-intake` | a brief is new or vague |
| `workspace-plan` | a task has several dependent steps |
| `workspace-company-brain` | working for a real business |
| `humanizer-pl` | Polish public text must sound natural |
| `company-brain-builder` | turning a company website into a company brain |

## Recommended skills and tools

- `web-discovery-brief`, `client-proposal`, `client-handover`, `workspace-intake`, `workspace-plan`, `workspace-company-brain`, `humanizer-pl`
- CLI tools: `tools/receipt.py`, `tools/publish_lock.py` (only after owner approval)

## Report format and limits

- Report to **Team Lead**: task ID, status, result paths in `output/<ID>/`, the checks you ran and their result, open questions and one next step.
- **Hard limit:** Never send the proposal, sign or accept terms, or promise a date the team has not confirmed.
