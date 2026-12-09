#!/usr/bin/env python3
"""video_qa.py - checks a finished video file before hand-off (locally, ffprobe + ffmpeg).

Usage:
  py -3 video_qa.py video.mp4 [--platform reels|tiktok|shorts|youtube|feed] [--json]

Checks: container and codecs, resolution and aspect ratio, fps, duration, audio presence,
loudness (LUFS, true peak), black frames at the start, file size.
Exit code: 0 = PASS, 1 = FAIL (errors), 2 = PASS with warnings, 3 = BLOCKED (no ffmpeg).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys

PLATFORMS = {
    # w, h, max_s, min_s, target loudness LUFS
    "reels":   {"w": 1080, "h": 1920, "max_s": 180, "min_s": 3, "lufs": -14},
    "tiktok":  {"w": 1080, "h": 1920, "max_s": 600, "min_s": 3, "lufs": -14},
    "shorts":  {"w": 1080, "h": 1920, "max_s": 180, "min_s": 3, "lufs": -14},
    "youtube": {"w": 1920, "h": 1080, "max_s": 43200, "min_s": 1, "lufs": -14},
    "feed":    {"w": 1080, "h": 1350, "max_s": 600, "min_s": 3, "lufs": -14},
}


def tool(name: str) -> str | None:
    return shutil.which(name)


def probe(path: str) -> dict:
    out = subprocess.run([tool("ffprobe"), "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path],
                         capture_output=True, text=True, encoding="utf-8")
    return json.loads(out.stdout or "{}")


def loudness(path: str) -> dict:
    r = subprocess.run([tool("ffmpeg"), "-hide_banner", "-nostats", "-i", path, "-vn",
                        "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    return json.loads(m.group(0)) if m else {}


def black_start(path: str) -> float:
    r = subprocess.run([tool("ffmpeg"), "-hide_banner", "-nostats", "-t", "3", "-i", path,
                        "-vf", "blackdetect=d=0.2:pix_th=0.10", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"black_start:0(?:\.0+)?\s+black_end:([\d.]+)", r.stderr)
    return float(m.group(1)) if m else 0.0


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    plat = "reels"
    if "--platform" in argv:
        plat = argv[argv.index("--platform") + 1]
    files = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--platform")]
    if not files:
        print(__doc__)
        return 0
    if not (tool("ffprobe") and tool("ffmpeg")):
        print("BLOCKED: ffmpeg/ffprobe not found in PATH.")
        return 3
    spec = PLATFORMS[plat]
    path = files[0]
    info = probe(path)
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    errors, warns, facts = [], [], {}
    if not v:
        errors.append("no video stream")
    else:
        w, h = int(v["width"]), int(v["height"])
        num, den = (v.get("avg_frame_rate") or "0/1").split("/")
        fps = round(float(num) / float(den), 2) if float(den) else 0
        facts.update(video=f'{v.get("codec_name")} {w}x{h} {fps} fps {v.get("pix_fmt")}')
        if (w, h) != (spec["w"], spec["h"]):
            if abs(w / h - spec["w"] / spec["h"]) > 0.01:
                errors.append(f"aspect ratio {w}x{h}, but {plat} needs {spec['w']}x{spec['h']}")
            else:
                warns.append(f"resolution {w}x{h}, recommended {spec['w']}x{spec['h']}")
        if v.get("codec_name") not in ("h264", "hevc"):
            warns.append(f"codec {v.get('codec_name')}, h264 is the safest")
        if v.get("pix_fmt") not in ("yuv420p", "yuvj420p"):
            warns.append(f"pix_fmt {v.get('pix_fmt')}, use yuv420p (phone compatibility)")
        if fps and not (23.9 <= fps <= 60.01):
            warns.append(f"unusual fps {fps}")
        b = black_start(path)
        if b > 0.3:
            warns.append(f"black screen for {b:.1f} s at the start; the hook must start on the first frame")
    facts["duration_s"] = round(dur, 2)
    if dur > spec["max_s"]:
        errors.append(f"too long: {dur:.1f} s, limit {spec['max_s']} s")
    if dur < spec["min_s"]:
        errors.append(f"too short: {dur:.1f} s")
    if not a:
        warns.append("no audio (fine only if on purpose)")
    else:
        facts["audio"] = f'{a.get("codec_name")} {a.get("sample_rate")} Hz'
        ln = loudness(path)
        if ln:
            i, tp = float(ln["input_i"]), float(ln["input_tp"])
            facts["loudness"] = f"{i} LUFS, true peak {tp} dBTP"
            if i < -60:
                warns.append("audio almost silent (silence?)")
            elif abs(i - spec["lufs"]) > 2:
                warns.append(f"loudness {i} LUFS, target about {spec['lufs']} LUFS (see the loudness recipe)")
            if tp > -1.0:
                warns.append(f"true peak {tp} dBTP, clipping risk (target <= -1)")
    size_mb = os.path.getsize(path) / 1_048_576
    facts["size_MB"] = round(size_mb, 1)
    if size_mb > 250:
        warns.append(f"large file {size_mb:.0f} MB")
    verdict = "FAIL" if errors else ("PASS with warnings" if warns else "PASS")
    result = {"file": path, "platform": plat, "result": verdict, "facts": facts, "errors": errors, "warnings": warns}
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{path}  [{plat}]  ->  {verdict}")
        for k, val in facts.items():
            print(f"  {k}: {val}")
        for e in errors:
            print(f"  ERROR: {e}")
        for w_ in warns:
            print(f"  warning: {w_}")
    return 1 if errors else (2 if warns else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
