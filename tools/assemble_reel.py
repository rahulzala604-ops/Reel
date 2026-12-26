#!/usr/bin/env python3
"""Assemble a vertical reel from still images, voice lines, captions and music.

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
  "shots": [
    {"image": "images/01.png", "duration": 6.6, "voice": "audio/01.mp3",
     "zoom": "in", "zoom_amount": 1.12, "pan": null,
     "crop": [846, 1504, 0, 300]},          # optional W,H,X,Y on the 1080x1920 frame
    {"video": "film3d/film_silent.mp4", "start": 4.118, "duration": 1.637,
     "voice": "audio/02.mp3"}               # or a slice of a rendered video instead of a still
  ]
}
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# ffmpeg-skill 5.x is one command; versions before that were Python files in scripts/
SKILL = Path(os.environ.get(
    "FFMPEG_SKILL_DIR", Path.home() / ".claude/skills/ffmpeg-skill")) / "scripts"
CLI = ["ffmpeg-skill"] if shutil.which("ffmpeg-skill") else ["npx", "-y", "ffmpeg-skill"]


def run(tool, *args):
    script = SKILL / f"{tool}.py"
    cmd = [*([sys.executable, str(script)] if script.exists() else [*CLI, tool]), *map(str, args),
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
    if not SKILL.is_dir() and not shutil.which(CLI[0]):
        sys.exit("ffmpeg-skill not found: install Node.js (for npx) or run ./setup.sh first")

    w, h = spec.get("size", [1080, 1920])
    build = base / "build"
    build.mkdir(exist_ok=True)
    clips = []

    for i, shot in enumerate(spec["shots"], 1):
        print(f"shot {i}: {shot.get('image') or shot.get('video')}")
        silent = build / f"s{i:02d}_v.mp4"
        if shot.get("video"):
            print(f"  video    {shot['video']} @ {shot.get('start', 0)}s")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(shot.get("start", 0)), "-i", str(base / shot["video"]),
                            "-t", str(shot["duration"]), "-an", "-vf", f"scale={w}:{h},fps=30,tpad=stop_mode=clone:stop_duration=1",
                            "-t", str(shot["duration"]), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(silent)], check=True)
            clip = build / f"s{i:02d}.mp4"
            if shot.get("voice"):
                run("audio", silent, "--replace", base / shot["voice"], "-o", clip)
            else:
                shutil.copy(silent, clip)
            clips.append(clip)
            continue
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
            "--animate", "pop", "--karaoke", "--max-lines", 2, "-o", captioned)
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
