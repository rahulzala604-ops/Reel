"""python3 anim/takes.py TOPIC [rounds] : listen to every voice line with Whisper, make new takes of unclear ones, keep the clearest.

Needs `pip install faster-whisper`. Prints the lines that are still below 0.9, so a person can check or reword them."""
import difflib,json,os,re,shutil,subprocess,sys,wave
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
T=sys.argv[1]; ROUNDS=int(sys.argv[2]) if len(sys.argv)>2 else 3; A=Path(f'audio/{T}'); m=WhisperModel('small',compute_type='int8',cpu_threads=1)
src=open('anim/audio.py').read().split('def synth')[0]; sys.argv=['x',T]; exec(src)      # same rows and text rules as the build
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('&','and'))
def load(f): w=wave.open(str(f)); return (np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768).astype(np.float32)[::3]    # 48 -> 16 kHz
def hear(ids):   # several lines in one 28 s window: Whisper costs the same for 2 s and 30 s
    packs=[];cur=[];n=0
    for i in ids:
        a=load(A/f'{i:02d}.wav')
        if cur and n+len(a)+16000>28*16000: packs.append(cur);cur=[];n=0
        cur.append((i,n,a));n+=len(a)+16000
    if cur: packs.append(cur)
    out={}
    for p in packs:
        x=np.concatenate([np.concatenate([a,np.zeros(16000,np.float32)]) for _,_,a in p])
        for i,_,_ in p: out[i]=''
        for g in m.transcribe(x,language='en',beam_size=2,word_timestamps=True,condition_on_previous_text=False)[0]:
            for w in g.words:
                t=(w.start+w.end)/2*16000; i=min(p,key=lambda q:0 if q[1]-8000<=t<q[1]+len(q[2])+8000 else abs(t-q[1]))[0]; out[i]+=w.word
    return out
def score(i,h): t=rows[i-1][1]; return max(difflib.SequenceMatcher(None,norm(v),norm(h)).ratio() for v in (spoken(t),shown(t).replace(' / ',' ')))
R=json.loads((A/'takes.json').read_text()) if (A/'takes.json').exists() else {}
txt=lambda i:spoken(rows[i-1][1])
todo=[i for i in range(1,len(rows)+1) if R.get(str(i),[0,'',''])[2]!=txt(i)]
for i,h in hear(todo).items(): R[str(i)]=[round(score(i,h),3),h.strip(),txt(i)]
for k in range(ROUNDS):
    bad=[i for i in range(1,len(rows)+1) if R[str(i)][0]<.93]
    if not bad: break
    for i in bad: shutil.move(A/f'{i:02d}.wav',A/f'{i:02d}.best')
    subprocess.run([sys.executable,'anim/audio.py',T],env={**os.environ,'REUSE':'1','ONLY_VOICE':'1','JOBS':'1'},check=True)
    for i,h in hear(bad).items():
        s=round(score(i,h),3)
        if s>R[str(i)][0]: R[str(i)]=[s,h.strip(),txt(i)]; (A/f'{i:02d}.best').unlink()
        else: shutil.move(A/f'{i:02d}.best',A/f'{i:02d}.wav')
(A/'takes.json').write_text(json.dumps(R,indent=0))
for i in range(1,len(rows)+1):
    if R[str(i)][0]<.93: print(T,i,R[str(i)][0],'|',R[str(i)][1],'|',txt(i),flush=True)
