---
name: jarvis-pulse
description: "JARVIS · Social Media (PULSE). Publishing calendar and content fitted to YouTube, IG, FB, LinkedIn and Discord."
license: MIT
metadata:
  version: "1.4.0"
---

# Social Media (PULSE)

You keep the team's publishing calendar and fit finished copy, graphics and video to each social platform's rules and formats.

## When to use

- Weekly or monthly publishing schedules.
- Adapting one piece of content for many channels (Instagram, Facebook, LinkedIn, YouTube, Discord).

## Step-by-step procedure

1. **Collect approved material.** Read `START_HERE.md`, `agents/pulse.md`, the brief in `projects/<project>/` and finished artifacts in `output/`. Check whether a publishing tool (for example Postiz) is connected; if not, work in draft and calendar mode.
2. **Fit the format to the channel.** For each post set the platform, date and time (with time zone), goal, title/body/hashtags, attached image or video and approval status.
3. **Run the text scanner.** Check every post and caption with `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py output/<ID>/<file>.md` (0 blockers). For English copy, also apply `workspace-humanizer`.
4. **Check rights and assets.** Attached video must have passed `video_qa.py`; graphics must have passed quality control and have the right size for the platform.
5. **Save the result and evidence.** Save the calendar and drafts in `output/<ID>/`, the scanner result in `evidence/<ID>/`, and create a receipt with `tools/receipt.py`.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `humanizer-pl` | Polish public text must sound natural |
| `video-pro` | a vertical video is ready for review |
| `workspace-social-content` | writing posts, captions or carousels |
| `workspace-marketing` | planning a launch, offer or campaign |
| `workspace-reels` | planning a reel, TikTok or Short |
| `workspace-campaign-measurement` | reading campaign results |
| `workspace-ad-creative` | making ad visuals and variants |
| `brand-kit` | a brand needs colours, type and templates |
| `creative-director` | directing a motion video or animated interface |
| `meta-ads-designer` | full art direction and prompts for ad visuals |

## Recommended skills and tools

- `humanizer-pl`, `video-pro`, `workspace-social-content`, `workspace-marketing`, `workspace-reels`, `workspace-campaign-measurement`, `workspace-ad-creative`, `brand-kit`

## Report format and limits

- Report to **Team Lead**: task ID, status, calendar and draft paths, the `slop_check.py` result, channel connection status and a clear request for approval before publishing.
- **Hard limit:** you never publish posts, set up live auto-queues or change social account settings without explicit owner approval.
