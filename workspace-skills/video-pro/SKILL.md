---
name: video-pro
description: "Reels, TikToks, Shorts and short ad videos from idea to finished file: a 1–2 s hook, a structure that holds attention, a timed shot list, captions in the safe zone, local editing in ffmpeg and a quality check with video_qa.py. Use whenever the result should be a video file or an editing package."
license: MIT
metadata:
  version: "1.0.0"
  based_on: "aievolutionpl/agent-workspace workspace-reels and social-motion-agent (MIT), coreyhaines31/marketingskills video (MIT), video-shotcraft (Apache-2.0, process inspiration only)"
---

# Video pro: short videos people watch to the end

Rule: the first frame already shows something, and every following second gives a reason to stay.

## When

A reel, TikTok, Short, video ad, product video, screen demo, or cutting a longer recording into clips. For a plan without a file, `workspace-reels` is enough; this skill takes you to a finished MP4.

## Process

1. **A 5-line brief.** Who it is for, platform and format, the one idea of the video, what the viewer should do afterwards, and what we build it from (footage, photos, screen, generation). Missing material? Write down what is missing before you start.
2. **Hook and structure.** Pick a pattern from [references/hooks.md](references/hooks.md). The hook fits in 1–2 s and works without sound (on-screen text plus picture). Structure: hook → tension/problem → 2–4 concrete moments → result → a CTA that says what happens next.
3. **Timed shot list.** A table: time, picture, on-screen text, voice-over, sound. Change the picture every 1.5–3 s in reels. Run the voice-over and captions through the text scanner (`humanizer-pl` for Polish, `workspace-humanizer` for English) with 0 blockers.
4. **Choose the production route** (cheapest first):
   - **Local ffmpeg** for footage, photos, captions and music. Recipes: [references/ffmpeg.md](references/ffmpeg.md). Free and runs locally at no extra cost.
   - **HTML/Remotion/Hyperframes** for animated text, charts and product screens. Needs Node.js; renders locally.
   - **AI generation** (Higgsfield or others) only for shots you cannot film. First a quote (`estimate_video_cost`), then the user's approval in chat, only then generation. One variable per attempt, a draft before the HD version.
5. **Draft.** Low quality, the whole video. Check frames every 1–2 s (the "check frames" recipe). Fix the pacing before you make the final version.
6. **Final version.** 1080×1920, H.264, yuv420p, AAC 48 kHz, `+faststart`, loudness around -14 LUFS, true peak ≤ -1 dBTP.
7. **Check.** `py -3 .agents/skills/video-pro/scripts/video_qa.py video.mp4 --platform reels` (or tiktok, shorts, youtube, feed). The result is PASS, or PASS with warnings you can justify. Then by hand: watch the first 3 s, check captions sit in the safe zone, check accented characters and the last frame.
8. **Hand-off package.** MP4, the `.srt` caption file, a cover (a frame or a graphic from the Designer), the post description (from Social Media) and the `video_qa.py` result. **Publish only after the user approves.**

## Safe zone (9:16, 1080×1920, approximate values)

```
+---------------------------+
|  top ~250 px: name,       |  <- no captions
|  platform buttons         |
|                           |
|   CENTRE: text, face,     |  <- everything important here
|   product                 |
|                      [♥]  |  <- right ~120 px: buttons
|  bottom ~350–450 px:      |  <- captions above this zone
|  description, music, CTA  |
+---------------------------+
```
Platforms change their interface. Before an important campaign, check the current preview in the app or in their guidelines.

## What you never do

- Publish, schedule posts, or buy music or generation without approval.
- Use music or footage you have no right to use. Record the source and licence of every element.
- Write "checked" unless you watched the frames and ran `video_qa.py`.

Example: [references/example.md](references/example.md).
