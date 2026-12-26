#!/usr/bin/env python3
"""Original dark drone bed for the pilot, synthesised (nothing to license). Writes audio/score.wav."""
import json, pathlib, wave
import numpy as np
P = pathlib.Path(__file__).resolve().parent
tm = json.loads((P / "audio/timing.json").read_text()); D = tm["total_duration"]; S = {s["id"]: s for s in tm["segments"]}
sr = 48000; t = np.arange(int(D * sr)) / sr; rng = np.random.default_rng(2)
def note(f, a, b, g, att=2.5):
    env = np.clip((t - a) / att, 0, 1) * np.clip((b - t) / 2.5, 0, 1)
    v = sum(np.sin(2 * np.pi * f * k * (1 + d) * t + p) / k ** 1.7 for k in (1, 2, 3, 4) for d, p in ((0, 0), (.0021, 1), (-.0017, 2)))
    return g * env * v * (1 + .15 * np.sin(2 * np.pi * .11 * t))
hit, rec, end = S[6]["end"], S[8]["start"], S[13]["end"]
x = note(55, 0, hit, .5) + note(82.4, 4, hit, .22) + note(116.5, S[3]["start"], hit, .2) + note(233.1, S[4]["start"], hit, .06)
x += note(43.65, rec - 1, end + .3, .5) + note(65.4, rec, end + .3, .25) + note(103.8, S[11]["start"], end + .3, .16)
x += note(55, end + .4, D + 2, .6, .4) + note(110, end + .4, D + 2, .2, .4) + note(164.8, end + .4, D + 2, .12, .8)
for k in np.arange(rec, end, 1.2):                              # low pulse under the "record" half
    i = int(k * sr); n = int(.5 * sr); e = np.arange(n) / sr
    x[i:i + n] += (.9 * np.sin(2 * np.pi * 48 * e) * np.exp(-e * 9))[:len(x) - i]
x /= np.abs(x).max() * 1.25
with wave.open(str(P / "audio/score.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes())
