"""The skill's 'highlighter' captions, sized for a phone: bigger, at 80% height (above the Reels buttons).
Same arguments as burn_captions.py."""
import json, multiprocessing as mp, os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/cinematic-film/scripts"))
import burn_captions, captions
from engine import text_width
base = captions.Captions._highlighter
def tall(self, cv, c, t):
    size = 66.; words = [w.upper() for w, _ in c["words"]]
    tot = sum(text_width(self.res, w, size, "cond", .03) for w in words) + size * .28 * (len(words) - 1)
    H = self.H; self.k = min(1.05 * self.W / 1080, .87 * self.W / (tot + 52)); self.H = H * .80 / .897
    base(self, cv, c, t); self.H = H
captions.Captions._highlighter = tall
AL = json.load(open(sys.argv[sys.argv.index("--project") + 1] + "/audio/align.json"))
even = captions.words_with_times
def spoken(seg):
    """Word times that respect the voice's own pauses (audio/align.json), not an even spread."""
    ws = even(seg); d = seg["duration"]; s0 = seg["start"]; pts = AL[str(seg["id"])][1:-1]; anc = [(0, 0, 0)]
    for (w, _), (_, t) in zip(ws, ws[1:]):
        f = (t - s0) / d; near = [p for p in pts if p[0] > anc[-1][3 if len(anc[-1]) > 3 else 0] and abs(p[0] - f) < .16]
        if w[-1] in ".," and near: p = min(near, key=lambda p: abs(p[0] - f)); anc.append((f, p[1], p[2], p[0]))
    anc.append((1, d, d)); out = []
    for w, t in ws:
        f = (t - s0) / d
        for A, B in zip(anc, anc[1:]):
            if f < B[0] - 1e-6: out.append((w, s0 + A[2] + (B[1] - A[2]) * (f - A[0]) / (B[0] - A[0]))); break
    return out
captions.words_with_times = spoken
whole = captions.chunks_for
def split(timing, style):
    """New caption after every full stop, so 'Run out.' never gives away 'Zero.'"""
    out = []
    for c in whole(timing, style):
        i = 0
        for k, (w, _) in enumerate(c["words"]):
            if w[-1] in ".?!" and k < len(c["words"]) - 1: out.append(dict(words=c["words"][i:k + 1], t0=c["words"][i][1], t1=c["words"][k + 1][1])); i = k + 1
        out.append(dict(words=c["words"][i:], t0=c["words"][i][1], t1=c["t1"]))
    return out
captions.chunks_for = split
if __name__ == "__main__":
    mp.set_start_method("fork"); burn_captions.main()
