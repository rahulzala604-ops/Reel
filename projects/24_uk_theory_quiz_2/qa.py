"""python3 qa.py N [N...] : test stills of every question of an episode without any voice -> qa/N.jpg (needs bundle.js)."""
import sys, json, base64, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from episodes import EP; from icons import NAMES
G = [float(x) for x in os.environ.get("G", "2,4.6,7").split(",")]
def pic(x): return open(next(p for d in ("17_uk_road_signs", "22_uk_road_signs_2") for p in [f"../{d}/signs/{x}.png"] if os.path.exists(p)), "rb").read()
def run(a):
    n, only = (a.split(":") + [""])[:2]; e = EP[int(n)]; Q = [q for q in e["signs"] if not only or q["key"] in only.split(",")]; T = [dict(key="intro", start=.2, end=4, cap=["x"], cues=[.2])]
    S = [dict(a=5 + 10 * i, **{k: q[k] for k in ("key", "q", "opts", "ok")}) for i, q in enumerate(Q)]; T += [dict(key=f"s{i+1}", start=8.75 + 10 * i, end=13.5 + 10 * i, cap=["caption"], cues=[8.75 + 10 * i]) for i in range(len(Q))]; end = 5 + 10 * len(Q); T.append(dict(key="outro", start=end + 1, end=end + 4, cap=["x"], cues=[end + 1]))
    json.dump(dict(duration=end + 6, guess=3.5, icons={x: "data:image/png;base64," + base64.b64encode(pic(x)).decode() for x in NAMES}, ar={x: int.from_bytes(pic(x)[16:20], "big") / int.from_bytes(pic(x)[20:24], "big") for x in NAMES}, topic=e["topic"], tips=[q["tip"] for q in Q], title=e["title"], sub=e["sub"], note="note", lines=T, signs=S), open(f"timing_qa{n}.json", "w"))
    ts = ",".join(f"{5 + 10 * i + g:.2f}" for i in range(len(Q)) for g in G); d = f"qa/{n}"; subprocess.run(["rm", "-rf", d]); r = subprocess.run(["node", "render.js", "still", ts, d], env={**os.environ, "TIMING": f"timing_qa{n}.json"}, capture_output=True, text=True); print(n, r.stdout[-900:], r.stderr[-300:], flush=True)
    c = len(G); subprocess.run(f"ffmpeg -y -v error -pattern_type glob -i '{d}/*.jpg' -vf 'crop=1080:920:0:200,scale=400:-1,tile={2 * c}x{(len(Q) + 1) // 2}:padding=6' -frames:v 1 qa/{n}.jpg", shell=True)
with ThreadPoolExecutor(2) as x: list(x.map(run, sys.argv[1:]))
