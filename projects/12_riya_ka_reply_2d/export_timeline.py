#!/usr/bin/env python3
"""Reuse project 11's voice timing: writes timeline.json (phrases, shots, captions, mouth movement)."""
import json, sys
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parent / "11_riya_ka_reply"))
import build_reel as b
N = int(b.END * b.FPS); mouth = np.zeros(N)
for k, (f, i, o, sp, _, _) in b.V.items():
    if k[:2] not in ("v3", "v6"): continue            # only Riya and Aarav speak on screen
    x = b.load(f, f"atrim={i}:{o}", "asetpts=PTS-STARTPTS", f"atempo={sp}"); h = b.SR // b.FPS
    e = np.array([np.sqrt((x[j * h:(j + 1) * h] ** 2).mean()) for j in range(len(x) // h)]); e = np.clip(e / np.percentile(e, 92), 0, 1)
    s = int(b.T[k][0] * b.FPS); mouth[s:s + len(e)] = e[:N - s]
cap = []
for k, v in b.V.items():
    a, d = b.T[k][0], b.T[k][1] - b.T[k][0]
    for sh, tx in v[5]:
        cap.append([round(a, 3), round(a + d * sh, 3), tx.replace(" | ", " ").upper()]); a += d * sh
json.dump({"end": b.END, "fps": b.FPS, "T": b.T, "shots": b.SHOTS, "ends": b.ENDS, "lightOut": b.LIGHT_OUT, "cap": cap, "mouth": [round(float(m), 2) for m in mouth]}, open(P / "timeline.json", "w"))
print(N, len(cap))
