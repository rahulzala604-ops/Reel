#!/usr/bin/env python3
"""Free offline Hindi voiceover with Piper (the TTS engine OpenMontage uses) -- no ElevenLabs credits.

Reads a lines file, one voice line per row:   NN|हिंदी टेक्स्ट
writes audio/NN_narr.mp3 for each row, already cleaned up for a reel:
slower drama pace, low-cut, a little warmth and compression, short room echo,
silence trimmed at both ends, loudness evened out.

Usage:
  python3 tools/piper_voice.py projects/NN_name/voice_lines.txt projects/NN_name/audio
      [--voice hi_IN-pratham-medium] [--pace 1.12] [--pause 0.3] [--pitch -3] [--plain]

--pitch shifts the voice by semitones without changing its speed (e.g. -3 = an older, heavier
voice), so one Piper model can play two characters.

Voices (download once):  python3 -m piper.download_voices --download-dir ~/.piper/models hi_IN-pratham-medium
  hi_IN-pratham-medium     male, the clearest in our whisper test   (default)
  hi_IN-rohan-medium       male, a bit faster
  hi_IN-priyamvada-medium  female
Needs: pip install piper-tts, ffmpeg.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

MODELS = Path.home() / ".piper" / "models"
# warm narrator chain: cut rumble, a little body, gentle compression, short room, trim silences, even level
FX = ("highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3500:t=q:w=1.2:g=1.5,"
      "acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2,"
      "aecho=0.8:0.5:35:0.12,"
      "silenceremove=start_periods=1:start_threshold=-45dB,"
      "areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
      "loudnorm=I=-16:TP=-2:LRA=9")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lines")
    ap.add_argument("outdir")
    ap.add_argument("--voice", default="hi_IN-pratham-medium")
    ap.add_argument("--pace", type=float, default=1.12, help="Piper length scale; >1 is slower")
    ap.add_argument("--pause", type=float, default=0.3, help="silence between sentences, seconds")
    ap.add_argument("--plain", action="store_true", help="skip the narrator clean-up")
    ap.add_argument("--pitch", type=float, default=0.0, help="semitones up (+) or down (-), speed unchanged")
    a = ap.parse_args()

    model = MODELS / f"{a.voice}.onnx"
    if not model.exists():
        sys.exit(f"voice model missing: {model}\n  python3 -m piper.download_voices --download-dir {MODELS} {a.voice}")
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)

    for row in Path(a.lines).read_text(encoding="utf-8").splitlines():
        if not row.strip() or row.startswith("#"):
            continue
        num, text = row.split("|", 1)
        with tempfile.NamedTemporaryFile(suffix=".wav") as raw:
            subprocess.run([sys.executable, "-m", "piper", "-m", str(model), "-f", raw.name,
                            "--length-scale", str(a.pace), "--sentence-silence", str(a.pause)],
                           input=text.strip(), text=True, check=True, capture_output=True)
            dst = out / f"{num.strip()}_narr.mp3"
            chain = [] if a.plain else [FX]
            if a.pitch:
                rate = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                                           "stream=sample_rate", "-of", "csv=p=0", raw.name],
                                          capture_output=True, text=True).stdout.strip())
                f = 2 ** (a.pitch / 12)
                chain.insert(0, f"asetrate={rate * f:.0f},aresample={rate},atempo={1 / f:.5f}")
            fx = ["-af", ",".join(chain)] if chain else []
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw.name, *fx, "-ar", "44100",
                            "-ac", "1", "-b:a", "160k", str(dst)], check=True)
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "csv=p=0", str(dst)], capture_output=True, text=True).stdout.strip()
        print(f"{dst}  {float(dur):.2f}s")


if __name__ == "__main__":
    main()
