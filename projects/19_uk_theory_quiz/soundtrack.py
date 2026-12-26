"""python3 soundtrack.py N -> timing_N.json and audio/mix_N.wav for episode N; with --wide timing_wN.json and audio/mix_wN.wav for the long 16:9 video (../21_uk_theory_long)."""
import base64, itertools, json, os, re, sys, numpy as np, soundfile as sf
import episodes; from episodes import EP, lines
SIGN = lambda x: next(p for d in ("17_uk_road_signs", "22_uk_road_signs_2") for p in [f"../{d}/signs/{x}.png"] if os.path.exists(p))
def AR(x): b = open(SIGN(x), "rb").read(24); return int.from_bytes(b[16:20], "big") / int.from_bytes(b[20:24], "big")  # width / height
ICONS = getattr(episodes, "ICONS", ("545", "601.1"))  # sign pictures the scenes use
n = int(sys.argv[1]); SR = 48000; GUESS = 3.5; E = EP.get(n); words = json.load(open("audio/en/words.json"))
L21 = "../21_uk_theory_long/"; LONG = json.load(open(L21 + "build/parts.json")).get(f"19:{n}", {}) if "--wide" in sys.argv else None
if LONG is not None and not n: # part 0 of the long video: the opening, with worlds of six questions behind it
    sys.path.append(L21); from parts import NOTE, OPEN, OPEN_SCENES, P; E = dict(topic="ALL TOPICS", title="THEORY TEST", sub="168 questions with answers", signs=[EP[a]["signs"][b] for a, b in OPEN_SCENES])
    OPENING = [(k, s, f"{L21}audio/en/{i:02d}.wav") for i, (k, s) in enumerate(OPEN)]; LONG = dict(open=1, part=0, parts=[x[2] for x in P], note=NOTE, outro=OPENING[-1][1], wav=OPENING[-1][2])
TAG = str(n) if LONG is None else f"w{n}"; WL = json.load(open(L21 + "audio/en/words.json")) if LONG is not None else {}
def chunks(s, m=26):
    """One sentence never shares a caption with the next; long ones split evenly (at commas if possible), no single-word leftovers."""
    out = []
    for q in re.findall(r"[^.?!]+[.?!]", s):
        w = q.strip().split(" ")  # not split(): letters of DVLA are glued with no-break spaces
        for n in range(1, len(w) + 1):
            best = None
            for c in itertools.combinations(range(1, len(w)), n - 1):
                p = [" ".join(w[i:j]) for i, j in zip((0,) + c, c + (len(w),))]
                if max(map(len, p)) <= m: k = sum((len(x) - len(q) / n) ** 2 - 60 * x.endswith(",") for x in p); best = min(best or (1e9,), (k, p))
            if best: out += best[1]; break
    return [re.sub(r"[.,]$", "", c) for c in out]
LET = r"\b[A-Z](?:[ \u00a0][A-Z])+\b"; GLUE = lambda q: re.sub(LET, lambda m: m[0].replace(" ", "\u00a0"), q); SHOW = lambda q: re.sub(LET, lambda m: m[0].replace("\u00a0", "").replace(" ", ""), q).replace("sorn", "SORN")  # said letter by letter, shown as one word
t = .25; T = []; V = []; Q = []
SRC = [(k, s, f"audio/en/{n * 100 + i:02d}.wav") for i, (k, s) in enumerate(lines(n))] if n else OPENING
if LONG: SRC[-1] = ("outro", LONG["outro"], LONG["wav"])
if LONG: SRC = [(k, s.replace("One hundred and sixty eight", "168").replace("forty three out of fifty", "43 out of 50"), w) for k, s, w in SRC]  # captions show figures
for i, (k, s, wav) in enumerate(SRC):
    x, r = sf.read(wav); x = x if x.ndim == 1 else x[:, 0]; assert r == SR
    x = x * (.6 / np.abs(x).max()); z = np.where(np.abs(x) > .02)[0]; a = max(0, z[0] - 1500); x = x[a:z[-1] + 5000]; x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .11
    m = min(900, len(x)); x[:m] *= np.linspace(0, 1, m); x[-m:] *= np.linspace(1, 0, m); d = len(x) / SR
    if k[0] == "s" and n: q = E["signs"][i - 1]; t += .35; Q.append(dict(a=round(t, 3), **{k: q[k] for k in ("key", "q", "opts", "ok")})); t += GUESS + .25
    if k == "outro": t += .4
    c = chunks(GLUE(s)); W = [w[1] for w in (WL[str(int(wav[-7:-4].lstrip("/")))] if wav.startswith("..") else words[f"{n}:{k}"])]; tot = sum(len(q) + 2 for q in c); cu = []; wi = 0; ch = 0
    for q in c:
        cu.append(round(t + ((max(0, W[wi] - a / SR) if wi else 0) if len(W) == len(s.split()) else ch / tot * d), 3)); wi += len(q.split()); ch += len(q) + 2
    T.append(dict(key=k, start=round(t, 3), end=round(t + d, 3), cap=[SHOW(q) for q in c], cues=cu)); V.append((t, x)); t += d + (.55 if k[0] == "s" else .5)
dur = round(t + (2.2 if n else .9), 2)
if not n: Q = [dict(a=round(.6 + i * dur / 6, 3), **{k: q[k] for k in ("key", "q", "opts", "ok")}) for i, q in enumerate(E["signs"])]
if LONG and LONG["part"] == len(LONG["parts"]): dur = round(dur + 6.5, 2)
json.dump({**dict(duration=dur, guess=GUESS, icons={x: "data:image/png;base64," + base64.b64encode(open(SIGN(x), "rb").read()).decode() for x in ICONS}, ar={x: AR(x) for x in ICONS}, topic=E["topic"], tips=[q.get("tip") for q in E["signs"]], title=E["title"], sub=E["sub"], note="Rules: Highway Code, gov.uk © Crown copyright · Open Government Licence v3.0", lines=T, signs=Q), **(dict(wide=1, **{x: v for x, v in LONG.items() if x not in ("outro", "wav")}) if LONG else {})}, open(f"timing_{TAG}.json", "w"))
N = int(dur * SR) + SR; voice, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(3)
def put(b, t, x, g=1.0):
    i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
for s, x in V: put(voice, s, x)
tt = lambda d: np.arange(int(d * SR)) / SR
def bell(f, d=.9): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * a * np.exp(-q * k) for m, a, k in ((1, 1, 5), (2.76, .35, 9), (5.4, .12, 16)))
def tick(f): q = tt(.06); return np.sin(2 * np.pi * f * q) * np.exp(-q * 90)
def whoosh(d=.6): q = tt(d); return np.convolve(rng.normal(0, 1, len(q)), np.ones(24) / 24, "same") * np.sin(np.pi * q / d) ** 2
for q in Q:
    put(fx, q["a"] - .75, whoosh(), .3)
    if not n: continue
    [put(fx, q["a"] + s, tick(1250 if s % 1 == 0 else 950), .11) for s in np.arange(.5, GUESS, .5)]
    [put(fx, q["a"] + GUESS + i * .07, bell(f), .075) for i, f in enumerate((784, 1047, 1319))]
[put(fx, T[-1]["start"] - .2 + i * .07, tick(700 + 90 * i), .08) for i in range(8)]
bpm = 112; b = 60 / bpm; prog = [(262, 330, 392), (196, 247, 294), (220, 262, 330), (175, 220, 262)]
for i in range(int(dur / b) + 1):
    c = prog[(i // 4) % 4]
    for j, m in enumerate((c[0] * 2, c[2] * 2, c[1] * 2)[: 2 + i % 2]): q = tt(.5); put(mus, i * b + j * b / 2, np.sin(2 * np.pi * m * q) * np.exp(-q * 9) + .25 * np.sin(8 * np.pi * m * q) * np.exp(-q * 30), .5)
    if i % 2 == 0: q = tt(.8); put(mus, i * b, np.sin(np.pi * c[0] * q) * np.exp(-q * 3.5) * np.minimum(1, q * 200), .7)
    q = tt(.05); put(mus, i * b + b / 2, np.diff(rng.normal(0, 1, len(q) + 1)) * np.exp(-q * 110), .10)
env = np.convolve(np.abs(voice), np.ones(9600) / 9600, "same"); duck = 1 - .55 * np.clip(env / .03, 0, 1)
mix = (voice + fx + mus * .065 * duck)[:int(dur * SR)]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); st = np.stack([mix, mix], 1); sf.write(f"audio/mix_{TAG}.wav", st / max(1, np.abs(st).max() / .95), SR); print(n, dur, [l["cap"] for l in T][:3])
