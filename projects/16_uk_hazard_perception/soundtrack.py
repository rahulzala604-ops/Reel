"""timing.json (what the scene is built on) and, given `node render.js info` signals, audio/mix.wav."""
import json, sys, numpy as np, soundfile as sf
SR = 48000; words = json.load(open("audio/en/words.json"))
GAP = dict(hook=.35, rule=.4, **{"try": 8.0}, replay=.3, parked=.35, develop=.6, score=.7, warn=.8, two=6.9, ball=1.5, pass_=.7, cta=1.6)
# caption cue = index of the word it starts on; "at" = action -> word index
CUE = dict(hook=[0, 3], rule=[0, 5, 10, 16], replay=[0, 4], parked=[0, 4, 8], develop=[0, 4, 6, 11, 16], score=[0, 6], warn=[0, 5, 9], two=[0, 2], ball=[0, 2, 6, 9], pass_=[0, 4], cta=[0, 4], **{"try": [0, 2, 6]})
AT = {"rule:0.4": 7, "rule:0.62": 12, "parked:0.3": 8, "develop:0.2": 4, "develop:0.22": 4, "develop:0.62": 9, "develop:0.9": 16, "score:0.55": 8, "score:0.5": 8, "warn:0.1": 3, "warn:0.72": 12, "ball:0.25": 1, "ball:0.3": 1, "ball:0.62": 9, "pass:0.35": 4}
L = json.load(open("script_en.json"))["takes"][0]["lines"]; t = .25; T = []; V = []; marks = {}
for l in L:
    k0 = l["key"]; kk = "pass_" if k0 == "pass" else k0; W = [w[1] for w in words[k0]]
    x, r = sf.read(f"audio/en/{l['id']:02d}.wav"); x = x if x.ndim == 1 else x[:, 0]; assert r == SR
    k = np.where(np.abs(x) > .02)[0]; a = max(0, k[0] - 1500); x = x[a:k[-1] + 5000]; x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .11
    n = min(900, len(x)); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); d = len(x) / SR
    for c in CUE[kk]: assert c < len(W), (k0, c, words[k0])
    T.append(dict(key=k0, start=round(t, 3), end=round(t + d, 3), cues=[round(t + (max(0, W[c] - a / SR) if c else 0), 3) for c in CUE[kk]]))
    marks.update({m: round((W[i] - a / SR) / d, 3) for m, i in AT.items() if m.split(":")[0] == k0}); V.append((t, x)); t += d + GAP[kk]
dur = round(t, 2); json.dump(dict(duration=dur, lang="en", at=marks, lines=T), open("timing.json", "w"), indent=1)
if len(sys.argv) < 2: print(dur, [(l["key"], l["start"], l["end"]) for l in T], [(k, words[k.split(":")[0]][i][0]) for k, i in AT.items()], [[words[l["key"]][c][0] for c in CUE["pass_" if l["key"] == "pass" else l["key"]]] for l in L]); sys.exit()
sig = json.loads(sys.argv[1]); N = int(dur * SR) + SR; voice, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(3)
def put(b, t, x, g=1.0):
    i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
for s, x in V: put(voice, s, x)
tt = lambda d: np.arange(int(d * SR)) / SR; S = {l["key"]: l for l in T}
def click(): q = tt(.05); return rng.normal(0, .8, len(q)) * np.exp(-q * 700) + np.sin(2 * np.pi * 2300 * q) * np.exp(-q * 220)
def bell(f, d=.9): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * a * np.exp(-q * k) for m, a, k in ((1, 1, 5), (2.76, .35, 9), (5.4, .12, 16)))
def whoosh(d=.45): q = tt(d); return np.convolve(rng.normal(0, 1, len(q)), np.ones(24) / 24, "same") * np.sin(np.pi * q / d) ** 2
def low(n, k): return np.convolve(rng.normal(0, 1, n), np.ones(k) / k, "same")
for a in ("tapA", "tapB"):
    put(fx, sig[a], click(), .3); [put(fx, sig[a] + .1 + i * .08, bell(f), .07) for i, f in enumerate((784, 1175))]
for i, f in enumerate((784, 1047, 1319)): put(fx, sig["five"] + i * .09, bell(f), .08)
for i in range(18): put(fx, sig["flags"] + i * .11, click(), .13)
q = tt(.6); put(fx, S["warn"]["start"] + marks["warn:0.72"] * (S["warn"]["end"] - S["warn"]["start"]), np.sign(np.sin(2 * np.pi * 130 * q)) * np.exp(-q * 5), .035)
for x in (sig["replay"], S["two"]["start"] - .3, sig["replayB"], S["pass"]["start"] - .3): put(fx, x - .22, whoosh(), .32)
p = sig["play"]
for a, b in ((p[0], p[1]), (p[2], p[3])):  # car on the road, and a soft heartbeat while the viewer watches
    n = int((b - a) * SR); q = np.arange(n) / SR; e = np.minimum(1, np.minimum(q * 3, (b - a - q) * 3)); eng = sum(np.sin(2 * np.pi * f * q) / j for j, f in enumerate((62, 124, 187), 1)); put(fx, a, (low(n, 90) * .5 + eng * .1) * e, .2)
    for h in np.arange(a + .3, b - .3, .8):
        for o, v in ((0, 1), (.17, .7)): q2 = tt(.2); put(fx, h + o, np.sin(2 * np.pi * 58 * q2) * np.exp(-q2 * 22), .16 * v)
bpm = 104; b = 60 / bpm; prog = [(220, 262, 330), (175, 220, 262), (262, 330, 392), (196, 247, 294)]
for i in range(int(dur / b) + 1):
    c = prog[(i // 4) % 4]
    for j, m in enumerate((c[0] * 2, c[2] * 2)): q = tt(.5); put(mus, i * b + j * b / 2, np.sin(2 * np.pi * m * q) * np.exp(-q * 9) + .25 * np.sin(8 * np.pi * m * q) * np.exp(-q * 30), .5)
    if i % 2 == 0: q = tt(.8); put(mus, i * b, np.sin(np.pi * c[0] * q) * np.exp(-q * 3.5) * np.minimum(1, q * 200), .7)
m = np.arange(N) / SR; quiet = np.ones(N)
for a, z in ((p[0], p[1]), (p[2], p[3])): quiet *= 1 - .75 * np.clip(np.minimum((m - a) * 2, (z - m) * 2), 0, 1)
env = np.convolve(np.abs(voice), np.ones(9600) / 9600, "same"); duck = 1 - .6 * np.clip(env / .03, 0, 1)
mix = voice + fx + mus * .06 * duck * quiet; n = int(dur * SR); mix = mix[:n]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); st = np.stack([mix, mix], 1); sf.write("audio/mix.wav", st / max(1, np.abs(st).max() / .95), SR); print("mix", dur)
