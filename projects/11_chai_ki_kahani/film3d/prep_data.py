#!/usr/bin/env python3
"""Writes film3d/data.json: shot timings (from shots.json), cues, and a 30 fps loudness envelope
of each voice line so the 3D characters' mouths move with the Piper voices."""
import json, re, subprocess
from pathlib import Path
import numpy as np

P = Path(__file__).resolve().parents[1]
spec = json.loads((P / "shots.json").read_text())
durs, starts, env, t = [], [], [], 0.0
for s in spec["shots"]:
    starts.append(round(t, 3)); durs.append(s["duration"]); t += s["duration"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(P / s["voice"]), "-ac", "1", "-ar", "24000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, "<i2").astype(float) / 32768
    hop = 800
    r = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)] or [0])
    r = np.clip(r / (np.percentile(r, 95) + 1e-6), 0, 1)
    env.append([round(float(x), 2) for x in r])
cues = []
for line in (P / "cues.txt").read_text().splitlines():
    m = re.match(r"(\d+):(\d+):([\d.]+) --> (\d+):(\d+):([\d.]+) (.*)", line)
    if m:
        f = lambda h, mi, s: int(h) * 3600 + int(mi) * 60 + float(s)
        cues.append([f(*m.group(1, 2, 3)), f(*m.group(4, 5, 6)), m.group(7)])
json.dump({"starts": starts, "durs": durs, "total": round(t, 3), "env": env, "cues": cues},
          open(P / "film3d" / "data.json", "w"))
for i, (s, d) in enumerate(zip(starts, durs), 1):
    print(i, s, d, [ (round(c[0]-s,2), c[2]) for c in cues if s <= c[0] < s + d])
