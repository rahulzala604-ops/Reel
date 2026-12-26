"""python3 words.py -> word times of the lines only the long video has (Whisper) in audio/en/words.json, and prints lines whose words differ from the script."""
import json, pathlib, re
from faster_whisper import WhisperModel
from parts import LINES
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4); norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); o = {}
for i, t in LINES:
    s, _ = m.transcribe(f"audio/en/{i:02d}.wav", language="en", word_timestamps=True, beam_size=3); w = o[i] = [(x.word.strip(), round(x.start, 2), round(x.end, 2)) for g in s for x in g.words]; h = " ".join(a for a, _, _ in w)
    if norm(h) != norm(t): print(f"DIFF {i}\n   script: {t}\n   heard:  {h}", flush=True)
pathlib.Path("audio/en/words.json").write_text(json.dumps(o))
