"""python3 soundtrack.py N -> timing_N.json and audio/mix_N.wav (voice, effects, music). Lines that are not recorded yet get a silent stand-in. The clip itself stays nearly silent, like in the real test."""
import json, os, re, sys, numpy as np, soundfile as sf
from episodes import EP, lines, spoken  # first, so that the helpers below do not load the texts of project 22
import types; m = types.ModuleType("episodes"); m.EP, m.lines, m.spoken = {}, lines, spoken; m.words = lambda s: [(w, 1) for w in s.split()]; keep = sys.modules["episodes"]; sys.modules["episodes"] = m
import importlib.util; sp = importlib.util.spec_from_file_location("st22", "../22_uk_road_signs_2/soundtrack.py"); H = importlib.util.module_from_spec(sp); sp.loader.exec_module(H); sys.modules["episodes"] = keep
SR, THINK = 48000, 3.2
WORDS = json.load(open("audio/en/words.json")) if os.path.exists("audio/en/words.json") else {}
def icons(n): # sign pictures named in the world file: s.post('name' or signMat('name' or /* pics: name name */
    c = open(f"world{n}.js").read(); N = set(re.findall(r"(?:s\.post|signMat)\('([^']+)'", c)) | set(" ".join(re.findall(r"/\* pics: (.+?) \*/", c)).split()); return {k: H.pic(k, 480) for k in sorted(N)}
def build(n):
    P = icons(n); E = EP[n]; rng = np.random.default_rng(n + 40); t = .25; T = []; V = []; Q = []; clip = {}
    for i, (k, s) in enumerate(lines(n)):
        wav = f"audio/en/{n * 100 + i:02d}.wav"; say = spoken(s); heard = WORDS.get(f"{n}:{k}")
        if os.path.exists(wav): x, r = sf.read(wav); x = x if x.ndim == 1 else x[:, 0]; assert r == SR; x = x * (.6 / np.abs(x).max()); z = np.where(np.abs(x) > .02)[0]; a = max(0, z[0] - 1500); x = x[a:z[-1] + 5000]; x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .11; f = min(900, len(x)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        else: a = 0; x = np.zeros(int(len(say) / 15.5 * SR)); heard = None
        d = len(x) / SR
        if k == "watch": clip["a"] = round(t, 3); t += .35
        if k[0] == "q": q = E["qs"][int(k[1]) - 1]; Q.append(dict(a=round(t, 3), seg=E['segs'][int(k[1]) - 1], **{c: q[c] for c in ("q", "opts", "ok", "rule")})); t += .4
        if k[0] == "a": Q[-1]["r"] = round(t, 3); t += .3
        W = [(w, 1) for w in s.split()]; C = H.chunks(W); at = H.word_times(say, [(w, max(0, b - a / SR), e) for w, b, e in heard] if heard else [], d - .1); wi = 0; cu = []
        for c in C: cu.append(round(t + float(at[wi]), 3)); wi += len(c)
        T.append(dict(key=k, start=round(t, 3), end=round(t + d, 3), cap=[re.sub(r"[.,]$", "", " ".join(w[0] for w in c)) for c in C], cues=cu)); V.append((t, x)); t += d
        if k == "watch": t = clip["a"] + E['end'] + .5; clip["b"] = round(clip["a"] + E['end'], 3)
        elif k[0] == "q": Q[-1]["read"] = round(t + .1, 3); t += .1 + THINK
        elif k[0] == "a": t += .7; Q[-1]["end"] = round(t, 3)
        else: t += .45
    dur = round(t + 2.4, 2)
    json.dump(dict(duration=dur, n=n, icons={k: v[0] for k, v in P.items()}, ar={k: v[1] for k, v in P.items()}, guess=3, topic=E["topic"], title=E["title"], sub=E["sub"], col=E["col"], note="Our own clip and questions · not connected to the DVSA", facts=[["3 of 50", "questions are about a video"], ["Replay", "it as often as you like"], ["43 / 50", "to pass this part"]], lines=T, qs=Q, clip=clip), open(f"timing_{n}.json", "w"))
    N = int(dur * SR) + SR; voice, fx, mus = np.zeros(N), np.zeros(N), np.zeros(N); lvl = np.ones(N)
    def put(b, t, x, g=1.0): i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
    def whoosh(d=.6): q = H.tt(d); return np.convolve(rng.normal(0, 1, len(q)), np.ones(24) / 24, "same") * np.sin(np.pi * q / d) ** 2
    for s, x in V: put(voice, s, x)
    put(fx, clip["a"] - .3, whoosh(), .3); put(fx, clip["b"], H.bell(523), .05); put(fx, T[-1]["start"] - .5, whoosh(), .3)
    for q in Q:
        put(fx, q["a"] - .3, whoosh(), .3); [put(fx, q["read"] + s, H.tick(1250 if s % 1 == 0 else 950), .11) for s in np.arange(0, THINK - .1, .5)]; [put(fx, q["r"] + i * .07, H.bell(f), .075) for i, f in enumerate((784, 1047, 1319))]
    bpm, prog, pat = H.MUSIC[n % 4]; b = 60 / bpm
    for i in range(int(dur / b) + 1):
        c = prog[(i // 4) % 4]
        for j, m in enumerate([c[p] * 2 for p in pat][: 2 + i % 2]): q = H.tt(.5); put(mus, i * b + j * b / 2, np.sin(2 * np.pi * m * q) * np.exp(-q * 9) + .25 * np.sin(8 * np.pi * m * q) * np.exp(-q * 30), .5)
        if i % 2 == 0: q = H.tt(.8); put(mus, i * b, np.sin(np.pi * c[0] * q) * np.exp(-q * 3.5) * np.minimum(1, q * 200), .7)
        q = H.tt(.05); put(mus, i * b + b / 2, np.diff(rng.normal(0, 1, len(q) + 1)) * np.exp(-q * 110), .10)
    cs = np.cumsum(np.pad(np.abs(voice), (4801, 4799))); env = (cs[9600:] - cs[:-9600]) / 9600; duck = 1 - .55 * np.clip(env[:N] / .03, 0, 1)
    mix = (voice + fx + mus * .065 * duck)[:int(dur * SR)]; mix[-SR // 2:] *= np.linspace(1, 0, SR // 2); st = np.stack([mix, mix], 1); sf.write(f"audio/mix_{n}.wav", st / max(1, np.abs(st).max() / .95), SR); print(n, dur, "s", clip, [(q["a"], q["r"], q["end"]) for q in Q])
if __name__ == "__main__": [build(int(a)) for a in sys.argv[1:]]
