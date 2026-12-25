#!/usr/bin/env python3
"""Assemble a vertical reel from still images or video clips, voice lines, captions and music.

Every step runs through ffmpeg-skill's own scripts (insert, crop, fit, audio,
join, caption, export, check), so the result matches what was built by hand
for projects/01_pappu_ki_photo.

Usage:
    python3 tools/assemble_reel.py projects/01_pappu_ki_photo/shots.json

shots.json layout (paths are relative to the shots.json folder):
{
  "output": "final/my_reel.mp4",
  "size": [1080, 1920],
  "cues": "cues.txt",                      # optional, ffmpeg-skill cue format
  "music": "audio/music.mp3",              # optional, ducked under the voices
  "song": "audio/song.m4a",                # optional, replaces all audio (music videos)
  "music_volume": -16,
  "caption_size": 22,
  "caption_style": "karaoke",              # default: pop + yellow word highlight; "plain" = still white words
  "shots": [
    {"image": "images/01.png", "duration": 6.6, "voice": "audio/01.mp3",
     "zoom": "in", "zoom_amount": 1.12, "pan": null,
     "crop": [846, 1504, 0, 300]},          # optional W,H,X,Y on the 1080x1920 frame
    {"video": "clips/02.mp4", "start": 0,   # a ready clip instead of a still (no zoom/pan);
     "duration": 4.0, "voice": "audio/02.mp3"}   # its own sound is used only without "voice"
  ]
}
Several shots may take consecutive parts of one clip ("start": 0, 4.0, 7.5 ...): the picture
then runs on without a visible cut while each voice line stays on its own part.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

CAPTION_LOOK = {
    "karaoke": ["--animate", "pop", "--karaoke", "--max-lines", 2],
    "plain": ["--animate", "none", "--max-lines", 1, "--min-duration", 0.2],
}

SKILL = Path(os.environ.get(
    "FFMPEG_SKILL_DIR", Path.home() / ".claude/skills/ffmpeg-skill")) / "scripts"


def run(tool, *args):
    cmd = [sys.executable, str(SKILL / f"{tool}.py"), *map(str, args),
           "--overwrite", "--json-brief"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    try:
        doc = json.loads(p.stdout)
    except json.JSONDecodeError:
        doc = {}
    if p.returncode != 0 or doc.get("status") in ("failed", "error", "refused"):
        err = doc.get("error") or p.stderr.strip().splitlines()[-1:] or p.stdout[-500:]
        sys.exit(f"Failed: {tool} -> {err}")
    print(f"  {tool:8} {doc.get('summary', '')}")
    return doc


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    spec_path = Path(sys.argv[1]).resolve()
    base = spec_path.parent
    spec = json.loads(spec_path.read_text())
    if not SKILL.is_dir():
        sys.exit(f"ffmpeg-skill not found at {SKILL}; run ./setup.sh first")

    look = spec.get("caption_style", "karaoke")
    if look not in CAPTION_LOOK:
        sys.exit(f"caption_style must be one of {', '.join(CAPTION_LOOK)}, not {look!r}")

    w, h = spec.get("size", [1080, 1920])
    build = base / "build"
    build.mkdir(exist_ok=True)
    clips = []

    for i, shot in enumerate(spec["shots"], 1):
        print(f"shot {i}: {shot.get('video') or shot['image']}")
        silent = build / f"s{i:02d}_v.mp4"
        if shot.get("video"):
            part = build / f"s{i:02d}_part.mp4"
            got = run("cut", base / shot["video"], "--start", shot.get("start", 0),
                      "--duration", shot["duration"], "--accurate", "-o", part)["output_duration"]
            if got < shot["duration"] - 0.05:      # a short clip would shift every later voice and caption
                sys.exit(f"Failed: {shot['video']} gives only {got:.2f}s from {shot.get('start', 0)}s, "
                         f"shot {i} needs {shot['duration']}s")
            run("fit", part, "--aspect", f"{w}:{h}", "--fit", "crop",
                "--width", w, "--height", h, "--fps", 30, "-o", silent)
        else:
            args = [base / shot["image"], "--duration", shot["duration"],
                    "--width", w, "--height", h, "--fps", 30, "-o", silent]
            if shot.get("zoom"):
                args += ["--zoom", shot["zoom"], "--zoom-amount", shot.get("zoom_amount", 1.15)]
                if shot.get("pan"):
                    args += ["--pan", shot["pan"]]
            run("insert", *args)

        if shot.get("crop"):
            cw, ch, cx, cy = shot["crop"]
            cropped = build / f"s{i:02d}_crop.mp4"
            run("crop", silent, "--x", cx, "--y", cy, "--width", cw, "--height", ch, "-o", cropped)
            run("fit", cropped, "--width", w, "--height", h, "-o", silent)

        clip = build / f"s{i:02d}.mp4"
        if shot.get("voice"):
            run("audio", silent, "--replace", base / shot["voice"], "-o", clip)
        else:
            shutil.copy(silent, clip)
        clips.append(clip)

    print("join + captions + music")
    joined = build / "joined.mp4"
    run("join", *clips, "--transition", spec.get("transition", "none"), "-o", joined)

    current = joined
    if spec.get("cues"):
        captioned = build / "captioned.mp4"
        run("caption", current, "--text", base / spec["cues"], "--platform", "reels",
            "--bold", "--size", spec.get("caption_size", 22), "--outline", 3, "--shadow", 1,
            *CAPTION_LOOK[look], "-o", captioned)
        current = captioned

    if spec.get("song"):
        sung = build / "song.mp4"
        run("audio", current, "--replace", base / spec["song"], "-o", sung)
        current = sung

    if spec.get("music"):
        mixed = build / "mixed.mp4"
        run("audio", current, "--music", base / spec["music"], "--duck",
            "--music-volume", spec.get("music_volume", -16), "--fade-out", 1.5,
            "--stereo", "-o", mixed)
        current = mixed

    out = base / spec.get("output", "final/reel.mp4")
    out.parent.mkdir(parents=True, exist_ok=True)
    run("export", current, "--preset", "reels", "-o", out)
    run("check", out, "--platform", "reels")
    print(f"Done: {out}")


if __name__ == "__main__":
    main()
