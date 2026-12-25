#!/usr/bin/env python3
"""Join a rendered 3D story: smooth + upscale the shots, voice, effects, score, word-highlight captions, title cards.
  python3 tools/finish_story.py projects/NN     (needs build/v_*.mp4 from render_story.py and projects/NN/edit.py)
Captions are timed from the voice itself: pauses in the audio are matched to the sentence ends in captions.txt.
The last steps (caption burn, ducked music, export, check) run through ffmpeg-skill."""
import importlib.util, json, re, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent)); import story_sound as SS
P = Path(sys.argv[1]).resolve(); B = P / "build"; FF = Path.home() / ".claude/skills/ffmpeg-skill/scripts"; LEAD = .12
sp = importlib.util.spec_from_file_location("edit", P / "edit.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
T = json.loads((P / "timing.json").read_text()); names = sorted(T); st, t = {}, 0.
for n in names: st[n] = t; t += T[n]
total = t; FPS = 24
def sh(*a): subprocess.run([str(x) for x in a], check=True)
def skill(tool, *a):
    r = subprocess.run([sys.executable, str(FF / f"{tool}.py"), *map(str, a), "--overwrite", "--json-brief"], capture_output=True, text=True); print(tool, (r.stdout.strip() or r.stderr)[-600:])
    if r.returncode: sys.exit(1)

# ---- picture
def vid(n):
    o = B / f"u_{n}.mp4"; src = B / f"v_{n}.mp4"
    if o.exists() and o.stat().st_mtime > src.stat().st_mtime: return
    extra = getattr(E, "FX", {}).get(n, "")
    vf = (f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=fdiff:scd_threshold=6," if n not in getattr(E, "NO_INTERP", ()) else f"fps={FPS},") + \
        "scale=1080:1920:flags=lanczos,setsar=1,unsharp=5:5:0.55:3:3:0,format=gbrp,split[a][b];[b]scale=270:480,gblur=9,scale=1080:1920,setsar=1,curves=all='0/0 0.55/0 1/0.55'[g];[a][g]blend=all_mode=screen:all_opacity=0.45,format=yuv420p," + \
        "vignette=PI/9,eq=saturation=1.10:contrast=1.02:gamma=1.16,noise=alls=2:allf=t" + extra + f",format=yuv420p,tpad=stop_mode=clone:stop_duration=0.5,trim=duration={T[n]:.4f},setpts=PTS-STARTPTS"
    sh("ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", vf, "-r", FPS, "-an", "-c:v", "libx264", "-crf", 15, "-preset", "veryfast", o)
with ThreadPoolExecutor(3) as ex: list(ex.map(vid, names))
(B / "list.txt").write_text("".join(f"file 'u_{n}.mp4'\n" for n in names))
sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", B / "list.txt", "-c", "copy", B / "pic.mp4")

# ---- voice + word times
SR = 48000; voice = np.zeros(int((total + 1) * SR)); caps = {r.split("|", 1)[0].strip(): r.split("|", 1)[1].strip() for r in (P / "captions.txt").read_text().splitlines() if "|" in r}; words = []
for n in names:
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(P / f"audio/{n}_narr.mp3"), "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"]), np.float32)
    a = int((st[n] + LEAD) * SR); voice[a:a + len(x)] += x
    h = SR // 100; e = np.sqrt([np.mean(x[i:i + h] ** 2) for i in range(0, len(x) - h, h)]); q = e < max(.012, .06 * np.percentile(e, 95)); gaps, i = [], 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if i > 5 and j < len(q) - 3 and j - i >= 6: gaps.append((i / 100, j / 100))
            i = j
        else: i += 1
    parts = [s.split() for s in re.findall(r"[^/]+", caps[n])]                       # "/" = spoken pause
    L = [sum(len(w) + 1.5 for w in p) for p in parts]; dur = len(x) / SR; cum = np.cumsum(L) / sum(L) * dur; best = None
    k = len(parts) - 1                                                                # choose k gaps, in order, near the expected times and long
    if k and len(gaps) >= k:
        D = {(-1, -1): (0., [])}
        for pi_ in range(k):
            N = {}
            for (a_, g), (c, path) in D.items():
                for gi in range(g + 1, len(gaps)):
                    s, z = gaps[gi]; cost = c + abs((s + z) / 2 - cum[pi_]) - 1.6 * min(.45, z - s)
                    if (pi_, gi) not in N or N[(pi_, gi)][0] > cost: N[(pi_, gi)] = (cost, path + [gi])
            D = N
        best = [gaps[i] for i in min(D.values(), key=lambda v: v[0])[1]]
    else: best = [(c, c) for c in cum[:-1]]
    edges = [0.] + [v for g in best for v in g] + [dur]
    for pi_, p in enumerate(parts):
        s, z = edges[2 * pi_], edges[2 * pi_ + 1]; W = [len(w) + 1.5 for w in p]; c = 0.
        for w, l in zip(p, W): words.append([st[n] + LEAD + s + (z - s) * c / sum(W), st[n] + LEAD + s + (z - s) * (c + l) / sum(W), w, (n, pi_)]); c += l
# ---- captions (ASS): 2-4 words at a time, spoken word highlighted
def ts(x): x = max(0, x); return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
groups, g = [], []
for w in words:
    if g and (w[3] != g[-1][3] or len(g) >= 4 or sum(len(v[2]) + 1 for v in g) + len(w[2]) > 19): groups.append(g); g = []
    g.append(w)
groups.append(g); ev = []
for gi, g in enumerate(groups):
    end = min(g[-1][1] + .25, groups[gi + 1][0][0] if gi + 1 < len(groups) else total)
    for i, w in enumerate(g):
        a, b = w[0], g[i + 1][0] if i + 1 < len(g) else end
        tx = " ".join(("{\\c&H00D7FF&\\fscx108\\fscy108}" + v[2].upper() + "{\\c&HFFFFFF&\\fscx100\\fscy100}") if j == i else v[2].upper() for j, v in enumerate(g))
        ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{'{\\fad(60,0)}' if i == 0 else ''}{tx}")
for n, a, b, style, tx in E.CARDS:
    b = T[n] if b is None else b; pop = "{\\fad(80,120)\\fscx70\\fscy70\\t(0,120,\\fscx106\\fscy106)\\t(120,200,\\fscx100\\fscy100)}" if style in ("Card", "Big") else ""
    ev.append(f"Dialogue: 2,{ts(st[n] + a)},{ts(st[n] + b)},{style},,0,0,0,,{pop}{tx}")
for n, a, b, v0, v1, fmt in getattr(E, "COUNT", []):
    k = max(1, int((b - a) * 8))
    for i in range(k): ev.append(f"Dialogue: 2,{ts(st[n] + a + (b - a) * i / k)},{ts(st[n] + a + (b - a) * (i + 1) / k)},Num,,0,0,0,,{fmt.format(round(v0 + (v1 - v0) * i / max(1, k - 1)))}")
F = "Noto Sans Black"
(B / "cap.ass").write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,{F},76,&HFFFFFF,&HFFFFFF,&H000000,&H80000000,0,0,0,0,100,100,0,0,1,7,3,2,90,120,470,1
Style: Card,{F},66,&HFFFFFF,&HFFFFFF,{E.BOX},{E.BOX},0,0,0,0,100,100,1,0,3,20,0,8,70,70,250,1
Style: Big,{F},190,&H00D7FF,&HFFFFFF,&H000000,&H80000000,0,0,0,0,100,100,0,0,1,12,5,8,40,40,330,1
Style: Num,{F},110,&H00D7FF,&HFFFFFF,&H000000,&H80000000,0,0,0,0,100,100,0,0,1,9,4,8,40,40,370,1
Style: Small,{F},32,&HF0F0F0,&HFFFFFF,&H000000,&H80000000,0,0,0,0,100,100,1,0,1,3,1,7,60,60,190,1
Style: Cam,Noto Sans Mono,44,&HFFFFFF,&HFFFFFF,&H000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,0,7,70,70,360,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
""" + "\n".join(ev) + "\n")

# ---- sound
def wav(p, x):
    x = np.clip(x if x.ndim == 2 else np.stack([x, x], 1), -1, 1)
    with wave.open(str(p), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
fx = SS.effects([(st[c[0]] + c[1], *c[2:]) for c in E.SFX], total); v = voice[:len(fx)]; k = int(.12 * SR); lev = np.convolve(np.abs(v), np.ones(k) / k, "same"); duck = 1 - .45 * np.clip(lev / .05, 0, 1)
mix_ = v[:, None] * .95 + fx * duck[:, None] * .60; wav(B / "voice_fx.wav", mix_ / max(1, np.abs(mix_).max() / .97))
wav(B / "score.wav", SS.score(E.MUSIC[0], total, [st[n] + d for n, d in E.MUSIC[1]]))
sh("ffmpeg", "-v", "error", "-y", "-i", B / "pic.mp4", "-i", B / "voice_fx.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", B / "a.mp4")
skill("audio", B / "a.mp4", "--music", B / "score.wav", "--duck", "--music-volume", -15, "--stereo", "-o", B / "b.mp4")
skill("caption", B / "b.mp4", "--ass", B / "cap.ass", "-o", B / "c.mp4")
out = P / "final" / E.OUT; out.parent.mkdir(exist_ok=True); skill("export", B / "c.mp4", "--preset", "reels", "-o", B / "d.mp4")
sh("ffmpeg", "-v", "error", "-y", "-i", B / "d.mp4", "-c:v", "libx264", "-preset", "medium", "-crf", 21, "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out); skill("check", out, "--platform", "reels"); print("Done:", out, f"{total:.1f}s")
