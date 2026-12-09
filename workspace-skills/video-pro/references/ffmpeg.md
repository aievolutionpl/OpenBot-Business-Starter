# ffmpeg recipes (tested on Windows, ffmpeg from WinGet)

Run every command **inside the folder with the files**. That keeps the caption path short and you do not have to escape `C:\`.
All 10 recipes were tested on 2026-12-07 on test files. Recipes 1–4 ran on a 16:9 clip with a black start and quiet audio: `video_qa.py` went from FAIL to PASS (1080x1920, -14.0 LUFS, accented characters in captions correct).

## 1. Landscape 16:9 → vertical 9:16 with a blurred background

```bash
ffmpeg -i input.mp4 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 192k -movflags +faststart vertical.mp4
```
Centre crop instead of a blurred background: `-vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=yuv420p"`.

## 2. Trim the start (black screen, "umm")

`-ss 1` **before** `-i` skips the first second. End: `-t 30` (duration) or `-to 00:00:30`.

## 3. Burned-in captions with accented characters, above the bottom interface zone

```bash
ffmpeg -i vertical.mp4 -vf "subtitles=captions.srt:force_style='FontName=Arial,FontSize=13,Bold=1,Outline=2,Shadow=0,Alignment=2,MarginV=70'" -c:v libx264 -crf 20 -c:a copy -movflags +faststart captioned.mp4
```
- Save the `.srt` file as UTF-8.
- `FontSize` and `MarginV` use a 288 px height scale (the default SRT scale). `MarginV=70` is about 24% from the bottom, above the post description.
- Max 2 lines, about 32 characters per line. You can highlight a keyword with a separate `.ass` file.

## 4. Loudness for social media (-14 LUFS)

```bash
ffmpeg -i captioned.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k loudness.mp4
```
Recipes 1–4 can be merged into one command (picture filters in `-filter_complex`, audio in `-af`), as in the test.

## 5. Photos → video (slideshow, 2.5 s per photo, gentle zoom)

```bash
ffmpeg -framerate 1/2.5 -i photo%02d.jpg -vf "scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,zoompan=z='min(zoom+0.0008,1.1)':d=75:s=1080x1920:fps=30,format=yuv420p" -c:v libx264 -crf 20 -r 30 slides.mp4
```

## 6. Music under a voice-over (ducking while someone speaks)

```bash
ffmpeg -i video_with_voice.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.5[m];[m][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[duck];[0:a][duck]amix=inputs=2:duration=first:dropout_transition=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k with_music.mp4
```

## 7. Joining clips (same parameters)

File `list.txt`: lines `file 'clip1.mp4'`, `file 'clip2.mp4'`, then:
```bash
ffmpeg -f concat -safe 0 -i list.txt -c copy full.mp4
```
Run clips from different sources through recipe 1 first, so they share size and fps.

## 8. Check frames (every 2 s, to review)

```bash
ffmpeg -i video.mp4 -vf "fps=1/2,scale=270:-2,tile=6x2" -frames:v 1 contact_sheet.png
```
One contact sheet with 12 frames. Review it before hand-off.

## 9. Cover from a chosen second

```bash
ffmpeg -ss 3.2 -i video.mp4 -frames:v 1 -q:v 2 cover.jpg
```

## 10. The first 3 seconds as a GIF for a chat preview

```bash
ffmpeg -t 3 -i video.mp4 -vf "fps=12,scale=320:-2:flags=lanczos" preview.gif
```
