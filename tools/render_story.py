#!/usr/bin/env python3
"""Render a story's 3D shots with Blender Cycles on the CPU.
  python3 tools/render_story.py projects/NN --still 01:0.5,2.0 [--shot 02:1.0] [--size 360x640]   # contact stills
  python3 tools/render_story.py projects/NN [--only 01,02] [--fps 15] [--size 576x1024]            # frames -> build/v_NN.mp4
Shot lengths come from projects/NN/timing.json. Finished shots and frames are skipped, so it can resume."""
import argparse, importlib.util, json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import bpy, blender_kit as K

ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("--still"); ap.add_argument("--only")
ap.add_argument("--fps", type=int, default=12); ap.add_argument("--size", default="540x960"); ap.add_argument("--spp", type=int, default=3)
ap.add_argument("--threads", type=int, default=0)
a = ap.parse_args(); P = Path(a.proj).resolve(); W, H = map(int, a.size.split("x"))
sp = importlib.util.spec_from_file_location("scene", P / "scene.py"); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
T = json.loads((P / "timing.json").read_text()); B = P / "build"; B.mkdir(exist_ok=True)


def setup():
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; c = sc.cycles; c.device = "CPU"; c.samples = a.spp
    c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.use_adaptive_sampling = False
    c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.light_sampling_threshold = .05; c.transmission_bounces = 2; c.transparent_max_bounces = 20
    c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False
    sc.render.use_persistent_data = True; sc.render.resolution_x = W; sc.render.resolution_y = H
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.compression = 15
    if a.threads: sc.render.threads_mode = "FIXED"; sc.render.threads = a.threads
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = .55
    return sc


def shoot(sc, path):
    fd = os.dup(1); nul = os.open(os.devnull, os.O_WRONLY); os.dup2(nul, 1)
    sc.render.filepath = str(path)
    try: bpy.ops.render.render(write_still=True)
    finally: os.dup2(fd, 1); os.close(fd); os.close(nul)


if a.still:
    out = B / "stills"; out.mkdir(exist_ok=True)
    for grp in a.still.split(";"):
        n, ts = grp.split(":"); up = S.SHOTS[n](T[n]); sc = setup()
        for t in ts.split(","):
            t0 = time.time(); up(float(t)); shoot(sc, out / f"{n}_{float(t):05.2f}.png"); print(n, t, f"{time.time() - t0:.1f}s", flush=True)
else:
    for n in (a.only.split(",") if a.only else S.SHOTS):
        dst = B / f"v_{n}.mp4"
        if dst.exists(): continue
        fr = B / f"f_{n}"; fr.mkdir(exist_ok=True); N = round(T[n] * a.fps); up = S.SHOTS[n](T[n]); sc = setup(); t0 = time.time()
        for i in range(N):
            p = fr / f"{i:04d}.png"
            if p.exists() and p.stat().st_size > 1000: continue
            up(i / a.fps); shoot(sc, p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(a.fps), "-i", str(fr / "%04d.png"), "-c:v", "libx264", "-crf", "8",
                        "-preset", "fast", "-pix_fmt", "yuv420p", str(dst)], check=True)
        print(f"{P.name} shot {n}: {N} frames in {time.time() - t0:.0f}s", flush=True)
