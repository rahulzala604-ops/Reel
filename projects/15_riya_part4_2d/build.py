#!/usr/bin/env python3
"""Riya Ka Reply, Part 4 (2D): voice timing -> timeline.json, voices + SFX + music -> audio/mix.wav.
Then:  REEL_DIR=. node ../12_riya_ka_reply_2d/render.js [seconds ...]"""
import json, subprocess
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parent; A1 = P.parent / "11_riya_ka_reply/audio"; SR, FPS = 48000, 30
N_, ND = 1.10, .94   # narrator speed, narrator pitch (a little darker)
def n(i): return P / f"audio/n{i}_narr.mp3"
def f(k): return P / f"audio/{k}_narr.mp3"
# key: file, in, out (None = whole), gap before, captions [(share, text)]
V = {
 "n1": (n(1), 0, None, .15, [(.42, "Aarav ne kaha tha..."), (.58, "MUD KAR mat dekhna")]),
 "n2": (n(2), 0, None, .20, [(.35, "Toh Riya ne"), (.65, "phone ka CAMERA khol liya")]),
 "n3": (n(3), 0, None, .30, [(.28, "Aur camera mein..."), (.30, "uske THEEK peeche"), (.42, "DULHAN khadi thi")]),
 "b1": (f("b1"), 0, None, .55, [(.55, '"MUD JA, Riya...'), (.45, 'bas ek baar"')]),
 "n4": (n(4), 0, None, .45, [(.30, "Riya samajh gayi"), (.70, "jo MUDA... wo sheeshe mein QAID")]),
 "n5": (n(5), 0, None, .40, [(.35, "Usne phone ghumaya"), (.65, "aur SCREEN dulhan ki taraf kar di")]),
 "n6": (n(6), 0, None, .45, [(1, "Screen mein koi CHEHRA nahi tha")]),
 "b2": (f("b2"), 0, None, .35, [(.42, '"Main kahan hoon?'), (.58, 'Mera CHEHRA kahan hai?"')]),
 "n7": (n(7), 0, None, .40, [(.40, "Kyunki GHAMAND ka"), (.60, "apna koi chehra nahi hota")]),
 "n8": (n(8), 0, None, 1.7, [(.55, "Subah Riya us mod pe gayi"), (.45, "jahan Aarav gira tha")]),
 "n9": (n(9), 0, None, .30, [(.45, "HEERE ki angoothi bech kar"), (.55, "usne wahan ek LIGHT lagwa di")]),
 "n10": (n(10), 0, None, .35, [(.42, "Taaki phir koi"), (.58, "ANDHERE mein na kho jaye")]),
 "n11": (n(11), 0, None, .60, [(.24, "Usi raat"), (.42, "2 baj ke 7 minute pe"), (.34, "MESSAGE aaya")]),
 "g1": (A1 / "v1.mp3", 8.85, 10.70, .55, [(1, '"Bahut khoobsurat lag rahi ho"')]),
 "n12": (n(12), 0, None, .75, [(.35, "Is baar..."), (.65, "Riya ne MUD KAR dekha")]),
 "n13": (n(13), 0, None, .90, [(.35, "Aur Aarav..."), (.65, "MUSKURA kar chala gaya")]),
 "n14": (n(14), 0, None, 1.4, [(1, "Kisi APNE se naaraz ho?")]),
 "n15": (n(15), 0, None, .20, [(1, "Yeh reel use BHEJ do")]),
 "n16": (n(16), 0, None, .35, [(.55, "Aur nayi kahani ke liye"), (.45, "FOLLOW kar lo")]),
}
def dec(f, *af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), *(["-af", ",".join(af)] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def edge(x, a=.01, b=.03): i, j = int(a * SR), int(b * SR); x = x.copy(); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def lvl(x): return x * .13 / np.sqrt((x[np.abs(x) > .01] ** 2).mean())
X, T, t = {}, {}, 0.
for k, (f, a, b, gap, _) in V.items():
    cut = [f"atrim={a}:{b}", "asetpts=PTS-STARTPTS"] if b else []
    pitch = [f"aresample={SR}", f"asetrate={int(SR * ND)}", f"aresample={SR}", f"atempo={N_ / ND:.4f}"] if k[0] == "n" else [f"aresample={SR}", "asetrate=46500", f"aresample={SR}", "atempo=1.0"] if k[0] == "g" else [f"aresample={SR}", "atempo=1.06"] if k[0] == "b" else []
    X[k] = edge(lvl(dec(f, *cut, *pitch))); t += gap; T[k] = (round(t, 3), round(t + len(X[k]) / SR, 3)); t = T[k][1]
END = t + 1.0
s, e = lambda k: T[k][0], lambda k: T[k][1]
SHOTS = [("open4", 0), ("selfie", s("n3") - .2), ("whisper", s("b1") - .25), ("rule", s("n4") - .2), ("flip", s("n5") - .2), ("noface", s("n6") - .15), ("empty", s("b2") - .15),
 ("gone", s("n7") - .15), ("roadday", s("n8") - .3), ("lamp", s("n9") - .15), ("msg4", s("n11") - .25), ("turned", s("n12") - .3), ("bye", s("n13") - .55), ("send", s("n14") - .4)]
ENDS = [x[1] for x in SHOTS[1:]] + [END]; D = dict(SHOTS); SUCK = e("n7") + .1
N = int(END * FPS); mouth = np.zeros(N)
for k in ("b1", "b2", "g1"):
    x = X[k]; h = SR // FPS; q = np.array([np.sqrt((x[j * h:(j + 1) * h] ** 2).mean()) for j in range(len(x) // h)]); q = np.clip(q / np.percentile(q, 92), 0, 1); i = int(s(k) * FPS); mouth[i:i + len(q)] = q[:N - i]
cap = []
for k, v in V.items():
    a, d = s(k), e(k) - s(k)
    for sh, tx in v[4]: cap.append([round(a, 3), round(a + d * sh, 3), tx.upper()]); a += d * sh
json.dump({"name": "Riya_Ka_Reply_Part4_2D", "end": END, "fps": FPS, "T": T, "shots": SHOTS, "ends": ENDS, "suck": SUCK, "cap": cap, "mouth": [round(float(m), 2) for m in mouth]}, open(P / "timeline.json", "w"))
print(f"{END:.1f}s", {a: round(b, 1) for a, b in SHOTS})

M = int(END * SR); vo, fx = np.zeros(M), np.zeros(M); r = np.random.default_rng(3); tt = np.arange(M) / SR
def add(buf, x, at, g=1.): i = max(0, int(at * SR)); x = x[:M - i]; buf[i:i + len(x)] += x * g
def tone(fr, d, dk=0): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * fr * q) * (np.exp(-q * dk) if dk else 1)
def boom(d=1.6): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (36 * q + 9 * (1 - np.exp(-q * 9)))) * np.exp(-q * 3)
def buzz(d): return edge((tone(155, d) + .5 * tone(310, d) + .3 * tone(465, d)) * (.75 + .25 * np.sign(tone(24, d))))
def riser(d): m = int(d * SR); return edge(np.convolve(r.normal(0, 1, m), np.ones(12) / 12, "same") * np.linspace(0, 1, m) ** 3)
click = r.normal(0, 1, 900) * np.exp(-np.arange(900) / 130)
for k, x in X.items():
    add(vo, x, s(k))
    if k[0] == "g":
        for d, g in ((.11, .30), (.23, .20), (.41, .13), (.66, .07)): add(vo, x, s(k) + d, g)
    if k[0] == "b":                                            # the thing from the mirror: a lower double and a cold echo
        low = edge(lvl(dec(V[k][0], f"aresample={SR}", "asetrate=36000", f"aresample={SR}", f"atempo={1.06 / .75:.4f}"))); add(vo, low, s(k) + .012, .5)
        for d, g in ((.09, .26), (.21, .16), (.37, .10)): add(vo, x, s(k) + d, g)
def shehnai(notes, bend=0.):                                   # nasal reed, slightly out of tune = uneasy wedding
    out = []
    for f, d in notes:
        q = np.arange(int(d * SR)) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * 5.6 * q) * np.clip(q * 4, 0, 1) - bend * q / d)) / SR
        out.append(edge(sum(np.sin(ph * h) * a for h, a in ((1, .5), (2, .8), (3, 1), (4, .7), (5, .45), (6, .25))), .04, .06))
    x = np.concatenate(out); y = x.copy()
    for d, g in ((.09, .4), (.19, .3), (.33, .2)): i = int(d * SR); y[i:] += x[:-i] * g
    return y / np.abs(y).max()
Sa = 466.; tune = [(Sa, .5), (Sa * 16 / 15, .3), (Sa * 5 / 4, .7), (Sa * 16 / 15, .3), (Sa, .6), (Sa * 15 / 16, .4), (Sa, 1.2)]
gl = dec(A1 / "sfx_glass.mp3"); gl /= np.abs(gl).max(); pk = int(np.argmax(np.abs(gl)))
def smash(at, g, d=1.2): add(fx, edge(gl[max(0, pk - 1200):pk + int(d * SR)], .005, .4), at, g); add(fx, click, at, g)
def ding(at): add(fx, tone(1175, .5, 9) + .6 * tone(1760, .5, 12), at, .12); add(fx, buzz(.4), at, .06)
def chord(at, fs, g=.032, d=4.): [add(fx, edge(tone(q, d, .55), .3, .6), at + .12 * i, g) for i, q in enumerate(fs)]
add(fx, boom(1.8), .05, .5); add(fx, click, D["selfie"], .3); add(fx, click, D["selfie"] + .07, .2)
bh = s("n3") + .58 * (e("n3") - s("n3")); add(fx, riser(.8), bh - .8, .22); add(fx, boom(1.8), bh, .8); add(fx, shehnai(tune, .06), D["whisper"], .035)
qd = s("n4") + .3 * (e("n4") - s("n4")); add(fx, boom(), qd, .5)
w_ = s("n5") + .1; add(fx, np.concatenate([riser(.35), riser(.35)[::-1]]), w_, .2); add(fx, boom(), s("n6") + .3, .6)
for q in np.arange(D["empty"], SUCK, .31): add(fx, edge(r.normal(0, 1, int(.07 * SR))), q + .1 * r.random(), .03)     # screen static
add(fx, riser(1.0), SUCK - .25, .34); smash(SUCK + .8, .6, 1.2); add(fx, boom(1.8), SUCK + .8, .8)
for i in range(9): q = D["roadday"] + .3 + i * .55; add(fx, edge(np.sin(2 * np.pi * np.cumsum(2600 + 700 * np.sin(np.linspace(0, 9, int(.14 * SR)))) / SR)), q + .2 * r.random(), .018)   # birds
chord(D["roadday"], (294, 370, 440)); on = s("n9") + .62 * (e("n9") - s("n9")); add(fx, click, on, .5); add(fx, edge(tone(100, 1.2, 2) + .5 * tone(200, 1.2, 2)), on, .05); chord(on, (392, 494, 587, 784), .035)
ding(s("g1") - .35); chord(s("g1"), (330, 415, 494), .028); chord(D["turned"], (349, 440, 523, 659), .03); chord(D["bye"] + .2, (392, 494, 587, 784, 988), .036, 5.)
ding(s("n15") + .45); add(fx, np.concatenate([riser(.3), riser(.3)[::-1]]), s("n15") + .7, .15)
for q in np.arange(.4, SUCK, .95): add(fx, tone(52, .22, 16), q, .26); add(fx, tone(48, .22, 18), q + .2, .17)
mu = dec(A1 / "music.mp3"); c = 2 * SR                         # music is shorter than the reel: loop it with a crossfade
mu = mu[int(1.5 * SR):-int(1.5 * SR)]
while len(mu) < M: y = mu.copy(); z = y[:c] * np.linspace(0, 1, c) + mu[-c:] * np.linspace(1, 0, c); mu = np.concatenate([mu[:-c], z, y[c:]])
mu = mu[:M]; mu = mu * .055 / np.sqrt((mu ** 2).mean()); w = int(.12 * SR); mu *= 1 - .45 * np.clip(np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, "same")) / .08, 0, 1)
def dip(a, b, g=0., f=.05): return np.interp(tt, [a - f, a, b, b + .5], [1, g, g, 1])
mu *= dip(bh - .7, bh - .02) * dip(SUCK + .85, D["roadday"] + .4) * dip(D["roadday"], D["msg4"], .22) * dip(s("g1") - .4, END, .25)
mix = (vo + fx + mu) * np.interp(tt, [END - .9, END], [1, 0]); mix = np.tanh(mix / mix.std() * .11 * 1.25); side = np.roll(mu, 700) * .175
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.78:level=false", "-ar", str(SR), str(P / "audio/mix.wav")], input=np.stack([mix + side, mix - side], 1).astype(np.float32).tobytes(), check=True)
