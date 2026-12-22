"""audio/timing.json -> cues.txt (Roman Hinglish captions for ffmpeg-skill caption.py).
Breaks at punctuation, then splits long phrases evenly into chunks of at most 5 words."""
import json, math, os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/cinematic-film/scripts"))
from captions import words_with_times
ts = lambda x: f"{int(x // 3600):02d}:{int(x // 60 % 60):02d}:{x % 60:06.3f}"
out = []
for seg in json.load(open("audio/timing.json"))["segments"]:
    phrases, cur = [], []
    for w in words_with_times(seg):
        cur.append(w)
        if w[0][-1] in ".,?":
            phrases.append(cur); cur = []
    if cur:
        phrases.append(cur)
    chunks = []
    for p in phrases:
        n = math.ceil(len(p) / 5)
        chunks += [p[len(p) * i // n:len(p) * (i + 1) // n] for i in range(n)]
    for i, c in enumerate(chunks):
        end = chunks[i + 1][0][1] if i + 1 < len(chunks) else seg["end"] + 0.15
        out.append(f"{ts(c[0][1])} --> {ts(end)} {' '.join(w for w, _ in c)}")
open("cues.txt", "w").write("\n".join(out) + "\n")
