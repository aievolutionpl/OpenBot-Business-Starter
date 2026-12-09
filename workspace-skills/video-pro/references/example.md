# Example (fictional bakery, 20 s reel)

## Brief

- Who it is for: local residents and offices within 3 km.
- Platform: Instagram Reels, 1080×1920.
- One idea: fresh sourdough bread in the morning, delivered to the office.
- Viewer action: order for tomorrow by 8 pm.
- Material: 6 phone recordings (landscape), royalty-free library music.

## Shot list

| Time | Picture | On-screen text | Sound |
|---|---|---|---|
| 0–2 s | a knife slicing a loaf, close-up | 6:30. First bread. | crunch |
| 2–5 s | the oven, door opening | 16 hours of sourdough | oven hum |
| 5–10 s | shelves filling up | Rye, spelt, wheat | quiet music |
| 10–15 s | a courier with a bag outside an office | We deliver to offices within 3 km | footsteps |
| 15–20 s | a sandwich on a desk | Order by 8 pm. At your desk tomorrow. | music |

## Production

1. Each recording through recipe 1 (vertical with blurred background) and recipe 2 (trim).
2. Join (recipe 7), captions (recipe 3), ducked music (recipe 6), loudness (recipe 4).
3. Contact sheet (recipe 8) reviewed; one shot that ran too long was fixed.

## Check

`video_qa.py reel.mp4 --platform reels` → PASS: h264 1080x1920, 30 fps, 20 s, -14 LUFS, true peak -1.6 dBTP.
(The numbers in this example are illustrative. For the real recipe test, see the header of `ffmpeg.md`.)

## Delivered

`reel.mp4`, `captions.srt`, `cover.jpg`, the post description from Social Media, the `video_qa.py` result. Publishing waits for approval.
