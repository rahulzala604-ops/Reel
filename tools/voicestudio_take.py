"""Hindi narration takes with VoiceStudio (https://github.com/debpalash/VoiceStudio), VoxCPM2 engine: free, offline, CPU.

setup.sh installs it next to the reel folder. Run this from the reel folder with VoiceStudio's own Python:
  VS=../VoiceStudio; $VS/.venv/bin/python tools/voicestudio_take.py design "<voice description>" "<sample line>" ref.wav [seed]
  $VS/.venv/bin/python tools/voicestudio_take.py say script.json ref.wav out_dir [line ids]
VOICE_LANG=en reads English (default hi).
`design` invents one synthetic voice; `say` reads every line of a cinematic-film script.json in that voice."""
import json, os, pathlib, sys, time

# setup.sh puts VoiceStudio next to the reel folder; VOICESTUDIO_DIR overrides that.
SPOTS = [os.environ.get("VOICESTUDIO_DIR"), pathlib.Path(__file__).resolve().parents[2] / "VoiceStudio",
         pathlib.Path.home() / "ext/VoiceStudio", "/home/user/ext/VoiceStudio"]
VS = next((pathlib.Path(p) for p in SPOTS if p and pathlib.Path(p).exists()), None)
if VS is None:
    sys.exit("VoiceStudio not found: run setup.sh, or set VOICESTUDIO_DIR to its folder")
sys.path.insert(0, str(VS / "backend")); sys.path.insert(0, str(VS))
import soundfile as sf
import torch
from services.tts_backend import VoxCPM2Backend

torch.set_num_threads(os.cpu_count() or 4)
STEPS = int(os.environ.get("STEPS", 10))


def load():
    """VoxCPM2 through VoiceStudio. CPUs without native bf16 emulate it slowly, so run those in float32 (needs ~11 GB RAM)."""
    eng = VoxCPM2Backend(); eng._ensure_loaded()
    m = eng._model.tts_model
    info = pathlib.Path("/proc/cpuinfo")
    cpu = info.read_text() if info.exists() else ""
    if m.device == "cpu" and "avx512_bf16" not in cpu:
        for part in list(m.children()):
            if part is not m.audio_vae:
                part.to(torch.float32)
        m.config.dtype = "float32"
        for lm in (m.base_lm, m.residual_lm):
            lm.setup_cache(1, m.config.max_length, m.device, torch.float32)
    return eng


def speak(eng, text, out, seed=7, **kw):
    t = time.time(); torch.manual_seed(seed)
    wav = eng.generate(text, language=os.environ.get("VOICE_LANG", "hi"), num_step=STEPS, **kw)
    sf.write(str(out), wav.squeeze(0).float().cpu().numpy(), eng.sample_rate)
    print(f"{out}  {wav.shape[-1] / eng.sample_rate:.1f}s of voice in {time.time() - t:.0f}s", flush=True)


eng = load()
if sys.argv[1] == "design":
    speak(eng, sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 7, description=sys.argv[2])
else:
    out = pathlib.Path(sys.argv[4]); out.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[5].split(",")) if len(sys.argv) > 5 else None
    for take in json.loads(pathlib.Path(sys.argv[2]).read_text())["takes"]:
        for line in take["lines"]:
            f = out / f"{line['id']:02d}.wav"
            if (str(line["id"]) in only) if only else not f.exists():
                speak(eng, line["spoken"], f, int(os.environ.get("SEED", 7)), ref_audio=sys.argv[3])
