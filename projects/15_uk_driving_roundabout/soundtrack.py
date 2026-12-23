"""timing.json (what the scene is built on) and audio/mix.wav: voice + indicator ticks + ding + a small original tune."""
import json, sys, numpy as np, soundfile as sf
SR = 48000
GAP = dict(hook=.45, quiz=1.3, answer=.75, approach=.35, giveway=2.0, go=.25, left=.3, exit=1.3, recap=.6, cta=1.5)
CUES = dict(hook=[0, 1.55, 3.4], quiz=[0, 1.15, 2.7], answer=[0, 1.4], approach=[0, .9, 2.35, 3.65], giveway=[0, 1.3, 2.65], go=[0, 1.1, 2.66], left=[0, 1.5, 2.7], exit=[0, .75], recap=[0, .7, 2.0, 3.9], cta=[0, 1.45])
L = json.load(open("script.json"))["takes"][0]["lines"]; t = .25; T = []; V = []
for l in L:
    x, r = sf.read(f"audio/lines/{l['id']:02d}.wav"); x = x if x.ndim == 1 else x[:, 0]; assert r == SR
    k = np.where(np.abs(x) > .02)[0]; a = max(0, k[0] - 1500); x = x[a:k[-1] + 5000]; x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .11
    n = min(900, len(x)); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    d = len(x) / SR; T.append(dict(key=l["key"], start=round(t, 3), end=round(t + d, 3), cues=[round(t + max(0, c - a / SR if c else 0), 3) for c in CUES[l["key"]]])); V.append((t, x)); t += d + GAP[l["key"]]
dur = round(t, 2); json.dump(dict(duration=dur, lines=T), open("timing.json", "w"), indent=1)
if len(sys.argv) < 2: print(dur, [(l["key"], l["start"], l["end"]) for l in T]); sys.exit()
sig = json.loads(sys.argv[1]); N = int(dur * SR) + SR; voice, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(3)
def put(b, t, x, g=1.0):
    i = int(t * SR); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
for s, x in V: put(voice, s, x)
tt = lambda d: np.arange(int(d * SR)) / SR
def tick(f): q = tt(.035); return np.sin(2 * np.pi * f * q) * np.exp(-q * 160) + rng.normal(0, .3, len(q)) * np.exp(-q * 400)
def bell(f, d=.9): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * a * np.exp(-q * k) for m, a, k in ((1, 1, 5), (2.76, .35, 9), (5.4, .12, 16)))
for k in range(int(sig["right"] * 3) + 1, int(sig["off"] * 3) + 1): put(fx, k / 3, tick(1900 if k % 2 == 0 else 1350), .10)
for i, f in enumerate((784, 1047, 1319)): put(fx, sig["answer"] + .12 + i * .09, bell(f), .09)
for l in T:
    if l["key"] in ("quiz", "approach", "recap", "cta"):
        q = tt(.45); w = np.convolve(rng.normal(0, 1, len(q)), np.ones(24) / 24, "same"); put(fx, l["start"] - .35, w * np.sin(np.pi * q / .45) ** 2, .30)
bpm = 104; b = 60 / bpm; prog = [(262, 330, 392), (220, 262, 330), (175, 220, 262), (196, 247, 294)]
for i in range(int(dur / b) + 1):
    c = prog[(i // 4) % 4]
    for j, n in enumerate((c[0] * 2, c[2] * 2)): q = tt(.5); put(mus, i * b + j * b / 2, np.sin(2 * np.pi * n * q) * np.exp(-q * 9) + .25 * np.sin(8 * np.pi * n * q) * np.exp(-q * 30), .5)
    if i % 2 == 0: q = tt(.8); put(mus, i * b, np.sin(np.pi * c[0] * q) * np.exp(-q * 3.5) * np.minimum(1, q * 200), .7)
    q = tt(.05); put(mus, i * b + b / 2, np.diff(rng.normal(0, 1, len(q) + 1)) * np.exp(-q * 110), .10)
env = np.convolve(np.abs(voice), np.ones(9600) / 9600, "same"); duck = 1 - .6 * np.clip(env / .03, 0, 1)
mix = voice + fx + mus * .06 * duck; n = int(dur * SR); mix = mix[:n]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); st = np.stack([mix, mix], 1); sf.write("audio/mix.wav", st / max(1, np.abs(st).max() / .95), SR); print("mix", dur)
