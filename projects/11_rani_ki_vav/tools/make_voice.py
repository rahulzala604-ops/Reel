"""Piper voice, one clip per line -> voice/voice.wav + voice/timestamps.json (whisper word timing).
Usage: make_voice.py [pace]"""
import json,subprocess,sys,difflib,re,wave
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B.parent.parent/"tools"))
from piper_voice import FX,MODELS
pace=float(sys.argv[1]) if len(sys.argv)>1 else 1.25
SR=48000; GAP=.5; SECT={5,12,22,29,35}; BREATH=1.2; LEAD=.6; TAIL=3.5
hi=[l for l in (B/"script/narration_hi.txt").read_text().splitlines() if l.strip()]
ro=[l.strip() for l in (B/"script/script_roman.md").read_text().splitlines() if l.strip() and l[0]!="#"]
assert len(hi)==len(ro)
V=B/"build/v"; V.mkdir(parents=True,exist_ok=True)
def syn(i):
    raw,o=V/f"{i:02d}r.wav",V/f"{i:02d}.wav"
    subprocess.run([sys.executable,"-W","ignore","-m","piper","-m",str(MODELS/"hi_IN-pratham-medium.onnx"),"-f",str(raw),"--length-scale",str(pace)],input=hi[i],text=True,check=True,capture_output=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",FX,"-ar",str(SR),"-ac","1","-c:a","pcm_s16le",o],check=True)
with ThreadPoolExecutor(4) as p: list(p.map(syn,range(len(hi))))
def rd(p):
    w=wave.open(str(p)); return np.frombuffer(w.readframes(w.getnframes()),np.int16)
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
n=lambda s:re.sub(r"[^\w\u0900-\u097f]","",s).replace("़","")
t=LEAD; au=[np.zeros(int(LEAD*SR),np.int16)]; out=[]; bad=0; tot=0
for i,(h,r) in enumerate(zip(hi,ro)):
    a=rd(V/f"{i:02d}.wav"); d=len(a)/SR; H=h.split(); R=r.split()
    seg,_=m.transcribe(str(V/f"{i:02d}.wav"),language="hi",word_timestamps=True,beam_size=1)
    W=[w for s in seg for w in s.words]
    # estimate from letter counts, then pin words whisper recognised
    c=np.cumsum([0]+[len(n(x))+1.5 for x in H]); st=list(c[:-1]/c[-1]*d); pin={0:0.}
    ww=[n(w.word) for w in W]; used=0
    for j,x in enumerate(H):
        cand=[k for k in range(used,len(ww)) if abs(W[k].start-st[j])<1.0 and difflib.SequenceMatcher(None,n(x),ww[k]).ratio()>.6]
        if cand: pin.setdefault(j,W[cand[0]].start); used=cand[0]+1
        else: bad+=1
        tot+=1
    ks=sorted(pin); est=st[:]
    xs=[est[k] for k in ks]+[d]; ys=list(np.maximum.accumulate([pin[k] for k in ks]))+[d]
    st=list(np.interp(est,xs,ys))
    out.append(dict(i=i,start=round(t,3),end=round(t+d,3),text=r,words=[dict(w=R[j],s=round(t+st[j],3)) for j in range(len(R))]))
    g=int((GAP+(BREATH if i in SECT else 0))*SR)
    au+=[a,np.zeros(g,np.int16)]; t+=(len(a)+g)/SR
au.append(np.zeros(int(TAIL*SR),np.int16)); x=np.concatenate(au)
w=wave.open(str(B/"voice/voice.wav"),"wb"); w.setparams((1,2,SR,0,"NONE","")); w.writeframes(x.tobytes()); w.close()
json.dump(dict(duration=len(x)/SR,lines=out),open(B/"voice/timestamps.json","w"),ensure_ascii=False,indent=1)
print("duration",len(x)/SR,"unmatched",bad,"/",tot)
for l in out: print(l["i"],l["start"],round(l["end"]-l["start"],2),l["text"][:50])
