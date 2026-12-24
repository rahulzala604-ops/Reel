"""python3 soundtrack.py N -> timing_N.json and audio/mix_N.wav for lesson N; with --wide timing_wN.json and audio/mix_wN.wav for part N of the long 16:9 video (0 = opening)."""
import base64, itertools, json, re, sys, numpy as np, soundfile as sf
from lessons import PARTS, ep, lines, wide_lines
n = int(sys.argv[1]); SR = 48000; WIDE = "--wide" in sys.argv; E = ep(n); TH = E.get("think", 0); STUB = "--stub" in sys.argv; TAG = f"w{n}" if WIDE else str(n); LINES = wide_lines(n) if WIDE else [(k, s, f"{n * 100 + i:02d}") for i, (k, s) in enumerate(lines(n))]
words = {} if STUB else json.load(open("audio/en/words.json"))
def chunks(s, m=26):
    """One sentence never shares a caption with the next; long ones split evenly (at commas if possible), no single-word leftovers."""
    out = []
    for q in re.findall(r"[^.?!]+[.?!]", s):
        w = q.split()
        for n in range(1, len(w) + 1):
            best = None
            for c in itertools.combinations(range(1, len(w)), n - 1):
                p = [" ".join(w[i:j]) for i, j in zip((0,) + c, c + (len(w),))]
                if max(map(len, p)) <= m: k = sum((len(x) - len(q) / n) ** 2 - 60 * x.endswith(",") for x in p); best = min(best or (1e9,), (k, p))
            if best: out += best[1]; break
    return [re.sub(r"[.,]$", "", c) for c in out]
t = .25; T = []; V = []; Q = []
for i, (k, s, wav) in enumerate(LINES):
    if STUB: x = np.zeros(int(len(s) / 15.5 * SR)); d = len(x) / SR; a = 0
    else:
        x, r = sf.read(f"audio/en/{wav}.wav"); x = x if x.ndim == 1 else x[:, 0]; assert r == SR
        x = x * (.6 / np.abs(x).max()); z = np.where(np.abs(x) > .02)[0]; a = max(0, z[0] - 1500); x = x[a:z[-1] + 5000]; x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .11
        m = min(900, len(x)); x[:m] *= np.linspace(0, 1, m); x[-m:] *= np.linspace(1, 0, m); d = len(x) / SR
    if k[0] == "s": q = E["steps"][i - 1]; t += .35; Q.append(dict(a=round(t, 3), key=q["key"], t=q["t"], pts=q["pts"], tip=q["tip"])); t += .35 + TH
    if k == "outro": t += .4
    c = chunks(s); W = [w[1] for w in words.get(f"w{n}:{k}" if WIDE and k == "outro" else f"{n}:{k}", [])]; tot = sum(len(q) + 2 for q in c); cu = []; wi = 0; ch = 0
    for q in c:
        cu.append(round(t + ((max(0, W[wi] - a / SR) if wi else 0) if len(W) == len(s.split()) else ch / tot * d), 3)); wi += len(q.split()); ch += len(q) + 2
    T.append(dict(key=k, start=round(t, 3), end=round(t + d, 3), cap=c, cues=cu)); V.append((t, x));
    if k[0] == "s": m = max(1, len(Q[-1]["pts"])); Q[-1].update(s=round(t, 3), e=round(t + d, 3), at=[round(t + d * (.12 + .74 * j / m), 3) for j in range(m)])
    t += d + (.55 if k[0] == "s" else .5)
dur = round(t + (9 if WIDE and n == 12 else 1.6 if WIDE and not n else 2.6), 2); json.dump(dict(duration=dur, **(dict(wide=1, part=n, parts=PARTS) if WIDE else {}), think=TH, icons={x: "data:image/png;base64," + base64.b64encode(open(f"../17_uk_road_signs/signs/{x}.png", "rb").read()).decode() for x in ("545", "601.1")}, topic=E["topic"], title=E["title"], sub=E["sub"], kind="POINT" if WIDE and E["kind"] == "PART" else E["kind"], first=E.get("first", 1), total=14 if E["kind"] == "TELL ME" else len(Q), note="Source: DVSA guidance, gov.uk © Crown copyright · Open Government Licence v3.0", lines=T, steps=Q), open(f"build/stub{TAG}.json" if STUB else f"timing_{TAG}.json", "w"))
if STUB: print(n, dur); sys.exit()
N = int(dur * SR) + SR; voice, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(3)
def put(b, t, x, g=1.0):
    i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
for s, x in V: put(voice, s, x)
tt = lambda d: np.arange(int(d * SR)) / SR
def bell(f, d=.9): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * a * np.exp(-q * k) for m, a, k in ((1, 1, 5), (2.76, .35, 9), (5.4, .12, 16)))
def tick(f): q = tt(.06); return np.sin(2 * np.pi * f * q) * np.exp(-q * 90)
def whoosh(d=.6): q = tt(d); return np.convolve(rng.normal(0, 1, len(q)), np.ones(24) / 24, "same") * np.sin(np.pi * q / d) ** 2
for q in Q:
    put(fx, q["a"] - .4, whoosh(), .22); [put(fx, q["a"] + z, tick(1250 if z % 1 == 0 else 950), .10) for z in np.arange(.5, TH, .5)]
    [put(fx, u, bell(f, .5), .05) for u, f in zip(q["at"], (784, 988, 1175))]
[put(fx, T[-1]["start"] - .2 + i * .07, tick(700 + 90 * i), .08) for i in range(len(Q))]
bpm = 112; b = 60 / bpm; prog = [(262, 330, 392), (196, 247, 294), (220, 262, 330), (175, 220, 262)]
for i in range(int(dur / b) + 1):
    c = prog[(i // 4) % 4]
    for j, m in enumerate((c[0] * 2, c[2] * 2, c[1] * 2)[: 2 + i % 2]): q = tt(.5); put(mus, i * b + j * b / 2, np.sin(2 * np.pi * m * q) * np.exp(-q * 9) + .25 * np.sin(8 * np.pi * m * q) * np.exp(-q * 30), .5)
    if i % 2 == 0: q = tt(.8); put(mus, i * b, np.sin(np.pi * c[0] * q) * np.exp(-q * 3.5) * np.minimum(1, q * 200), .7)
    q = tt(.05); put(mus, i * b + b / 2, np.diff(rng.normal(0, 1, len(q) + 1)) * np.exp(-q * 110), .10)
env = np.convolve(np.abs(voice), np.ones(9600) / 9600, "same"); duck = 1 - .55 * np.clip(env / .03, 0, 1)
mix = (voice + fx + mus * .065 * duck)[:int(dur * SR)]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); st = np.stack([mix, mix], 1); sf.write(f"audio/mix_{TAG}.wav", st / max(1, np.abs(st).max() / .95), SR); print(n, dur, [l["cap"] for l in T][:3])
