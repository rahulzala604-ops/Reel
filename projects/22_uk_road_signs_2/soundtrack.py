"""python3 soundtrack.py N [N...] -> timing_N.json and audio/mix_N.wav for each episode. Lines that are not recorded yet get a silent stand-in, so the pictures can be tested. --fast: only the timing file, no sound.
--wide: timing_wN.json and audio/mix_wN.wav for the long 16:9 video (../25_uk_road_signs_long); N = 0 is its opening."""
import base64, difflib, io, itertools, json, os, re, sys, numpy as np, soundfile as sf
from PIL import Image
from episodes import EP, lines, spoken, words
SR = 48000; GUESS = 3.0; FAST = "--fast" in sys.argv; WIDE = "--wide" in sys.argv; L25 = "../25_uk_road_signs_long/"; WORDS = json.load(open("audio/en/words.json")) if os.path.exists("audio/en/words.json") else {}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def chunks(W, m=26):
    """Captions: one sentence never shares a caption with the next; long ones split evenly, at commas if possible. W = [(shown, spoken words)] -> [[W...], ...]"""
    out = []; q = []
    for w in W:
        q.append(w)
        if w[0][-1] not in ".?!": continue
        T = len(" ".join(x[0] for x in q))
        for n in range(1, len(q) + 1):
            best = None
            for c in itertools.combinations(range(1, len(q)), n - 1):
                p = [q[i:j] for i, j in zip((0,) + c, c + (len(q),))]; s = [" ".join(x[0] for x in y) for y in p]
                if max(map(len, s)) <= m: k = sum((len(x) - T / n) ** 2 - 60 * x.endswith(",") for x in s); best = min(best or (1e9,), (k, p), key=lambda b: b[0])
            if best: out += best[1]; break
        q = []
    return out
def word_times(text, heard, d):
    """start time of every spoken word of the script: matching words take Whisper's time, the rest is filled in between"""
    S = [norm(w) for w in text.split()]; H = [norm(w[0]) for w in heard]; at = {0: 0.0, len(S): d}
    for a, b, n in difflib.SequenceMatcher(None, S, H, autojunk=False).get_matching_blocks():
        for i in range(n):
            if a + i: at[a + i] = heard[b + i][1]
    L = np.cumsum([0] + [len(w) + 1 for w in S]); k = sorted(at); return np.maximum.accumulate([np.interp(L[i], [L[j] for j in k], [at[j] for j in k]) for i in range(len(S))])
tt = lambda d: np.arange(int(d * SR)) / SR
def bell(f, d=.9): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * a * np.exp(-q * k) for m, a, k in ((1, 1, 5), (2.76, .35, 9), (5.4, .12, 16)))
def tick(f): q = tt(.06); return np.sin(2 * np.pi * f * q) * np.exp(-q * 90)
MUSIC = [ # (beats per minute, chords, pattern): four beds, so that neighbouring videos do not sound the same
    (112, [(262, 330, 392), (196, 247, 294), (220, 262, 330), (175, 220, 262)], (0, 2, 1)), (104, [(220, 262, 330), (175, 220, 262), (262, 330, 392), (196, 247, 294)], (0, 1, 2)),
    (118, [(294, 370, 440), (220, 277, 330), (247, 294, 370), (196, 247, 294)], (2, 0, 1)), (108, [(233, 294, 349), (262, 330, 392), (196, 233, 294), (175, 220, 262)], (1, 2, 0))]
def path(x): return next((p for p in (f"signs/{x}.png", f"../17_uk_road_signs/signs/{x}.png") if os.path.exists(p)), None)
def pic(name, px): # sign picture as a data URL
    i = Image.open(path(name)).convert("RGBA"); i.thumbnail((px, px), Image.LANCZOS); b = io.BytesIO(); i.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), i.width / i.height
ACT = {m[1]: m[2] for i in range(1, 7) if os.path.exists(f"acts{i}.js") for m in re.finditer(r"\n  (\w+)\(s\) \{(.*?)(?=\n  \w+\(s\) \{|\n  // =|\n\};)", open(f"acts{i}.js").read(), re.S)}
def extra(k): c = ACT.get(k, ""); return set(re.findall(r"(?:s\.(?:post|ask|official)|signMat)\('([^']+)'", c)) | set(" ".join(re.findall(r"/\* pics: (.+?) \*/", c)).split()) # sign pictures that the 3D action of a question uses
def build(n):
    LONG = None; TAG = str(n); SRC = [(k, s, f"audio/en/{n * 100 + i:02d}.wav", WORDS.get(f"{n}:{k}")) for i, (k, s) in enumerate(lines(n))] if n else []
    if WIDE:
        sys.path.append(L25); from parts import NOTE, OPEN, OPEN_SCENES, P; WL = json.load(open(L25 + "audio/en/words.json")) if os.path.exists(L25 + "audio/en/words.json") else {}; TAG = f"w{n}"
        if n: LONG = json.load(open(L25 + "build/parts.json"))[str(n)]; SRC[-1] = ("outro", LONG["outro"], LONG["wav"], WL.get(str(100 + n)))
        else: LONG = dict(open=1, part=0, parts=[x[0] for x in P], note=NOTE); SRC = [(k, s, f"{L25}audio/en/{i:02d}.wav", WL.get(str(i))) for i, (k, s) in enumerate(OPEN)]
    E = EP[n] if n else dict(topic="ALL TOPICS", title="UK ROAD SIGNS", sub="208 questions with answers", col="#d3202b", signs=[EP[a]["signs"][b] for a, b in OPEN_SCENES]); rng = np.random.default_rng(n); t = .25; T = []; V = []; Q = []
    for i, (k, s, wav, heard) in enumerate(SRC):
        say = spoken(s)
        if os.path.exists(wav):
            x, r = sf.read(wav); x = x if x.ndim == 1 else x[:, 0]; assert r == SR; x = x * (.6 / np.abs(x).max()); z = np.where(np.abs(x) > .02)[0]; a = max(0, z[0] - 1500); x = x[a:z[-1] + 5000]; x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .11; m = min(900, len(x)); x[:m] *= np.linspace(0, 1, m); x[-m:] *= np.linspace(1, 0, m)
        else: a = 0; x = np.zeros(int(len(say) / 15.5 * SR)); heard = None
        d = len(x) / SR
        if k[0] == "s" and n: q = E["signs"][i - 1]; t += .35; Q.append(dict(a=round(t, 3), img="_".join(q["img"]), **{c: q[c] for c in ("key", "q", "opts", "ok", "tip")})); t += GUESS + .25
        if k == "outro": t += .4
        W = words(s); C = chunks(W); at = word_times(say, [(w, max(0, b - a / SR), e) for w, b, e in heard] if heard else [], d - .1); wi = 0; cu = []
        for c in C: cu.append(round(t + float(at[wi]), 3)); wi += sum(q[1] for q in c)
        T.append(dict(key=k, start=round(t, 3), end=round(t + d, 3), cap=[re.sub(r"[.,]$", "", " ".join(w[0] for w in c)) for c in C], cues=cu)); V.append((t, x)); t += d + (.55 if k[0] == "s" else .5)
    dur = round(t + (2.2 if n else .9), 2)
    if not n: Q = [dict(a=round(.6 + i * dur / 6, 3), img="_".join(q["img"]), **{c: q[c] for c in ("key", "q", "opts", "ok", "tip")}) for i, q in enumerate(E["signs"])]
    if LONG and LONG["part"] == len(LONG["parts"]): dur = round(dur + 6.5, 2)
    need = {q["img"] for q in Q}.union(*(extra(q["key"]) for q in Q))
    icons, ar, lost = {}, {}, []
    for x in sorted(need):
        if path(x): icons[x], ar[x] = pic(x, 640 if any(q["img"] == x for q in Q) else 400)
        else: lost.append(x)
    X = dict(duration=dur, guess=GUESS, n=n, icons=icons, ar=ar, topic=E["topic"], title=E["title"], sub=E["sub"], col=E["col"], note="Signs: Know Your Traffic Signs, gov.uk © Crown copyright · OGL v3.0", lines=T, signs=Q)
    if LONG: X.update(wide=1, **{x: v for x, v in LONG.items() if x not in ("outro", "wav")})
    json.dump(X, open(f"timing_{TAG}.json", "w"))
    if FAST: print(n, dur, "s", "| no picture yet: " + ", ".join(lost) if lost else "", flush=True); return
    N = int(dur * SR) + SR; voice, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N)
    def put(b, t, x, g=1.0): i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
    def whoosh(d=.6): q = tt(d); return np.convolve(rng.normal(0, 1, len(q)), np.ones(24) / 24, "same") * np.sin(np.pi * q / d) ** 2
    for s, x in V: put(voice, s, x)
    for i in range(8 if n else 0): put(fx, .9 + i * .17, tick(620 + 80 * i), .07)
    for q in Q:
        put(fx, q["a"] - .75, whoosh(), .3)
        if not n: continue
        [put(fx, q["a"] + s, tick(1250 if s % 1 == 0 else 950), .11) for s in np.arange(.5, GUESS, .5)]; [put(fx, q["a"] + GUESS + i * .07, bell(f), .075) for i, f in enumerate((784, 1047, 1319))]
    [put(fx, T[-1]["start"] - .2 + i * .07, tick(700 + 90 * i), .08) for i in range(8)]
    bpm, prog, pat = MUSIC[n % 4]; b = 60 / bpm
    for i in range(int(dur / b) + 1):
        c = prog[(i // 4) % 4]
        for j, m in enumerate([c[p] * 2 for p in pat][: 2 + i % 2]): q = tt(.5); put(mus, i * b + j * b / 2, np.sin(2 * np.pi * m * q) * np.exp(-q * 9) + .25 * np.sin(8 * np.pi * m * q) * np.exp(-q * 30), .5)
        if i % 2 == 0: q = tt(.8); put(mus, i * b, np.sin(np.pi * c[0] * q) * np.exp(-q * 3.5) * np.minimum(1, q * 200), .7)
        q = tt(.05); put(mus, i * b + b / 2, np.diff(rng.normal(0, 1, len(q) + 1)) * np.exp(-q * 110), .10)
    cs = np.cumsum(np.pad(np.abs(voice), (4801, 4799))); env = (cs[9600:] - cs[:-9600]) / 9600; env = env[:len(voice)]; duck = 1 - .55 * np.clip(env / .03, 0, 1)
    mix = (voice + fx + mus * .065 * duck)[:int(dur * SR)]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); st = np.stack([mix, mix], 1); sf.write(f"audio/mix_{TAG}.wav", st / max(1, np.abs(st).max() / .95), SR)
    print(n, dur, "s", "| no picture yet: " + ", ".join(lost) if lost else "", flush=True)
if __name__ == "__main__":
    for n in map(int, [a for a in sys.argv[1:] if a.isdigit()]): build(n)
