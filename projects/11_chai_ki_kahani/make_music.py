#!/usr/bin/env python3
"""Synthesises an original, royalty-free tanpura-style drone bed (no AI credits).

Four-string cycle Pa-Sa-Sa-Sa(low) in C, plucked with a buzzy 'jawari' tone, plus a soft
low pad and a slow pulse; then room echo and loudness via ffmpeg.
  python3 projects/11_chai_ki_kahani/make_music.py [seconds]   -> audio/music.mp3
"""
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100
HERE = Path(__file__).resolve().parent


def pluck(freq, dur=4.0, seed=0):
    t = np.arange(int(SR * dur)) / SR
    rng = np.random.default_rng(seed)
    sig = np.zeros_like(t)
    for n in range(1, 16):
        amp = 1 / n ** 0.75
        # jawari: upper partials swell a little after the pluck, then fade
        swell = 1 + 0.6 * (n > 4) * np.sin(np.pi * np.clip(t / 1.2, 0, 1))
        sig += amp * swell * np.sin(2 * np.pi * freq * n * (1 + rng.normal(0, 0.0004)) * t)
    env = np.exp(-t / 1.6) * (1 - np.exp(-t / 0.004))
    return sig * env


def main():
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 90
    n = int(SR * secs)
    out = np.zeros(n + SR * 5)
    sa, pa, sa_lo = 130.81 * 2, 196.0, 130.81
    cycle = [pa, sa, sa, sa_lo]
    step = 0.95
    t, k = 0.0, 0
    while t < secs:
        f = cycle[k % 4]
        p = pluck(f, seed=k) * (0.9 if f != sa_lo else 1.1)
        i = int(t * SR)
        out[i:i + len(p)] += p
        t += step + (0.25 if k % 4 == 3 else 0)
        k += 1
    tt = np.arange(len(out)) / SR
    pad = 0.18 * (np.sin(2 * np.pi * 65.41 * tt) + 0.5 * np.sin(2 * np.pi * 98.0 * tt))
    pad *= 0.6 + 0.4 * np.sin(2 * np.pi * tt / 8.0)
    out += pad
    out = out[:n]
    fade = int(SR * 3)
    out[:fade] *= np.linspace(0, 1, fade)
    out[-fade:] *= np.linspace(1, 0, fade)
    out = out / np.max(np.abs(out)) * 0.8
    raw = HERE / "build" / "music_raw.wav"
    raw.parent.mkdir(exist_ok=True)
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype("<i2").tobytes())
    dst = HERE / "audio" / "music.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af",
                    "lowpass=f=6000,aecho=0.8:0.6:60|110:0.25|0.15,loudnorm=I=-20:TP=-2",
                    "-ac", "2", "-b:a", "192k", str(dst)], check=True)
    print("wrote", dst)


if __name__ == "__main__":
    main()
