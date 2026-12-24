"""python3 words.py N [N...] -> word times of every voice line of those episodes (Whisper) in audio/en/words.json, and prints lines whose words differ from the script."""
import json, pathlib, re, sys
from faster_whisper import WhisperModel
from episodes import EP, lines
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4); f = pathlib.Path("audio/en/words.json"); norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
for n in map(int, sys.argv[1:]):
    o = {}
    for i, (k, t) in enumerate(lines(n)):
        s, _ = m.transcribe(f"audio/en/{n * 100 + i:02d}.wav", language="en", word_timestamps=True, beam_size=3)
        w = o[f"{n}:{k}"] = [(x.word.strip(), round(x.start, 2), round(x.end, 2)) for g in s for x in g.words]; h = " ".join(a for a, _, _ in w)
        if norm(h) != norm(t): print(f"DIFF {n * 100 + i}\n   script: {t}\n   heard:  {h}", flush=True)
    d = json.loads(f.read_text()) if f.exists() else {}; d.update(o); f.write_text(json.dumps(d))
