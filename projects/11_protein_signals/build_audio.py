#!/usr/bin/env python3
"""Voice (Piper, free) + synth music + sound effects -> build/mix.wav, and build/timeline.js for anim.html.
Run from the repo root:  python3 projects/11_protein_signals/build_audio.py [--revoice]"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
SR = 44100
LEAD, GAP, SCENE_GAP, TAIL = 0.15, 0.16, 0.42, 1.5
rows = [r.split("|") for r in (HERE / "voice_lines.txt").read_text().splitlines() if r and r[0] != "#"]


# own clean-up instead of tools/piper_voice.py: its -45 dB trim ate the soft first consonants of these short lines
FX = ("highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3800:t=q:w=1.2:g=3,"
      "silenceremove=start_periods=1:start_threshold=-62dB:start_silence=0.04,"
      "areverse,silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.06,areverse,"
      "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=2")


def voice_all():
    todo = [r for r in rows if "--revoice" in sys.argv or not (HERE / f"audio/{r[0]}_narr.mp3").exists()]
    if not todo: return
    from piper import PiperVoice, SynthesisConfig
    pv = PiperVoice.load(str(Path.home() / ".piper/models/hi_IN-pratham-medium.onnx"))
    for r in todo:
        a = np.concatenate([np.concatenate([c.audio_float_array, np.zeros(int(.12 * c.sample_rate))])
                            for c in pv.synthesize(r[1], SynthesisConfig(length_scale=1.1, noise_scale=.5, noise_w_scale=.6))])
        a = a / np.abs(a).max() * .7
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(pv.config.sample_rate), "-ac", "1", "-i", "-",
                        "-af", FX, "-ar", str(SR), "-b:a", "160k", HERE / f"audio/{r[0]}_narr.mp3"],
                       input=a.astype(np.float32).tobytes(), check=True)


voice_all()


def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    return a * (.13 / np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)))


t, lines, scenes, clips = LEAD, [], [], []
prev = None
for n, _, cap in rows:
    s = int(n[0])
    if s != prev:
        if prev: t += SCENE_GAP - GAP
        scenes.append(round(t - (0.22 if prev else LEAD), 3)); prev = s
    a = load(HERE / f"audio/{n}_narr.mp3"); d = len(a) / SR
    chunks = cap.split("/"); tot = sum(len(c) for c in chunks); c0 = t; caps = []
    for c in chunks:
        c1 = c0 + d * len(c) / tot
        caps.append([round(c0, 3), round(c1, 3), c]); c0 = c1
    lines.append({"id": n, "s": round(t, 3), "e": round(t + d, 3), "caps": caps}); clips.append((t, a))
    t += d + GAP
total = round(t + TAIL, 2)
(HERE / "build").mkdir(exist_ok=True)
(HERE / "build/timeline.js").write_text("window.TL=" + json.dumps({"total": total, "scenes": scenes, "lines": lines}, ensure_ascii=False))
L = {l["id"]: l for l in lines}

N = int(total * SR); vo = np.zeros(N); mu = np.zeros(N); fx = np.zeros(N)
rng = np.random.default_rng(7)


def add(buf, at, sig, g=1.0):
    i = int(at * SR)
    if 0 <= i < N: m = min(len(sig), N - i); buf[i:i + m] += sig[:m] * g


def T(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=.5): x = T(d); f = hz(m); return (np.sin(2*np.pi*f*x) + .35*np.sin(2*np.pi*f*4*x)*np.exp(-x*22)) * np.exp(-x*7) * np.minimum(1, x*400)
def bass(m, d=.42): x = T(d); f = hz(m); return np.tanh(1.6*np.sin(2*np.pi*f*x)) * np.exp(-x*4) * np.minimum(1, x*200)
def kick(): x = T(.22); return np.sin(2*np.pi*(48*x + 55*(1-np.exp(-x*28))/28*2)) * np.exp(-x*16)
def hat(): x = T(.05); return np.diff(rng.standard_normal(len(x)+1)) * np.exp(-x*90)
def clap(): x = T(.14); return np.diff(rng.standard_normal(len(x)+1)) * np.exp(-x*32)
def pop(f=520): x = T(.13); return np.sin(2*np.pi*(f*x + f*2.2*x*x)) * np.exp(-x*26)
def whoosh(d=.45): x = T(d); n = np.convolve(rng.standard_normal(len(x)), np.ones(14)/14, "same"); return n * np.sin(np.pi*x/d)**2 * 2
def ding(): x = T(.9); return (np.sin(2*np.pi*1318*x) + .5*np.sin(2*np.pi*1976*x)) * np.exp(-x*6)
def buzz(): x = T(.28); return np.tanh(3*np.sin(2*np.pi*150*x)) * np.exp(-x*7)
def growl(): x = T(.9); return np.sin(2*np.pi*(62*x + 1.6*np.sin(2*np.pi*7*x))) * np.sin(np.pi*x/.9) * (1+.5*np.sin(2*np.pi*23*x))


for at, a in clips: add(vo, at, a)
# music: 104 bpm, C - Am - F - G, light marimba groove
b = 60 / 104; chords = [(48, [60, 64, 67, 72]), (45, [57, 60, 64, 69]), (41, [57, 60, 65, 69]), (43, [55, 59, 62, 67])]
pat = [0, 2, 1, 3, 2, 1, 3, 2]; k = 0
while k * b / 2 < total - .3:
    at = k * b / 2; root, ch = chords[(k // 8) % 4]
    add(mu, at, pluck(ch[pat[k % 8]] + 12), .30)
    if k % 8 in (0, 3, 6): add(mu, at, bass(root - 0), .34)
    if k % 4 == 0: add(mu, at, kick(), .55)
    if k % 4 == 2: add(mu, at, clap(), .10)
    if k % 2: add(mu, at, hat(), .05)
    k += 1
add(mu, total - 1.0, sum(pluck(m, 1.0) for m in (60, 64, 67, 72)), .25)
# effects on what is seen
for s in scenes[1:]: add(fx, s - .22, whoosh(), .5)
for n in range(1, 6): add(fx, L[f"{n}.1"]["s"] + .1, pop(430 + 60*n), .35)
for n in range(1, 6): add(fx, L[f"{n}.2"]["s"] + .55, buzz(), .16); add(fx, L[f"{n}.3"]["s"] + .1, ding(), .13)
add(fx, .7, growl(), .5)
add(fx, L["4.1"]["s"] + 1.0, clap(), .5); add(fx, L["4.1"]["s"] + 1.0, whoosh(.35), .8)
for i in range(5): add(fx, L["6.2"]["s"] + (L["6.2"]["e"] - L["6.2"]["s"]) * i / 5, pop(480 + 70*i), .4)
for i in range(5): add(fx, L["7.1"]["s"] + .2 + i*.16, pop(420 + 80*i), .3)
add(fx, L["7.2"]["s"] + .5, ding(), .2)
# duck the music under the voice
hop = SR // 100; act = np.array([np.abs(vo[i:i+hop]).max() > .02 for i in range(0, N, hop)], float)
act = np.convolve(act, np.ones(30)/30, "same"); duck = np.interp(np.arange(N), np.arange(len(act))*hop, 1 - .55*act)
mix = vo * 1.0 + mu * .34 * duck + fx * .55
mix = np.tanh(mix * 1.0); mix /= max(1, np.abs(mix).max() / .95)
with wave.open(str(HERE / "build/mix.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
print("total", total, "scenes", scenes)
for l in lines: print(l["id"], l["s"], l["e"])
