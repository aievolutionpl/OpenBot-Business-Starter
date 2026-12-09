#!/usr/bin/env python3
"""video_qa.py - kontrola gotowego pliku wideo przed oddaniem (lokalnie, ffprobe + ffmpeg).

Uzycie:
  py -3 video_qa.py film.mp4 [--platform reels|tiktok|shorts|youtube|feed] [--json]

Sprawdza: kontener i kodeki, rozdzielczosc i proporcje, fps, dlugosc, obecnosc dzwieku,
glosnosc (LUFS, true peak), czarne klatki na poczatku, rozmiar pliku.
Kod wyjscia: 0 = PASS, 1 = FAIL (sa bledy), 2 = PASS z uwagami, 3 = BLOCKED (brak ffmpeg).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys

PLATFORMS = {
    # w, h, max_s, min_s, docelowa glosnosc LUFS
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
        print("BLOCKED: brak ffmpeg/ffprobe w PATH.")
        return 3
    spec = PLATFORMS[plat]
    path = files[0]
    info = probe(path)
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    errors, warns, facts = [], [], {}
    if not v:
        errors.append("brak strumienia wideo")
    else:
        w, h = int(v["width"]), int(v["height"])
        num, den = (v.get("avg_frame_rate") or "0/1").split("/")
        fps = round(float(num) / float(den), 2) if float(den) else 0
        facts.update(video=f'{v.get("codec_name")} {w}x{h} {fps} fps {v.get("pix_fmt")}')
        if (w, h) != (spec["w"], spec["h"]):
            if abs(w / h - spec["w"] / spec["h"]) > 0.01:
                errors.append(f"proporcje {w}x{h}, a {plat} wymaga {spec['w']}x{spec['h']}")
            else:
                warns.append(f"rozdzielczosc {w}x{h}, zalecane {spec['w']}x{spec['h']}")
        if v.get("codec_name") not in ("h264", "hevc"):
            warns.append(f"kodek {v.get('codec_name')}, najbezpieczniej h264")
        if v.get("pix_fmt") not in ("yuv420p", "yuvj420p"):
            warns.append(f"pix_fmt {v.get('pix_fmt')}, ustaw yuv420p (zgodnosc z telefonami)")
        if fps and not (23.9 <= fps <= 60.01):
            warns.append(f"nietypowe fps {fps}")
        b = black_start(path)
        if b > 0.3:
            warns.append(f"czarny ekran na starcie przez {b:.1f} s, hook musi byc od pierwszej klatki")
    facts["dlugosc_s"] = round(dur, 2)
    if dur > spec["max_s"]:
        errors.append(f"za dlugi: {dur:.1f} s, limit {spec['max_s']} s")
    if dur < spec["min_s"]:
        errors.append(f"za krotki: {dur:.1f} s")
    if not a:
        warns.append("brak dzwieku (OK tylko, jesli celowo)")
    else:
        facts["audio"] = f'{a.get("codec_name")} {a.get("sample_rate")} Hz'
        ln = loudness(path)
        if ln:
            i, tp = float(ln["input_i"]), float(ln["input_tp"])
            facts["glosnosc"] = f"{i} LUFS, true peak {tp} dBTP"
            if i < -60:
                warns.append("dzwiek prawie cichy (cisza?)")
            elif abs(i - spec["lufs"]) > 2:
                warns.append(f"glosnosc {i} LUFS, cel ok. {spec['lufs']} LUFS (przepis: normalizacja)")
            if tp > -1.0:
                warns.append(f"true peak {tp} dBTP, ryzyko przesteru (cel <= -1)")
    size_mb = os.path.getsize(path) / 1_048_576
    facts["rozmiar_MB"] = round(size_mb, 1)
    if size_mb > 250:
        warns.append(f"duzy plik {size_mb:.0f} MB")
    verdict = "FAIL" if errors else ("PASS z uwagami" if warns else "PASS")
    result = {"plik": path, "platforma": plat, "wynik": verdict, "fakty": facts, "bledy": errors, "uwagi": warns}
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{path}  [{plat}]  ->  {verdict}")
        for k, val in facts.items():
            print(f"  {k}: {val}")
        for e in errors:
            print(f"  BLAD: {e}")
        for w_ in warns:
            print(f"  uwaga: {w_}")
    return 1 if errors else (2 if warns else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
