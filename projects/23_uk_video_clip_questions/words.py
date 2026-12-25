"""python3 words.py N [N...] -> word times of every voice line of those episodes (Whisper) in audio/en/words.json, and prints lines whose words differ from the script. Lines that have not changed since the last run are skipped."""
import fcntl, json, os, pathlib, re, sys, time
from faster_whisper import WhisperModel
from episodes import lines, spoken
f = pathlib.Path("audio/en/words.json"); seen = pathlib.Path("audio/en/words_seen.json"); norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
W = json.loads(f.read_text()) if f.exists() else {}; S = json.loads(seen.read_text()) if seen.exists() else {}; m = None; bad = 0; done = 0
for n in map(int, sys.argv[1:]):
    for i, (k, t) in enumerate(lines(n)):
        p = f"audio/en/{n * 100 + i:02d}.wav"; key = f"{n}:{k}"
        if not os.path.exists(p): print("no recording yet:", p); continue
        st = f"{os.path.getsize(p)}-{os.path.getmtime(p):.0f}"
        if S.get(key, [""])[0] != st:
            m = m or WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("CPU", 4)))
            s, _ = m.transcribe(p, language="en", word_timestamps=True, beam_size=3); W[key] = [(x.word.strip(), round(x.start, 2), round(x.end, 2)) for g in s for x in g.words]; S[key] = [st, " ".join(a for a, _, _ in W[key])]; done += 1
        t = spoken(t)
        if norm(S[key][1]) != norm(t): bad += 1; print(f"DIFF {n * 100 + i} {k}\n   script: {t}\n   heard:  {S[key][1]}", flush=True)
    with open("audio/en/words.lock", "w") as lk: # two runs may work side by side: add only the lines of this episode
        fcntl.flock(lk, fcntl.LOCK_EX)
        for g, D in ((f, W), (seen, S)): d = json.loads(g.read_text()) if g.exists() else {}; d.update({k: v for k, v in D.items() if k.startswith(f"{n}:")}); g.write_text(json.dumps(d))
print(f"checked, {done} new, {bad} lines to look at", flush=True)
