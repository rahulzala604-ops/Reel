"""Piper voices for all three speakers + timeline.json (caption words and mouth levels). Free, offline."""
import json, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
H = Path(__file__).parent; M = Path.home()/".piper/models"; SR = 44100; TAIL = 1.6
# voice, length scale, pitch factor, extra filter
SPK = {"gappu": ("hi_IN-rohan-medium", 1.0, 0.86, "equalizer=f=220:t=q:w=1:g=3"),
       "kaalu": ("hi_IN-pratham-medium", 1.08, 1.17, "equalizer=f=2600:t=q:w=1:g=3"),
       "narr": ("hi_IN-pratham-medium", 1.04, 0.95, "equalizer=f=160:t=q:w=1:g=3,aecho=0.8:0.5:35:0.1")}
TRIM = "silenceremove=start_periods=1:start_threshold=-45dB"
rows = [l.split("|") for l in (H/"voice_lines.txt").read_text().splitlines() if l and l[0] != "#"]
def make(r):
    n, spk, _, text, _ = r; v, ls, p, fx = SPK[spk]
    raw, dst = H/f"build/raw/{n}.wav", H/f"audio/{n}.wav"
    subprocess.run([sys.executable, "-m", "piper", "-m", str(M/f"{v}.onnx"), "-f", str(raw), "--length-scale", str(ls),
                    "--sentence-silence", "0.22"], input=text, text=True, check=True, capture_output=True)
    sr = wave.open(str(raw)).getframerate()
    af = f"asetrate={sr*p},aresample={SR},atempo={1/p:.4f},highpass=f=70,{fx},acompressor=threshold=-20dB:ratio=3:makeup=2,{TRIM},areverse,{TRIM},areverse,loudnorm=I=-16:TP=-2"
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(raw),"-af",af,"-ar",str(SR),"-ac","1",str(dst)], check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(make, rows))
t = 0; out = []; bufs = []
for n, spk, gap, _, cap in rows:
    a = np.frombuffer(wave.open(str(H/f"audio/{n}.wav")).readframes(10**9), np.int16)/32768
    t += float(gap); d = len(a)/SR; bufs.append((int(t*SR), a))
    k = SR//30; lv = [float(np.sqrt(np.mean(a[i:i+k]**2))) for i in range(0, len(a), k)]; m = np.percentile(lv, 95)
    # word times: share the voiced time by letter count, so pauses between sentences do not shift captions
    voiced = np.array([x > m*0.12 for x in lv], float) + 0.02; cum = np.cumsum(voiced)/voiced.sum()
    w = cap.split(); L = np.cumsum([0]+[len(x.strip(",.!?"))+1.2 for x in w]); L = L/L[-1]
    ts = [float(np.interp(x, np.r_[0, cum], np.arange(len(cum)+1)/30)) for x in L]
    out.append(dict(id=n, spk=spk, start=round(t,3), end=round(t+d,3), mouth=[round(min(1,x/m),2) for x in lv],
                    words=[[x, round(t+ts[i],3), round(t+ts[i+1],3)] for i, x in enumerate(w)]))
    t += d
total = t+TAIL; mix = np.zeros(int(total*SR)+SR)
for s, a in bufs: mix[s:s+len(a)] += a
mix = mix[:int(total*SR)]
w = wave.open(str(H/"build/voice.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(total=total, lines=out), open(H/"build/timeline.json","w"), ensure_ascii=False)
for l in out: print(l["id"], l["spk"], l["start"], l["end"])
print("total", round(total,2))
