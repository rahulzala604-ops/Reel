"""python3 words.py N [N...] -> word times of every voice line of those lessons (Whisper) in audio/en/words.json, and prints lines whose words differ from the script.
python3 words.py wide -> the same for the lines only the long video has."""
import json, pathlib, re, sys
from faster_whisper import WhisperModel
from lessons import RECAP, lines, wide_lines
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4); F = pathlib.Path("audio/en/words.json"); norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
JOBS = [[(f"w{n}:{k}" if k == "outro" else f"{n}:{k}", t, f) for n in RECAP for k, t, f in wide_lines(n) if k == "outro" or not n]] if sys.argv[1:] == ["wide"] else [[(f"{n}:{k}", t, f"{n * 100 + i:02d}") for i, (k, t) in enumerate(lines(n))] for n in map(int, sys.argv[1:])]
for J in JOBS:
    o = {}
    for key, t, wav in J:
        s, _ = m.transcribe(f"audio/en/{wav}.wav", language="en", word_timestamps=True, beam_size=3)
        w = o[key] = [(x.word.strip(), round(x.start, 2), round(x.end, 2)) for g in s for x in g.words]; h = " ".join(a for a, _, _ in w)
        if norm(h) != norm(t): print(f"DIFF {wav}\n   script: {t}\n   heard:  {h}", flush=True)
    d = json.loads(F.read_text()) if F.exists() else {}; d.update(o); F.write_text(json.dumps(d))
