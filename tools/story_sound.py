"""Synthesised sound for 3D stories: extra effects + a simple score. numpy only, no samples, nothing to license.
Everyday hits (whoosh, impact, boom, riser, tick, click, stamp...) come from the cinematic-film skill's build_sfx.py."""
import importlib.util, inspect
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
_sp = importlib.util.spec_from_file_location("bsfx", Path.home() / ".claude/skills/cinematic-film/scripts/build_sfx.py")
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)

def T(d): return np.arange(int(d * SR)) / SR
def nz(d, s=0): return np.random.default_rng(s).standard_normal(int(d * SR))
def bp(x, lo, hi): return sosfilt(butter(2, [lo, min(hi, SR * .45)], "band", fs=SR, output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def norm(x, p=.8): return x / (np.abs(x).max() + 1e-9) * p
def env(n, a, r): e = np.ones(n); a, r = int(a * SR), int(r * SR); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e

def rumble(seed=0, dur=3.5):
    t = T(dur); x = lp(nz(dur, seed), 110) * 6 + bp(nz(dur, seed + 1), 150, 900) * np.exp(-t * 1.6) * (1 + .8 * np.sign(np.sin(t * 37 + 3 * np.sin(t * 11))))
    return norm(x * np.minimum(t / .06, 1) * np.exp(-t * .9), .9)
def drill(seed=0, dur=3.):
    t = T(dur); w = 1 + .03 * np.sin(2 * np.pi * 1.7 * t); ph = 2 * np.pi * np.cumsum(62 * w) / SR
    x = np.sign(np.sin(ph)) * .25 + np.sin(ph * 2.01) * .3 + bp(nz(dur, seed), 700, 3500) * .35 * (.6 + .4 * np.sin(ph / 4)); return norm(lp(x, 3800) * env(len(t), .25, .25), .55)
def grind(seed=0, dur=1.):
    t = T(dur); x = bp(nz(dur, seed), 1800, 6500) + sum(np.sin(2 * np.pi * f * t + 4 * np.sin(2 * np.pi * 31 * t)) for f in (1430, 2210, 3170)) * .3; return norm(x * env(len(t), .01, .35), .5)
def snap(seed=0):
    t = T(1.1); x = nz(1.1, seed) * np.exp(-t * 70) + sum(np.sin(2 * np.pi * f * t * (1 + .02 * np.exp(-t * 8))) * np.exp(-t * d) for f, d in ((310, 7), (787, 9), (1430, 11), (2680, 15))) * .4; return norm(x, .95)
def clang(seed=0):
    t = T(1.5); return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((190, 5), (452, 4), (803, 6), (1370, 8), (2210, 12))) + nz(1.5, seed) * np.exp(-t * 60) * 1.5, .9)
def buzzer(seed=0): t = T(.65); return norm(lp(np.sign(np.sin(2 * np.pi * 118 * t)) + np.sign(np.sin(2 * np.pi * 149 * t)), 1800) * env(len(t), .01, .06), .5)
def bell(f, d=1.3): t = T(d); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 6)) * np.exp(-t * 4)
def ding(seed=0): return norm(bell(1318), .5)
def lift(seed=0): a, b = bell(880, 1.6), bell(698, 1.6); x = np.zeros(int(2.0 * SR)); x[:len(a)] += a; n = int(.4 * SR); x[n:n + len(b)] += b[:len(x) - n]; return norm(x, .5)
def coin(seed=0): a, b = bell(988, .3), bell(1319, .9); x = np.zeros(int(.95 * SR)); x[:len(a)] += a; n = int(.08 * SR); x[n:n + len(b)] += b[:len(x) - n]; return norm(x, .5)
def beep(seed=0): t = T(.12); return np.sin(2 * np.pi * 1050 * t) * env(len(t), .005, .02) * .4
def alarm(seed=0, dur=1.6): t = T(dur); return norm(lp(np.sign(np.sin(2 * np.pi * np.where((t * 4).astype(int) % 2, 880, 660) * t)), 3000) * env(len(t), .01, .1), .35)
def applause(seed=0, dur=5.):
    r = np.random.default_rng(seed); n = int(dur * SR); x = np.zeros(n)
    for _ in range(int(dur * 170)):
        i = r.integers(0, n - 1500); f = r.uniform(900, 2300); k = np.arange(1200) / SR; x[i:i + 1200] += r.uniform(.2, 1) * r.standard_normal(1200) * np.exp(-k * r.uniform(150, 320)) * np.sin(2 * np.pi * f * k + 1)
    t = T(dur); return norm(x[:len(t)] * env(len(t), .6, 1.2), .5)
def wind(seed=0, dur=3.): t = T(dur); a = bp(nz(dur, seed), 300, 1100); b = bp(nz(dur, seed + 1), 900, 2600); k = np.linspace(0, 1, len(t)); return norm((a * (1 - k) + b * k) * k ** .7 * env(len(t), .1, .08), .5)
def boing(seed=0): t = T(1.4); f = 95 + 60 * np.sin(2 * np.pi * 6.5 * t) * np.exp(-t * 2.2); return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.4) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4), .8)
def drip(seed=0): t = T(.35); return norm(np.sin(2 * np.pi * (700 + 900 * t / .35) * t) * np.exp(-t * 22), .3)
def dig(seed=0): t = T(.3); return norm(bp(nz(.3, seed), 300, 2600) * np.exp(-t * 26) + np.sin(2 * np.pi * 480 * t) * np.exp(-t * 40) * .5, .55)
def cash(seed=0): r = np.concatenate([bp(nz(.075, seed + i), 1500, 7000) * np.hanning(int(.075 * SR)) for i in range(9)]); return norm(r, .3)
def peel(seed=0): t = T(.7); return norm(bp(nz(.7, seed), 900, 5200) * (np.random.default_rng(seed).random(len(t)) > .6) * np.linspace(.3, 1, len(t)) * env(len(t), .05, .03), .45)
MY = {k: v for k, v in globals().items() if callable(v) and k in "rumble drill grind snap clang buzzer ding lift coin beep alarm applause wind boing drip dig cash peel".split()}

def effects(cues, total):
    out = np.zeros((int((total + 3) * SR), 2))
    for i, c in enumerate(cues):
        t, k, g = c[:3]; d = c[3] if len(c) > 3 else None; f = MY.get(k) or B.SOUNDS[k]; kw = {"dur": d} if d and "dur" in inspect.signature(f).parameters else {}
        x = np.asarray(f(seed=100 + i, **kw), float); x = x if x.ndim == 1 else x.mean(axis=int(x.shape[0] > x.shape[1])); x = x * min(1, .8 / (np.abs(x).max() + 1e-9))
        a = int(t * SR); x = x[:len(out) - a]; p = ((i * 37) % 11 - 5) / 22; out[a:a + len(x), 0] += x * g * (1 - max(0, p)); out[a:a + len(x), 1] += x * g * (1 + min(0, p))
    return out[:int(total * SR)]

# ---------------------------------------------------------------- score
def mid(n): return 440 * 2 ** ((n - 69) / 12)
def pad(notes, d, bright=900):
    t = T(d); x = np.zeros((len(t), 2))
    for n in notes:
        for k, det in enumerate((-.06, .05, .0)):
            f = mid(n + det); s = 2 * ((f * t + k * .31) % 1) - 1; x[:, k % 2] += s; x[:, 1 - k % 2] += s * .4
    x = np.stack([lp(x[:, c], bright) for c in (0, 1)], 1); return x * env(len(t), min(1., d * .3), min(1.2, d * .35))[:, None] / len(notes) / 3
def pluck(n, d=.9, br=3.): t = T(d); f = mid(n); return sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (br + 2.2 * h)) / h for h in (1, 2, 3, 4))
def kick(): t = T(.35); return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 9)
def hat(s): t = T(.06); return bp(nz(.06, s), 6000, 14000) * np.exp(-t * 70) * .3
def reverb(x, d=2.2, w=.3):
    t = T(d); ir = np.stack([bp(nz(d, 50 + c), 200, 5000) * np.exp(-t * 3.2) for c in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); return x + w * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
def score(kind, total, marks):
    """marks: seconds of the mood changes: hope1, fall, hope2 for 'rescue'; calm for 'fast'; win for 'thief'"""
    n = int((total + 4) * SR); x = np.zeros((n, 2))
    def add(s, t, g):
        a = int(t * SR); s = s if s.ndim == 2 else np.stack([s, s], 1); s = s[:max(0, n - a)]; x[a:a + len(s)] += s * g
    if kind == "rescue":
        dark, hope = [(38, 50, 57, 60, 65), (34, 46, 53, 58, 62), (31, 43, 55, 58, 62), (33, 45, 52, 57, 61)], [(34, 46, 53, 58, 62), (41, 53, 57, 60, 65), (36, 48, 55, 60, 64), (38, 50, 57, 62, 65)]
        h1, f, h2 = marks; b = 60 / 72; t = i = 0
        while t < total:
            hp = h1 <= t < f or t >= h2; ch = (hope if hp else dark)[i % 4]; add(pad(ch, 4 * b + .9, 1300 if hp else 520), t, .55 if hp else .5)
            for q in range(8):
                if hp: add(pluck(ch[1 + (q * 2) % 4] + 12 + (12 if t >= h2 and q % 2 else 0), 1.3), t + q * b / 2, .11 if t < h2 else .16)
                elif q % 4 == 0: add(kick(), t + q * b / 2, .5); add(kick(), t + q * b / 2 + .24, .3)
            if t >= h2:
                for q in range(4): add(kick(), t + q * b, .4)
            t += 4 * b; i += 1
    else:
        b = 60 / (112 if kind == "fast" else 100); w = marks[0]; t = i = 0
        prog = [(45, 57, 60, 64), (41, 53, 57, 60), (43, 55, 59, 62), (40, 52, 56, 59)] if kind == "fast" else [(38, 50, 53, 57), (38, 50, 53, 58), (34, 46, 50, 53), (33, 45, 49, 52)]
        win = [(41, 53, 57, 60), (36, 48, 52, 55), (43, 55, 59, 62), (45, 57, 60, 64)]
        while t < total:
            ok = t >= w; ch = (win if ok else prog)[i % 4]; add(pad(ch[1:], 4 * b + .6, 900 if ok else 480), t, .34)
            for q in range(8):
                add(lp(pluck(ch[0], .4, 5), 500), t + q * b / 2, .5 if q in (0, 3, 6) or kind == "fast" else .18); add(hat(q + i * 8), t + q * b / 2 + b / 4, .5 if kind == "fast" else .3)
                if kind == "fast" or ok: add(pluck(ch[1 + q % 3] + 12, .5, 5), t + q * b / 2, .13)
                elif q in (2, 5): add(pluck(ch[1 + (q + i) % 3] + 24, .8, 6), t + q * b / 2, .07)
            for q in ((0, 1, 2, 3) if kind == "fast" else (0, 2)): add(kick(), t + q * b, .6)
            t += 4 * b; i += 1
    x = reverb(x)[:int(total * SR)]; k = int(1.6 * SR); x[-k:] *= np.linspace(1, .25, k)[:, None]; return x / np.abs(x).max() * .7
