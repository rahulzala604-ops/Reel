#!/usr/bin/env python3
"""Free audio for the 2D version: Piper voices, synth sound effects and music, plus mouth
movement data for scenes.html and caption times.   python3 cartoon2d/make_audio.py"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

P = Path(__file__).resolve().parents[1]
TOOL = P.parents[1] / "tools/piper_voice.py"
SR = 44100
LEN = [4, 4, 4, 4, 6, 4, 4]
rng = np.random.default_rng(5)
# clip, start second, speaker, text, captions
LINES = [
    (1, 0.15, "narr", "ये महारानी नहीं... महारानी के पति हैं!", ["Ye Maharani nahi...", "Maharani ke PATI hain!"]),
    (2, 0.60, "banwari", "वाह! हिलना मत, महारानी!", ["Waah!", "Hilna mat, Maharani!"]),
    (3, 0.20, "narr", "पति भँवर सिंह को... हो गई जलन!", ["Pati Bhanwar Singh ko...", "ho gayi JALAN!"]),
    (4, 0.20, "narr", "बीवी गई चाय पीने, और इन्होंने ओढ़ लिया घूँघट!", ["Biwi gayi chai peene", "aur odh liya GHUNGHAT!"]),
    (5, 0.60, "banwari", "महारानी... आपकी मूँछ?", ["Maharani...", "aapki MOOCHH?"]),
    (5, 3.30, "bhanwar", "जी... ख़ानदानी है!", ["Ji...", "KHANDAANI hai!"]),
    (6, 0.20, "narr", "और वही तस्वीर... पूरे जयपुर में मशहूर हो गई!", ["Aur wahi tasveer...", "Jaipur mein | MASHHOOR ho gayi!"]),
    (7, 0.70, "chandrika", "हिलना मत, महारानी!", ["Hilna mat, Maharani!"]),
]
# second at which the caption changes inside a line (word times from faster-whisper)
CUT = {(1, "narr"): 1.08, (2, "banwari"): 1.32, (3, "narr"): 1.22, (4, "narr"): 1.65,
       (5, "banwari"): 1.24, (5, "bhanwar"): 3.6, (6, "narr"): 1.05}
SPEAK = {"narr": ["--pace", "1.0"], "banwari": ["--pace", "1.15", "--pitch", "-3"],
         "bhanwar": ["--pace", "1.15", "--pitch", "5"],
         "chandrika": ["--pace", "1.05", "--voice", "hi_IN-priyamvada-medium"]}


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, "f4").copy()


def save(f, x):
    f.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", str(f)],
                   input=np.clip(x, -1, 1).astype("f4").tobytes(), check=True)


def add(buf, x, t, g=1.0):
    i = int(t * SR)
    x = x[:max(0, len(buf) - i)]
    buf[i:i + len(x)] += g * x


def tt(d):
    return np.arange(int(d * SR)) / SR


def boing():
    t = tt(0.9)
    f = 190 + 120 * np.exp(-2 * t) * np.sin(2 * np.pi * 11 * t) + 160 * t
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-3.5 * t)


def swish():
    t = tt(0.35)
    return np.convolve(rng.normal(0, 1, len(t)), np.ones(12) / 12, "same") * np.sin(np.pi * t / 0.35) ** 2


def claps(d):
    out = np.zeros(int(d * SR))
    for _ in range(int(d * 45)):
        t = tt(0.03)
        c = np.diff(rng.normal(0, 1, len(t) + 1)) * np.exp(-t * 180)
        add(out, c, rng.uniform(0, d - 0.04), rng.uniform(0.05, 0.22))
    return out * np.minimum(1, np.linspace(0, 4, len(out)))


def pluck(f, d=0.5):
    n = int(SR / f)
    b = rng.uniform(-1, 1, n)
    out = np.empty(int(d * SR))
    for i in range(0, len(out), n):
        out[i:i + n] = b[:len(out[i:i + n])]
        b = 0.5 * (b + np.roll(b, 1)) * 0.995
    return out


def drum(lo):
    t = tt(0.28)
    f = (85 if lo else 270) * (1 + 0.9 * np.exp(-t * 35))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (12 if lo else 26))


def music(d=32):
    """Bouncy folk-ish loop: dholak pattern, plucked tune in a major pentatonic, drone."""
    m = np.zeros(int(d * SR))
    beat = 60 / 116
    sa = 293.66
    n = lambda s: sa * 2 ** (s / 12)
    tune = [0, 4, 7, 4, 9, 7, 4, 2, 0, 2, 4, 7, 4, 2, 0, None, 7, 9, 12, 9, 7, 4, 7, None, 9, 7, 4, 2, 4, 2, 0, None]
    step = beat / 2
    for i in range(int(d / step)):
        t = i * step
        s = tune[i % len(tune)]
        if s is not None:
            add(m, pluck(n(s)), t, 0.30)
        if i % 8 in (0, 3, 6):
            add(m, drum(True), t, 0.5)
        if i % 8 in (2, 4, 5, 7):
            add(m, drum(False), t, 0.22)
        if i % 4 == 0:
            add(m, pluck(n(-12), 0.9), t, 0.25)
    return m / np.abs(m).max() * 0.7


def main():
    tracks = [np.zeros(int(d * SR)) for d in LEN]
    mouth, cues, t0 = {}, [], np.cumsum([0] + LEN)
    with tempfile.TemporaryDirectory() as td:
        for who, opts in SPEAK.items():
            f = Path(td) / f"{who}.txt"
            f.write_text("".join(f"{i:02d}|{l[3]}\n" for i, l in enumerate(LINES) if l[2] == who))
            subprocess.run([sys.executable, str(TOOL), str(f), f"{td}/{who}", *opts], check=True, capture_output=True)
        for i, (clip, start, who, _, caps) in enumerate(LINES):
            v = load(f"{td}/{who}/{i:02d}_narr.mp3")
            add(tracks[clip - 1], v, start)
            dur = len(v) / SR
            if start + dur > LEN[clip - 1]:
                sys.exit(f"line {i} is too long for clip {clip}")
            hop = SR // 30
            env = [float(np.sqrt(np.mean(v[k:k + hop] ** 2))) for k in range(0, len(v), hop)]
            top = max(env)
            mouth[f"{clip}_{who}"] = {"start": start, "env": [round(min(1, e / top * 1.2), 2) for e in env]}
            cut = CUT.get((clip, who))
            base = float(t0[clip - 1])
            spans = [(start, cut), (cut, start + dur + 0.35)] if cut else [(start, start + dur + 0.5)]
            cues += [(base + a, base + min(b, LEN[clip - 1] - 0.05), c) for (a, b), c in zip(spans, caps)]
            print(f"clip {clip} {who:9} {start:.2f}-{start + dur:.2f}s  ")
    add(tracks[0], boing(), 1.1, 0.12)
    add(tracks[3], swish(), 1.7, 0.6)
    add(tracks[4], boing(), 2.35, 0.2)
    add(tracks[5], claps(4), 0, 0.14)
    for i, x in enumerate(tracks, 1):
        save(P / f"audio/2d_{i:02d}.mp3", x)
    save(P / "audio/2d_music.mp3", music())
    (P / "cartoon2d/mouth.js").write_text("window.MOUTH=" + json.dumps(mouth) + ";\n")
    ts = lambda s: f"00:00:{s:06.3f}"
    (P / "cartoon2d/cues.txt").write_text("".join(f"{ts(a)} --> {ts(b)} {c}\n" for a, b, c in cues))


main()
