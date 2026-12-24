#!/usr/bin/env python3
"""Riya Ka Reply, Part 2 (2D): voice timing -> timeline.json, voices + SFX + music -> audio/mix.wav.
Then:  REEL_DIR=. node ../12_riya_ka_reply_2d/render.js [seconds ...]"""
import json, subprocess
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parent; A1 = P.parent / "11_riya_ka_reply/audio"; SR, FPS = 48000, 30
N_, ND = 1.10, .94   # narrator speed, narrator pitch (a little darker)
def n(i): return P / f"audio/n{i}_narr.mp3"
AA, RI = P / "audio/p3_aarav.mp3", P / "audio/p6_riya.mp3"
# key: file, in, out (None = whole), gap before, captions [(share, text)]
V = {
 "n1": (n(1), 0, None, .15, [(.42, "Shaadi ke din"), (.58, "sirf MAA ne dekha...")]),
 "n2": (n(2), 0, None, .20, [(.5, "dulhan ke gaal ka TIL"), (.5, "GALAT gaal pe tha")]),
 "n3": (n(3), 0, None, .45, [(.24, "Pichli raat"), (.40, "sheeshe pe haath padte hi"), (.36, "light wapas aa gayi")]),
 "n4": (n(4), 0, None, .15, [(1, "Riya peeche hat gayi")]),
 "n5": (n(5), 0, None, .30, [(.5, "Par uska REFLECTION..."), (.5, "wahin khada raha")]),
 "n6": (n(6), 0, None, .55, [(.36, "Usne dheere se haath uthaya"), (.32, "usmein mitti mein sani"), (.32, "ek SASTI si angoothi thi")]),
 "n7": (n(7), 0, None, .25, [(.32, "Wahi angoothi"), (.68, "jo Aarav us raat laya tha")]),
 "n8": (n(8), 0, None, .10, [(1, "Jo Riya ne kabhi dekhi hi NAHI")]),
 "n9": (n(9), 0, None, .30, [(1, "Tabhi phone baja")]),
 "a1": (AA, 0, 1.96, .75, [(1, '"Maine tumhe MAAF kar diya tha, Riya...')]),
 "a2": (AA, 2.55, 5.10, .40, [(.42, "bas ek baar..."), (.58, 'MUD KAR dekh leti"')]),
 "n10": (n(10), 0, None, .60, [(.5, "Riya ne pehli baar"), (.5, "MUD KAR dekha")]),
 "n11": (n(11), 0, None, .35, [(.58, "Farsh pe GEELE pairon ke nishaan the"), (.42, "jo ANDAR aaye the")]),
 "n12": (n(12), 0, None, .30, [(1, "Bahar koi nahi gaya")]),
 "n13": (n(13), 0, None, .70, [(.30, "Aur tabhi..."), (.70, "sheeshe se ek HAATH nikla!")]),
 "n14": (n(14), 0, None, 1.35, [(.42, "Subah baaraat aayi"), (.58, "dulhan muskurayi, phere liye")]),
 "n15": (n(15), 0, None, .35, [(.40, "Par ASLI Riya..."), (.60, "aaj bhi us sheeshe ke ANDAR hai")]),
 "r1": (RI, 0, 1.82, .20, [(1, '"Maa! Main yahan hoon!')]),
 "r2": (RI, 2.17, 3.98, .20, [(1, 'Maa, wo main NAHI hoon!"')]),
 "n16": (n(16), 0, None, .60, [(.22, "Aur har raat"), (.38, "2 baj ke 7 minute pe"), (.40, "ek hi MESSAGE aata hai")]),
 "g1": (A1 / "v1.mp3", 8.85, 10.70, .55, [(1, '"Bahut khoobsurat lag rahi ho"')]),
 "n17": (n(17), 0, None, .75, [(.62, "Riya ko SAZA milni chahiye thi"), (.38, "ya MAAFI?")]),
 "n18": (n(18), 0, None, .10, [(1, "Comment mein batao")]),
 "n19": (n(19), 0, None, .25, [(.6, "Aisi hi dark kahaniyon ke liye"), (.4, "FOLLOW kar lo")]),
}
def dec(f, *af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), *(["-af", ",".join(af)] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
def edge(x, a=.01, b=.03): i, j = int(a * SR), int(b * SR); x = x.copy(); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def lvl(x): return x * .13 / np.sqrt((x[np.abs(x) > .01] ** 2).mean())
X, T, t = {}, {}, 0.
for k, (f, a, b, gap, _) in V.items():
    cut = [f"atrim={a}:{b}", "asetpts=PTS-STARTPTS"] if b else []
    pitch = [f"aresample={SR}", f"asetrate={int(SR * ND)}", f"aresample={SR}", f"atempo={N_ / ND:.4f}"] if k[0] == "n" else [f"aresample={SR}", "asetrate=43200", f"aresample={SR}", "atempo=1.05"] if k[0] == "g" else []
    X[k] = edge(lvl(dec(f, *cut, *pitch))); t += gap; T[k] = (round(t, 3), round(t + len(X[k]) / SR, 3)); t = T[k][1]
END = t + 1.0
s, e = lambda k: T[k][0], lambda k: T[k][1]
SHOTS = [("bride", 0), ("back", e("n2") + .2), ("stays", s("n5") - .15), ("ring", s("n6") - .2), ("rainring", s("n7") - .1), ("mudbox", s("n8") - .08),
 ("msg", s("n9") - .12), ("ghost", s("a2") - .2), ("turn", s("n10") - .25), ("prints", s("n11") - .2), ("grab", s("n13") - .3), ("wedding", s("n14") - .2),
 ("inside", s("n15") - .15), ("night", s("n16") - .3), ("vote", s("n17") - .3)]
ENDS = [x[1] for x in SHOTS[1:]] + [END]; D = dict(SHOTS); GRAB = s("n13") + .30 * (e("n13") - s("n13")) + .25; PULL = e("n13") + .75
N = int(END * FPS); mouth = np.zeros(N)
for k in ("a1", "a2", "r1", "r2"):
    x = X[k]; h = SR // FPS; q = np.array([np.sqrt((x[j * h:(j + 1) * h] ** 2).mean()) for j in range(len(x) // h)]); q = np.clip(q / np.percentile(q, 92), 0, 1); i = int(s(k) * FPS); mouth[i:i + len(q)] = q[:N - i]
cap = []
for k, v in V.items():
    a, d = s(k), e(k) - s(k)
    for sh, tx in v[4]: cap.append([round(a, 3), round(a + d * sh, 3), tx.upper()]); a += d * sh
json.dump({"name": "Riya_Ka_Reply_Part2_2D", "end": END, "fps": FPS, "T": T, "shots": SHOTS, "ends": ENDS, "grab": GRAB, "pull": PULL, "cap": cap, "mouth": [round(float(m), 2) for m in mouth]}, open(P / "timeline.json", "w"))
print(f"{END:.1f}s", {a: round(b, 1) for a, b in SHOTS})

M = int(END * SR); vo, fx = np.zeros(M), np.zeros(M); r = np.random.default_rng(3); tt = np.arange(M) / SR
def add(buf, x, at, g=1.): i = max(0, int(at * SR)); x = x[:M - i]; buf[i:i + len(x)] += x * g
def tone(fr, d, dk=0): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * fr * q) * (np.exp(-q * dk) if dk else 1)
def boom(d=1.6): q = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (36 * q + 9 * (1 - np.exp(-q * 9)))) * np.exp(-q * 3)
def buzz(d): return edge((tone(155, d) + .5 * tone(310, d) + .3 * tone(465, d)) * (.75 + .25 * np.sign(tone(24, d))))
def riser(d): m = int(d * SR); return edge(np.convolve(r.normal(0, 1, m), np.ones(12) / 12, "same") * np.linspace(0, 1, m) ** 3)
click = r.normal(0, 1, 900) * np.exp(-np.arange(900) / 130)
for k, x in X.items():
    add(vo, x, s(k), .9 if k[0] == "g" else 1)
    if k[0] in "ag":
        for d, g in ((.11, .30), (.23, .20), (.41, .13), (.66, .07)): add(vo, x, s(k) + d, g)
    if k[0] == "r":                                            # behind glass: thin slap echo
        for d, g in ((.05, .3), (.13, .22), (.27, .12)): add(vo, x, s(k) + d, g)
def shehnai(notes, bend=0.):                                   # nasal reed, slightly out of tune = uneasy wedding
    out = []
    for f, d in notes:
        q = np.arange(int(d * SR)) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * 5.6 * q) * np.clip(q * 4, 0, 1) - bend * q / d)) / SR
        out.append(edge(sum(np.sin(ph * h) * a for h, a in ((1, .5), (2, .8), (3, 1), (4, .7), (5, .45), (6, .25))), .04, .06))
    x = np.concatenate(out); y = x.copy()
    for d, g in ((.09, .4), (.19, .3), (.33, .2)): i = int(d * SR); y[i:] += x[:-i] * g
    return y / np.abs(y).max()
Sa = 466.; tune = [(Sa, .5), (Sa * 16 / 15, .3), (Sa * 5 / 4, .7), (Sa * 16 / 15, .3), (Sa, .6), (Sa * 15 / 16, .4), (Sa, 1.2)]
add(fx, shehnai(tune), .05, .07); add(fx, shehnai(tune, .03), D["wedding"] + .05, .10)
for a, b in ((0, D["back"]), (D["wedding"], D["inside"])):      # soft dhol
    for i, q in enumerate(np.arange(a + .1, b - .15, .30)): add(fx, tone(95 if i % 4 in (0, 3) else 190, .2, 22), q, .16 if i % 4 == 0 else .08)
m = s("n2") + .5 * (e("n2") - s("n2")); add(fx, boom(), m, .5); add(fx, click, m, .3)
L = s("n3") + .64 * (e("n3") - s("n3")); add(fx, click, L, .5); add(fx, edge(tone(100, .3) + .5 * tone(200, .3)), L, .07)
add(fx, boom(1.8), s("n5") + .5 * (e("n5") - s("n5")), .6)
rn = dec(A1 / "sfx_rain.mp3"); rn /= np.abs(rn).max(); d = D["msg"] - D["rainring"]; bed = rn[int(12 * SR):int((12 + d) * SR)]
if len(bed) < d * SR * .9: bed = np.resize(rn, int(d * SR))
bed = bed / np.sqrt((bed ** 2).mean()) * .024; add(fx, edge(bed, .15, .25), D["rainring"])
add(fx, buzz(.45), s("n9"), .09); add(fx, buzz(.45), s("n9") + .6, .09); add(fx, tone(1175, .5, 9) + .6 * tone(1760, .5, 12), e("n9") + .2, .11)
q0 = D["prints"] + .15
for i in range(8):                                             # wet steps
    st = np.convolve(r.normal(0, 1, 5200), np.ones(30) / 30, "same") * np.exp(-np.arange(5200) / 1100); add(fx, st, q0 + i * .36, .5 + .05 * i); add(fx, tone(75, .16, 26), q0 + i * .36, .22)
gl = dec(A1 / "sfx_glass.mp3"); gl /= np.abs(gl).max(); pk = int(np.argmax(np.abs(gl)))
add(fx, riser(1.0), GRAB - 1.0, .22); add(fx, boom(1.8), GRAB, .8); add(fx, click, GRAB, .6); add(fx, edge(gl[max(0, pk - 1200):pk + int(1.4 * SR)], .005, .4), GRAB, .5)
w = riser(.7); add(fx, w, PULL - .7, .3); add(fx, boom(), PULL, .6)
for k in ("r1", "r2"):                                         # fists on the glass
    for d in (.05, .55, 1.05, 1.5): add(fx, tone(110, .2, 20) + .4 * tone(260, .2, 30), s(k) + d, .28)
add(fx, tone(1175, .5, 9) + .6 * tone(1760, .5, 12), s("g1") - .2, .12); add(fx, buzz(.4), s("g1") - .2, .07); add(fx, boom(), s("g1") + 1.9, .35)
for q in np.arange(D["night"], s("n16") + 3, .5): add(fx, tone(2100, .03, 90), q, .06)   # clock
for q in np.arange(D["stays"], GRAB - .8, .95):
    if not D["rainring"] < q < D["msg"]: add(fx, tone(52, .22, 16), q, .26); add(fx, tone(48, .22, 18), q + .2, .17)
mu = dec(A1 / "music.mp3"); c = 2 * SR                         # music is shorter than the reel: loop it with a crossfade
mu = mu[int(1.5 * SR):-int(1.5 * SR)]
while len(mu) < M: y = mu.copy(); z = y[:c] * np.linspace(0, 1, c) + mu[-c:] * np.linspace(1, 0, c); mu = np.concatenate([mu[:-c], z, y[c:]])
mu = mu[:M]; mu = mu * .055 / np.sqrt((mu ** 2).mean()); w = int(.12 * SR); mu *= 1 - .45 * np.clip(np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, "same")) / .08, 0, 1)
def dip(a, b, g=0., f=.05): return np.interp(tt, [a - f, a, b, b + .5], [1, g, g, 1])
mu *= dip(0.1, D["back"], .35) * dip(e("n12"), GRAB - .02) * dip(PULL + .1, D["wedding"]) * dip(D["wedding"], D["inside"], .3) * dip(s("g1") - .4, e("g1"), .3)
mix = (vo + fx + mu) * np.interp(tt, [END - .9, END], [1, 0]); mix = np.tanh(mix / mix.std() * .11 * 1.25); side = np.roll(mu, 700) * .175
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), str(P / "audio/mix.wav")], input=np.stack([mix + side, mix - side], 1).astype(np.float32).tobytes(), check=True)
