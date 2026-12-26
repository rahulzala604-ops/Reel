#!/usr/bin/env python3
"""Renders scenes.html to clips/2d_film.mp4 (30 s, silent), several browser pages at once.
  python3 cartoon2d/render.py            the film
  python3 cartoon2d/render.py 1:2.0 5:3.6 ...   only these clip:second frames, as one sheet (build/sheet.png)"""
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
P = HERE.parent
LEN = [4, 4, 4, 4, 6, 4, 4]
FPS, WORKERS = 30, 4


def shoot(job):
    frames, out = job
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto((HERE / "scenes.html").as_uri())
        for n, clip, t in frames:
            pg.evaluate("([c,t])=>draw(c,t)", [clip, t])
            pg.screenshot(path=f"{out}/{n:04d}.jpg", type="jpeg", quality=95)
        b.close()
    return errs


def main():
    asked = [a.split(":") for a in sys.argv[1:]]
    frames = [(c, float(t)) for c, t in asked] if asked else [
        (i, k / FPS) for i, d in enumerate(LEN, 1) for k in range(d * FPS)]
    frames = [(n, int(c), t) for n, (c, t) in enumerate(frames)]
    with tempfile.TemporaryDirectory() as td:
        with ProcessPoolExecutor(WORKERS) as ex:
            errs = sum(ex.map(shoot, [(frames[i::WORKERS], td) for i in range(WORKERS) if frames[i::WORKERS]]), [])
        if errs:
            sys.exit("page error: " + errs[0])
        if asked:
            ims = [Image.open(f"{td}/{n:04d}.jpg").resize((405, 720)) for n, *_ in frames]
            sheet = Image.new("RGB", (405 * min(4, len(ims)), 720 * ((len(ims) + 3) // 4)))
            for i, im in enumerate(ims):
                sheet.paste(im, (405 * (i % 4), 720 * (i // 4)))
            (P / "build").mkdir(exist_ok=True)
            sheet.save(P / "build/sheet.png")
            return
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{td}/%04d.jpg", "-c:v", "libx264",
                        "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", str(P / "clips/2d_film.mp4")], check=True)
    print("clips/2d_film.mp4", len(frames), "frames")


if __name__ == "__main__":
    main()
