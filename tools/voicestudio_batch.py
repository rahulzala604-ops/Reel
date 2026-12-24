"""Many lines in one go: each line is retaken with other seeds until its pitch sits near the reference voice, the closest take is kept.
Run like voicestudio_take.py:  VOICE_LANG=en $VS/.venv/bin/python tools/voicestudio_batch.py script.json ref.wav out_dir [target Hz, default 215]
Lines whose text is identical are recorded once and copied. Existing files are kept, so it can be stopped and restarted."""
import json, pathlib, shutil, sys
SCRIPT, REF, OUT = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]); TARGET = float(sys.argv[4]) if len(sys.argv) > 4 else 215.0
sys.argv = [sys.argv[0], "say", SCRIPT, REF, str(OUT), "none"]  # loads the engine, records nothing
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from voicestudio_take import eng, speak
import numpy as np, soundfile as sf


def pitch(f):
    x, r = sf.read(f); x = x if x.ndim == 1 else x[:, 0]; x = x * .6 / abs(x).max(); P = []
    for i in range(0, len(x) - 4096, r // 15):
        w = x[i:i + 4096]
        if np.sqrt((w ** 2).mean()) < .05: continue
        w = w - w.mean(); a = np.fft.irfft(abs(np.fft.rfft(w, 16384)) ** 2)[:4096]; lo, hi = r // 400, r // 80; k = lo + a[lo:hi].argmax()
        if a[k] > .4 * a[0]: P.append(r / k)
    return float(np.median(P)) if P else 0.0


OUT.mkdir(parents=True, exist_ok=True); done = {}
for l in [l for t in json.loads(pathlib.Path(SCRIPT).read_text())["takes"] for l in t["lines"]]:
    f = OUT / f"{l['id']:02d}.wav"
    if not f.exists():
        if l["spoken"] in done: shutil.copy(done[l["spoken"]], f)
        else:
            best = None
            for seed in (21, 7, 33, 5):
                tmp = OUT / "try.wav"; speak(eng, l["spoken"], tmp, seed, ref_audio=REF); p = pitch(tmp); rate = len(l["spoken"]) / sf.info(str(tmp)).duration
                bad = abs(p - TARGET) + (60 if not 9 < rate < 22 else 0)  # a very slow or fast take is usually a slip
                print("PITCH", l["id"], seed, round(p), f"{rate:.1f} letters/s", flush=True)
                if best is None or bad < best: best = bad; shutil.copy(tmp, OUT / "best.wav")
                if bad < 38: break
            shutil.move(OUT / "best.wav", f)
    done[l["spoken"]] = f
print("BATCH DONE", flush=True)
