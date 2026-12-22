"""Original noir-style backing track + sound effects made with numpy, mixed under the voices."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
H=Path(__file__).parent; SR=44100; D=json.load(open(H/"build/timeline.json")); N=int(D["total"]*SR); L={l["id"]:l for l in D["lines"]}
rng=np.random.default_rng(3); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3)
def add(b,t,x,v):
    i=int(max(t,0)*SR)
    if i<N: b[i:i+len(x)]+=x[:len(b)-i]*v
def T(d): return np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=1.2,dec=4): t=T(d); f=hz(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*dec*k**.7)/k for k in range(1,7))*np.minimum(1,t*200)
def noise(d,lo,hi):
    n=int(d*SR); X=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); X[(f<lo)|(f>hi)]=0; x=np.fft.irfft(X,n); return x/np.abs(x).max()
hat=noise(.07,6000,14000)*np.exp(-T(.07)*60); brush=noise(.22,1800,8000)*np.exp(-T(.22)*16)
snap=noise(.09,1200,3500)*np.exp(-T(.09)*70)
beat=60/104; bars=[(45,[57,60,64]),(43,[55,59,62]),(41,[53,57,60]),(40,[52,56,62])]  # Am G F E7
b=0
while b*4*beat<D["total"]:
    root,ch=bars[b%4]; t0=b*4*beat
    for i,m in enumerate([root,root+7,root+12,root+10 if b%4<3 else root+8]): add(mus,t0+i*beat,pluck(m-12,.9,3.2),.5)
    for i in range(4):
        add(mus,t0+i*beat,hat,.05); add(mus,t0+(i+.66)*beat,hat,.035)
        if i%2: add(mus,t0+i*beat,brush,.10); add(mus,t0+i*beat,snap,.10)
    for m in ch: add(mus,t0+1.66*beat,pluck(m+12,.5,9),.10); add(mus,t0+3*beat,pluck(m+12,.4,10),.08)
    if b%2: 
        for i,m in enumerate([ch[2]+12,ch[1]+12,ch[0]+12]): add(mus,t0+(2+i*.66)*beat,pluck(m+12,.8,5),.07)
    b+=1
# --- effects, timed from the same shot starts the pictures use
st={}; prev=None
for l in D["lines"]: st[l["id"]]=max(prev["end"]+.05,l["start"]-.25) if prev else 0; prev=l
end=lambda n: st.get(f"{int(n)+1:02d}",D["total"]); dur=lambda n:end(n)-st[n]
whoosh=noise(.35,400,5000)*np.sin(np.pi*T(.35)/.35)**2
t=T(.35); thud=np.sin(2*np.pi*(55+90*np.exp(-t*30))*t)*np.exp(-t*12)+noise(.35,200,2500)*np.exp(-t*50)*.4
t=T(.12); pop=np.sin(2*np.pi*(380+2600*t)*t)*np.exp(-t*30)
t=T(.5); ding=(np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*2637*t))*np.exp(-t*7)
chop=noise(.16,300,4000)*np.exp(-T(.16)*35)+.6*thud[:int(.16*SR)]
for n in ["05","08","10","12","13","15"]: add(fx,st[n]-.12,whoosh,.22)
add(fx,.7,pop,.25); add(fx,end("04")-1.0,thud,.5)
for i in range(9): add(fx,st["05"]+i/9*dur("05")*.75+.28,thud,.16)
for i in range(2): add(fx,st["06"]+(i+.55)/1.6,chop,.45)
add(fx,st["06"]+dur("06")*.6+.7,thud,.6); add(fx,st["07"]+1.0,ding,.22); add(fx,st["08"]+2.1,pop,.4)
for i in range(3): add(fx,st["09"]+dur("09")*.42+(i+.95)*.42,pop,.3)
add(fx,st["10"]+.1,thud,.35); add(fx,st["10"]+1.55,thud,.4); h=dur("11")*.46; add(fx,st["11"]+h+(dur("11")-h)*.5+.15,thud,.7)
add(fx,st["12"]+dur("12")*.55,thud,.6); add(fx,st["13"]+dur("13")*.42+.8,thud,.3)
add(fx,st["14"]+1.5,whoosh,.25)
for i in range(7): add(fx,st["14"]+dur("14")*.46+i*.18,pop,.14)
add(fx,L["16"]["end"]+.15,thud,.7)
def save(x,p):
    w=wave.open(str(p),"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x[:N],-1,1)*32767).astype(np.int16).tobytes())
mus=mus/np.abs(mus).max()*.7; mus[N-int(.8*SR):N]*=np.linspace(1,0,int(.8*SR)); save(mus,H/"audio/music.wav"); save(fx,H/"build/fx.wav")
subprocess.run(["ffmpeg","-v","error","-y","-i",H/"build/voice.wav","-i",H/"audio/music.wav","-i",H/"build/fx.wav","-filter_complex",
 "[0]asplit[v][k];[1]volume=0.34[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[d];[v][d][2]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100[o]","-map","[o]","-ac","2",H/"build/mix.wav"],check=True)
