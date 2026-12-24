"""Where each phrase of a line really starts: matches the pauses in the voice to the full stops and
commas in the text. python3 align.py <project> -> audio/align.json {id: [[letter fraction, seconds into line], ...]}"""
import itertools, json, re, subprocess, sys
P = sys.argv[1]; out = {}; n = lambda s: len(re.sub(r"[\s।,.]", "", s))
for s in json.load(open(P + "/audio/timing.json"))["segments"]:
    log = subprocess.run(["ffmpeg", "-v", "info", "-i", f"{P}/audio/trimmed/seg{s['id']:02d}.wav", "-af", "silencedetect=-36dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = [(a, b) for a, b in zip(st, en) if a > .15 and b < s["duration"] - .1]; vo = s["vo"].strip(); tot = n(vo)
    def fit(marks, sil, f0, t0, f1, t1):
        """pick one pause per mark, in order: long ones near where the letters say"""
        if not marks or len(sil) < len(marks): return []
        ex = [t0 + (t1 - t0) * (m - f0) / (f1 - f0) for m in marks]
        best = min(itertools.combinations(sil, len(marks)), key=lambda c: sum(.5 * abs((a + b) / 2 - e) - 1.5 * (b - a) for (a, b), e in zip(c, ex)))
        return list(zip(marks, best))
    stops = [n(vo[:m.start()]) / tot for m in re.finditer("।", vo[:-1])]; coms = [n(vo[:m.start()]) / tot for m in re.finditer(",", vo)]
    A = fit(stops, sil, 0, 0, 1, s["duration"]); edges = [(0, (0, 0))] + A + [(1, (s["duration"],) * 2)]; C = []
    for (f0, (_, t0)), (f1, (t1, _)) in zip(edges, edges[1:]): C += fit([c for c in coms if f0 < c < f1], [q for q in sil if q[0] > t0 + .05 and q[1] < t1 - .05], f0, t0, f1, t1)
    pts = sorted(A + C); out[s["id"]] = [[0, 0, 0]] + [[f, a, b] for f, (a, b) in pts] + [[1, s["duration"], s["duration"]]]
json.dump(out, open(P + "/audio/align.json", "w"))
