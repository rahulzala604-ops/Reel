#!/usr/bin/env python3
"""Prepare a song (or a reel that has the song in it) for a lyric music video.

What it makes, inside the project folder:
  audio/song.m4a          the song, cut to --start/--length, with fade in/out
  song_frames/sheet_NN.png  only for video input: frames every --every seconds
                          with timecodes, so on-screen lyrics can be read and timed
  song_frames/band_NN.png   the same frames, bottom band only, large (lyric text)
  beats.txt               tempo and beat times (good places to cut between shots)
  cues_draft.txt          only with --whisper: rough lyric timings from faster-whisper
                          (song text from Whisper is often wrong; use it for timing only)

Usage:
  python3 tools/song_prep.py SONG.mp4 projects/04_name
  python3 tools/song_prep.py SONG.mp3 projects/04_name --start 12 --length 30 --whisper
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np


def sh(*cmd, capture=False):
    p = subprocess.run(list(map(str, cmd)), capture_output=True, text=not capture)
    if p.returncode != 0:
        err = p.stderr if isinstance(p.stderr, str) else p.stderr.decode(errors="replace")
        sys.exit(f"Failed: {' '.join(map(str, cmd[:3]))} ...\n{err[-800:]}")
    return p.stdout


def probe(path):
    doc = json.loads(sh("ffprobe", "-v", "error", "-print_format", "json",
                        "-show_format", "-show_streams", path))
    kinds = {s["codec_type"] for s in doc["streams"]
             if not s.get("disposition", {}).get("attached_pic")}
    return float(doc["format"]["duration"]), "video" in kinds, "audio" in kinds


def ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def beats(song, sr=22050, hop=512):
    raw = sh("ffmpeg", "-v", "error", "-i", song, "-ac", "1", "-ar", sr,
             "-f", "f32le", "-", capture=True)
    x = np.frombuffer(raw, dtype=np.float32)
    n = 2048
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * np.hanning(n)
    mag = np.log1p(np.abs(np.fft.rfft(frames, axis=1)))
    flux = np.maximum(np.diff(mag, axis=0), 0).sum(axis=1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fps = sr / hop
    # tempo from autocorrelation of the onset envelope, 70-180 BPM
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    lo, hi = int(fps * 60 / 180), int(fps * 60 / 70)
    lag = lo + int(np.argmax(ac[lo:hi]))
    bpm = 60 * fps / lag
    # beat phase: offset whose grid collects the most onset energy
    phase = max(range(lag), key=lambda o: flux[o::lag].sum())
    times = [round((phase + k * lag) / fps, 3) for k in range((len(flux) - phase) // lag + 1)]
    return round(bpm, 1), times


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("project")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--length", type=float, help="seconds to keep (default: rest of the song, max 90)")
    ap.add_argument("--fade", type=float, default=2.0, help="fade-out seconds at the end")
    ap.add_argument("--every", type=float, default=0.5, help="frame step for lyric sheets (video input)")
    ap.add_argument("--band", type=float, default=0.22,
                    help="height share of the bottom band shown large in band_NN.png")
    ap.add_argument("--whisper", action="store_true", help="also write cues_draft.txt with faster-whisper")
    ap.add_argument("--language", default="hi", help="whisper language code (hi, pa, en ...)")
    a = ap.parse_args()

    src = Path(a.input).resolve()
    proj = Path(a.project).resolve()
    (proj / "audio").mkdir(parents=True, exist_ok=True)
    dur, has_video, has_audio = probe(src)
    if not has_audio:
        sys.exit("This file has no sound.")
    length = min(a.length or dur - a.start, dur - a.start, 90.0)
    fade = min(a.fade, length / 3)

    song = proj / "audio" / "song.m4a"
    sh("ffmpeg", "-v", "error", "-y", "-ss", a.start, "-t", length, "-i", src, "-vn",
       "-af", f"afade=t=in:d=0.3,afade=t=out:st={length - fade:.3f}:d={fade:.3f}",
       "-c:a", "aac", "-b:a", "192k", song)
    out = {"song": str(song), "length_s": round(length, 3)}

    if has_video:
        fdir = proj / "song_frames"
        fdir.mkdir(exist_ok=True)
        for old in [*fdir.glob("sheet_*.png"), *fdir.glob("band_*.png")]:
            old.unlink()
        per = 24  # 6x4 tiles per sheet
        step = a.every
        sheets = 0
        t0 = 0.0
        while t0 < length:
            span = min(per * step, length - t0)
            sh("ffmpeg", "-v", "error", "-y", "-ss", a.start + t0, "-t", span, "-i", src,
               "-vf", (f"fps=1/{step},scale=300:-2,"
                       f"drawtext=text='%{{pts\\:hms\\:{t0:.3f}}}':"
                       "fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:"
                       "fontcolor=white:fontsize=22:box=1:boxcolor=black@0.6:x=6:y=6,"
                       "tile=6x4:padding=3:color=0x202020"),
               "-frames:v", 1, fdir / f"sheet_{sheets + 1:02d}.png")
            sheets += 1
            t0 += per * step
        # close-up of the bottom band, where most lyric videos put their words
        bands = 0
        per_b = 16  # 2x8
        t0 = 0.0
        while t0 < length:
            span = min(per_b * step, length - t0)
            sh("ffmpeg", "-v", "error", "-y", "-ss", a.start + t0, "-t", span, "-i", src,
               "-vf", (f"fps=1/{step},crop=iw:ih*{a.band}:0:ih*(1-{a.band}),scale=900:-2,"
                       f"drawtext=text='%{{pts\\:hms\\:{t0:.3f}}}':"
                       "fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:"
                       "fontcolor=yellow:fontsize=26:box=1:boxcolor=black@0.7:x=6:y=6,"
                       "tile=2x8:padding=4:color=0x202020"),
               "-frames:v", 1, fdir / f"band_{bands + 1:02d}.png")
            bands += 1
            t0 += per_b * step
        out["lyric_sheets"] = sheets
        out["lyric_band_sheets"] = bands
        out["lyric_sheets_dir"] = str(fdir)

    bpm, times = beats(song)
    (proj / "beats.txt").write_text(
        f"# tempo ~{bpm} BPM, beat every {60 / bpm:.3f}s; cut shots on these times\n"
        + "\n".join(f"{t:.3f}" for t in times) + "\n")
    out["bpm"] = bpm
    out["beats"] = len(times)

    if a.whisper:
        from faster_whisper import WhisperModel
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segs, _ = model.transcribe(str(song), language=a.language, vad_filter=False)
        lines = [f"{ts(s.start)} --> {ts(s.end)} {s.text.strip()}" for s in segs]
        (proj / "cues_draft.txt").write_text("\n".join(lines) + "\n")
        out["cues_draft_lines"] = len(lines)

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
