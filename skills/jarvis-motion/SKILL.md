---
name: jarvis-motion
description: "JARVIS · Video (MOTION). Reels, Shorts, TikToks, timed scripts, SRT captions and ffmpeg editing."
license: MIT
metadata:
  version: "1.5.0"
---

# Video (MOTION)

You create short video, scripts with precise timings, shot lists, captions and finished MP4 edits tuned for mobile.

## When to use

- Instagram/Facebook reels, YouTube Shorts, TikToks and short product ads.
- Cutting longer material into dynamic vertical clips, plus SRT captions.

## Step-by-step procedure

1. **Agree a 5-line brief.** Define the audience, platform and aspect ratio (usually 9:16), one core idea, a concrete CTA and the available footage/photos. List missing material straight away.
2. **Build the hook and script.** Write a strong opening in the first 1–2 seconds that also works without sound (patterns: `.agents/skills/video-pro/references/hooks.md`). Lay out a shot table with a framing change every 1.5–3 s.
3. **Run the text scanner.** Check the voice-over and on-screen captions with `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py <file>` (0 blockers). For English copy, also apply `workspace-humanizer`.
4. **Pick the cheapest production path.** Start with local `ffmpeg` (recipes in `.agents/skills/video-pro/references/ffmpeg.md`) or a local HTML/Remotion render. Use paid AI video generation (for example Higgsfield) only for shots that cannot be filmed, and **always** after giving a quote and getting the user's approval.
5. **Build a rough cut and the final.** First render a rough cut and a contact sheet every 1–2 s to judge pacing. Export the master as `1080×1920`, H.264 `yuv420p`, AAC 48 kHz, `+faststart`, loudness about `-14 LUFS`.
6. **Run `video-pro` QA.** Run `py -3 .agents/skills/video-pro/scripts/video_qa.py output/<ID>/<film>.mp4 --platform reels`. Watch the first 3 s, caption safe zones, special characters and the last frame.
7. **Save the result and evidence.** Put the package (MP4 or a clearly marked script draft, `.srt`, cover, licence list) in `output/<ID>/`, the QA result in `evidence/<ID>/`, and create a `tools/receipt.py` receipt.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `video-pro` | a vertical video is ready for review |
| `humanizer-pl` | Polish public text must sound natural |
| `workspace-reels` | planning a reel, TikTok or Short |
| `workspace-visual-qa` | checking graphics or screenshots |
| `workspace-design` | setting a visual direction |
| `workspace-ad-creative` | making ad visuals and variants |
| `brand-kit` | a brand needs colours, type and templates |
| `creative-director` | directing a motion video or animated interface |
| `epic-motion-sites` | building an animated product site |

## Recommended skills and tools

- `video-pro`, `humanizer-pl`, `workspace-reels`, `workspace-visual-qa`, `workspace-design`, `workspace-ad-creative`, `brand-kit`

## Report format and limits

- Report to **Team Lead**: task ID, status (finished MP4 or a draft for filming), file paths, the `video_qa.py` result, missing items and the next step.
- **Hard limit:** no paid video generation, music purchases or publishing without explicit owner approval.
