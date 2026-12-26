#!/usr/bin/env python3
"""Original dark drone bed for part 1 (synthesised, nothing to license): tense cold open, calmer chapter 1."""
import json, pathlib, wave
import numpy as np
P = pathlib.Path(__file__).resolve().parent
tm = json.loads((P / "audio/timing.json").read_text()); D = tm["total_duration"]; S = {s["id"]: s for s in tm["segments"]}
sr = 48000; t = np.arange(int(D * sr)) / sr
def note(f, a, b, g, att=2.5):
    i, j = max(0, int(a * sr)), min(len(t), int(b * sr)); q = t[i:j]
    env = np.clip((q - a) / att, 0, 1) * np.clip((b - q) / 2.5, 0, 1)
    v = sum(np.sin(2 * np.pi * f * k * (1 + d) * q + p) / k ** 1.7 for k in (1, 2, 3, 4) for d, p in ((0, 0), (.0021, 1), (-.0017, 2)))
    x[i:j] += g * env * v * (1 + .15 * np.sin(2 * np.pi * .11 * q))
x = np.zeros(len(t)); hit, ch, beer, dawn = S[10]["end"] - 3.4, S[20]["start"], S[28]["start"], S[31]["start"]
note(55, 0, hit, .5); note(82.4, 5, hit, .22); note(116.5, S[5]["start"], hit, .2); note(233.1, S[6]["start"], hit, .06)
note(43.65, hit + 1, ch, .5); note(65.4, S[12]["start"], ch, .25); note(103.8, S[14]["start"], ch, .18)
chords = [(55, 164.8, 220, 261.6), (43.65, 130.8, 220, 261.6), (65.4, 130.8, 196, 329.6), (49, 146.8, 196, 246.9)]
k = 0; a = ch
while a < beer:                                             # chapter 1: slow, warm Am-F-C-G pads
    for f, g in zip(chords[k % 4], (.36, .1, .1, .07)): note(f, a, min(a + 8.5, beer + 2), g, 1.8)
    a += 6.5; k += 1
note(55, beer, dawn + 1, .45); note(77.8, beer + 3, dawn + 1, .16); note(43.65, dawn, D + 2, .5); note(130.8, dawn, D + 2, .1); note(207.6, S[33]["start"], D + 2, .09)
x /= np.abs(x).max() * 1.25
with wave.open(str(P / "audio/score.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes())
