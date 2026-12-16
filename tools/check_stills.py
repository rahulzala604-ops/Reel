#!/usr/bin/env python3
"""Find blank bands (empty cream/white strips, inset panels) in generated stills
and write a cropped 9:16 copy next to each bad one as NAME_crop.png.

Image models sometimes leave the bottom (or top) of a 9:16 frame empty, often
when the prompt asks for "space for captions". Run this on every new set of
stills before building the reel.

Usage:
  python3 tools/check_stills.py projects/04_name/images            # report + crop
  python3 tools/check_stills.py projects/04_name/images --dry-run  # report only
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np


def size(path):
    doc = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout)
    s = doc["streams"][0]
    return s["width"], s["height"]


def gray(path, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", "format=gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(h, w).astype(np.float32)


def content_rows(img, min_band):
    """First and last row of real picture. A blank band is a run of rows from an
    edge that are each one colour AND the same colour as the edge row; a smooth
    sky gradient changes colour row by row, so it is not cut."""
    means = img.mean(axis=1)
    flat = img.std(axis=1) < 4.0
    h = len(means)
    top = 0
    while top < h and flat[top] and abs(means[top] - means[0]) < 3.0:
        top += 1
    bot = h
    while bot > top and flat[bot - 1] and abs(means[bot - 1] - means[-1]) < 3.0:
        bot -= 1
    if top < min_band * h:
        top = 0
    if h - bot < min_band * h:
        bot = h
    return top, bot


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--min-band", type=float, default=0.04,
                    help="ignore blank strips thinner than this share of the height")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    files = sorted(p for p in Path(a.folder).glob("*.png")
                   if not p.stem.endswith("_crop") and not p.stem.startswith("00_"))
    if not files:
        sys.exit("No .png stills found.")
    bad = 0
    for p in files:
        w, h = size(p)
        top, bot = content_rows(gray(p, w, h), a.min_band)
        if top == 0 and bot == h:
            print(f"OK    {p.name}")
            continue
        bad += 1
        ch = (bot - top) // 2 * 2
        cw = min(w, int(ch * 9 / 16)) // 2 * 2
        cx = (w - cw) // 2 // 2 * 2
        print(f"BAND  {p.name}: content rows {top}-{bot} of {h}"
              f" -> crop {cw}x{ch} at {cx},{top} ({cw / w:.0%} of the width kept)")
        if not a.dry_run:
            out = p.with_name(p.stem + "_crop.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-vf",
                            f"crop={cw}:{ch}:{cx}:{top},scale={w}:{h}:flags=lanczos", str(out)],
                           check=True)
            print(f"      wrote {out.name} (check it: if people are cut off, regenerate the shot)")
    print(f"{len(files)} stills, {bad} with blank bands")


if __name__ == "__main__":
    main()
