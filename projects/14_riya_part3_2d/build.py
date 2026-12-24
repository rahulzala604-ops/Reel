#!/usr/bin/env python3
"""Riya Ka Reply, Part 3 (2D): voice timing -> timeline.json, voices + SFX + music -> audio/mix.wav.
Then:  REEL_DIR=. node ../12_riya_ka_reply_2d/render.js [seconds ...]"""
import json, subprocess
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parent; A1 = P.parent / "11_riya_ka_reply/audio"; SR, FPS = 48000, 30
N_, ND = 1.10, .94   # narrator speed, narrator pitch (a little darker)
def n(i): return P / f"audio/n{i}_narr.mp3"
def f(k): return P / f"audio/{k}_narr.mp3"
AA = P.parent / "13_riya_part2_2d/audio/p3_aarav.mp3"
# key: file, in, out (None = whole), gap before, captions [(share, text)]
V = {
 "n1": (n(1), 0, None, .15, [(.38, "Shaadi ke agle din"), (.62, "dulhan ne ghar ke saare SHEESHE tudwa diye")]),
 "n2": (n(2), 0, None, .25, [(.4, "Par Maa ne..."), (.6, "ek sheesha CHHUPA liya")]),
 "n3": (n(3), 0, None, .35, [(.55, "Raat 2 baj ke 7 minute pe"), (.45, "us sheeshe pe BHAAP jam gayi")]),
 "n4": (n(4), 0, None, .20, [(1, "Aur kisi ne ANDAR se likha")]),
 "m1": (f("m1"), 0, None, 1.0, [(1, '"Riya? Beta, tu andar hai?"')]),
 "n5": (n(5), 0, None, .35, [(.46, "Yeh ASLI Riya thi"), (.54, "iska til SAHI gaal pe tha")]),
 "n6": (n(6), 0, None, .45, [(1, "Tabhi peeche se awaaz aayi")]),
 "b1": (f("b1"), 0, None, .55, [(1, '"Maa... aap KISSE baat kar rahi ho?"')]),
 "m2": (f("m2"), 0, None, .35, [(.62, '"Tu meri beti NAHI hai!'), (.38, 'KAUN hai tu?"')]),
 "b2": (f("b2"), 0, None, .55, [(.60, '"Main Riya ka GHAMAND hoon, Maa'), (.40, 'usi ne mujhe paala hai"')]),
 "n7": (n(7), 0, None, .60, [(.35, "Sheeshe ke andar"), (.65, "Riya ne Aarav ki SASTI angoothi uthayi")]),
 "n8": (n(8), 0, None, .15, [(1, "aur pehli baar PEHEN li")]),
 "n9": (n(9), 0, None, .35, [(1, "Phir kaanpte haathon se likha")]),
 "a1": (AA, 0, 1.96, 2.3, [(1, '"Maine tumhe MAAF kar diya tha, Riya..."')]),
 "n10": (n(10), 0, None, .65, [(.45, "Sheesha TOOT gaya"), (.55, "aur uske saath WO bhi")]),
 "n11": (n(11), 0, None, .60, [(1, "Riya WAPAS aa gayi")]),
 "n12": (n(12), 0, None, 1.15, [(.45, "Ab uske haath mein heera nahi"), (.55, "wahi SASTI angoothi thi")]),
 "n13": (n(13), 0, None, .55, [(1, "Par us raat... phone PHIR baja")]),
 "n14": (n(14), 0, None, .15, [(1, "Aarav ka AAKHRI message tha")]),
 "n15": (n(15), 0, None, .60, [(.38, '"Is baar...'), (.62, 'MUD KAR mat dekhna"')]),
 "n16": (n(16), 0, None, 1.5, [(1, "Kya Riya ko mud kar dekhna chahiye?")]),
 "n17": (n(17), 0, None, .12, [(.55, "HAAN ya NAHI?"), (.45, "Comment karo")]),
 "n18": (n(18), 0, None, .15, [(.5, "Aur agli kahani ke liye"), (.5, "FOLLOW kar lo")]),
}
def dec(f, *af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), *(["-af", ",".join(af)] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def edge(x, a=.01, b=.03): i, j = int(a * SR), int(b * SR); x = x.copy(); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def lvl(x): return x * .13 / np.sqrt((x[np.abs(x) > .01] ** 2).mean())
X, T, t = {}, {}, 0.
for k, (f, a, b, gap, _) in V.items():
    cut = [f"atrim={a}:{b}", "asetpts=PTS-STARTPTS"] if b else []
    pitch = [f"aresample={SR}", f"asetrate={int(SR * ND)}", f"aresample={SR}", f"atempo={N_ / ND:.4f}"] if k[0] == "n" else [f"aresample={SR}", "asetrate=44600", f"aresample={SR}", "atempo=1.13"] if k[0] == "m" else [f"aresample={SR}", "atempo=1.06"] if k[0] == "b" else []
    X[k] = edge(lvl(dec(f, *cut, *pitch))); t += gap; T[k] = (round(t, 3), round(t + len(X[k]) / SR, 3)); t = T[k][1]
END = t + 1.0
s, e = lambda k: T[k][0], lambda k: T[k][1]
SHOTS = [("smash", 0), ("hide", s("n2") - .12), ("fog", s("n3") - .15), ("ask", s("m1") - .15), ("real", s("n5") - .12), ("behind", s("n6") - .15), ("face", s("m2") - .12),
 ("ego", s("b2") - .15), ("wear", s("n7") - .3), ("sorry", s("n9") - .12), ("forgive", s("a1") - .5), ("shatter", s("n10") - .3), ("hug", s("n11") - .3), ("photo", s("n12") - .25), ("last", s("n13") - .25), ("ask2", s("n16") - .35)]
ENDS = [x[1] for x in SHOTS[1:]] + [END]; D = dict(SHOTS); WRITE = s("n4") + .5; SORRY = s("n9") + .75; BREAK = s("n10") + .28 * (e("n10") - s("n10"))
N = int(END * FPS); mouth = np.zeros(N)
for k in ("a1", "m1", "b1", "m2", "b2"):
    x = X[k]; h = SR // FPS; q = np.array([np.sqrt((x[j * h:(j + 1) * h] ** 2).mean()) for j in range(len(x) // h)]); q = np.clip(q / np.percentile(q, 92), 0, 1); i = int(s(k) * FPS); mouth[i:i + len(q)] = q[:N - i]
cap = []
for k, v in V.items():
    a, d = s(k), e(k) - s(k)
    for sh, tx in v[4]: cap.append([round(a, 3), round(a + d * sh, 3), tx.upper()]); a += d * sh
json.dump({"name": "Riya_Ka_Reply_Part3_2D", "end": END, "fps": FPS, "T": T, "shots": SHOTS, "ends": ENDS, "write": WRITE, "sorry": SORRY, "brk": BREAK, "cap": cap, "mouth": [round(float(m), 2) for m in mouth]}, open(P / "timeline.json", "w"))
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
    if k[0] == "a":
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
add(fx, shehnai(tune, .05), .05, .06)
gl = dec(A1 / "sfx_glass.mp3"); gl /= np.abs(gl).max(); pk = int(np.argmax(np.abs(gl)))
def smash(at, g, d=1.2): add(fx, edge(gl[max(0, pk - 1200):pk + int(d * SR)], .005, .4), at, g); add(fx, click, at, g)
for i, q in enumerate((.5, 1.35, 2.2, 3.05)): smash(q, .34, .8); add(fx, boom(.7), q, .3)
def squeak(at, d): m = int(d * SR); q = np.arange(m) / SR; add(fx, edge(np.sin(2 * np.pi * np.cumsum(900 + 260 * np.sin(2 * np.pi * 3.1 * q) + 120 * np.sin(2 * np.pi * 7.3 * q)) / SR) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 2.2 * q))) + r.normal(0, .5, m) * .5), at, .035)
squeak(WRITE, 1.7); squeak(SORRY, 1.8)
add(fx, boom(1.8), WRITE + 1.75, .45); add(fx, riser(.9), s("b1") - 1.0, .2); add(fx, boom(1.8), s("b1") - .1, .75); add(fx, boom(), s("b2") - .1, .6); add(fx, boom(), s("b2") + .5 * (e("b2") - s("b2")), .4)
add(fx, tone(1568, 1.6, 3) + .7 * tone(2093, 1.6, 3) + .5 * tone(2637, 1.6, 3), s("n8") + .5, .05)                 # ring shimmer
for i, q in enumerate((392, 494, 587, 784)): add(fx, edge(tone(q, 3.2, .7), .3, .5), D["forgive"] + .12 * i, .03)  # warm chord
add(fx, riser(1.1), BREAK - 1.1, .28); smash(BREAK, .8, 1.8); add(fx, boom(1.8), BREAK, .8)
for i, q in enumerate((392, 494, 587, 740)): add(fx, edge(tone(q, 3.5, .6), .3, .5), D["hug"] + .1 + .12 * i, .035)
ph = s("n13") + .55 * (e("n13") - s("n13"))
for q in (ph, ph + .6): add(fx, buzz(.45), q, .09)
add(fx, tone(1175, .5, 9) + .6 * tone(1760, .5, 12), s("n15") - .4, .12); add(fx, boom(1.8), e("n15") + .35, .85); add(fx, riser(.7), e("n15") - .35, .2)
for q in np.arange(D["fog"], WRITE, .5): add(fx, tone(2100, .03, 90), q, .06)
for q in np.concatenate([np.arange(D["ask"], D["wear"], .95), np.arange(D["last"], e("n15"), .95)]): add(fx, tone(52, .22, 16), q, .26); add(fx, tone(48, .22, 18), q + .2, .17)
mu = dec(A1 / "music.mp3"); c = 2 * SR                         # music is shorter than the reel: loop it with a crossfade
mu = mu[int(1.5 * SR):-int(1.5 * SR)]
while len(mu) < M: y = mu.copy(); z = y[:c] * np.linspace(0, 1, c) + mu[-c:] * np.linspace(1, 0, c); mu = np.concatenate([mu[:-c], z, y[c:]])
mu = mu[:M]; mu = mu * .055 / np.sqrt((mu ** 2).mean()); w = int(.12 * SR); mu *= 1 - .45 * np.clip(np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, "same")) / .08, 0, 1)
def dip(a, b, g=0., f=.05): return np.interp(tt, [a - f, a, b, b + .5], [1, g, g, 1])
mu *= dip(0.1, D["hide"], .5) * dip(s("b1") - .6, s("b1") - .1) * dip(D["forgive"], BREAK - 1.1, .3) * dip(BREAK + .9, D["photo"], .15) * dip(ph - .1, s("n15"), .35) * dip(e("n15"), e("n15") + .32)
mix = (vo + fx + mu) * np.interp(tt, [END - .9, END], [1, 0]); mix = np.tanh(mix / mix.std() * .11 * 1.25); side = np.roll(mu, 700) * .175
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), str(P / "audio/mix.wav")], input=np.stack([mix + side, mix - side], 1).astype(np.float32).tobytes(), check=True)
