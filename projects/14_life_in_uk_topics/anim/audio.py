"""python3 anim/audio.py TOPIC : Piper voices -> audio/TOPIC/NN.wav, build/TOPIC/mix.wav and build/TOPIC/timeline.js

Text syntax: ' / ' = new caption, CAPITALS = highlighted word, {caption|spoken} when the two differ."""
import json,os,re,subprocess,sys,wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
SR=48000; FPS=30; T=sys.argv[1]; D0=json.load(open(f'topics/{T}.json')); Path(f'audio/{T}').mkdir(parents=True,exist_ok=True); Path(f'build/{T}').mkdir(parents=True,exist_ok=True)
M=Path.home()/'.piper/models'
VO={'R':('en_US-joe-medium','0.98',1.07),'C':('en_GB-northern_english_male-medium','1.08',.96)}   # model, pace, pitch
KEEP={"UK","PM","MP","U","K"}
spoken=lambda s:re.sub(r"\b[A-Z][A-Z']+\b",lambda m:m[0] if m[0] in KEEP else m[0].capitalize(),re.sub(r'\{[^|]*\|([^}]*)\}',r'\1',s).replace(' / ',' ')).replace("'S","'s")
shown=lambda s:re.sub(r'\{([^|]*)\|[^}]*\}',r'\1',s)
rows=[('R',D0['intro'][0]),('C',D0['intro'][1])]
for q in D0['q']: rows+=[('C',q['ask']),('R',q['say']),('C',q['why'])]
half=D0.get('half'); rapid=D0.get('rapid',[]); nq=len(D0['q']); HALF=RAP=0; Q=[]
if half:   # long videos: half-time break after question nq/2, and a fast round before the end if the topic has one
    rows=rows[:2]
    for i,q in enumerate(D0['q']):
        if i==nq//2: HALF=len(rows)+1; rows+=[('R',half[0]),('C',half[1])]
        Q.append((len(rows)+1,len(rows)+2,len(rows)+3)); rows+=[('C',q['ask']),('R',q['say']),('C',q['why'])]
    if rapid: RAP=len(rows)+1; rows.append(('C',D0['rapid_intro']))
    for y,e,*_ in rapid: rows+=[('C',y),('R',e)]
else: Q=[(3+3*i,4+3*i,5+3*i) for i in range(nq)]
END=len(rows)+1
rows+=[('R',D0['outro'][0]),('C',D0['outro'][1])]
def synth(a):
    i,(s,t)=a; m,p,pit=VO[s]; raw=f'build/{T}/r{i:02d}.wav'; out=f'audio/{T}/{i:02d}.wav'
    txt=Path(f'audio/{T}/{i:02d}.txt')
    if os.environ.get('REUSE') and Path(out).exists() and (not txt.exists() or txt.read_text()==spoken(t)): w=wave.open(out); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768   # only a changed line, or one whose NN.wav was deleted, is made again
    subprocess.run([sys.executable,'-m','piper','-m',str(M/f'{m}.onnx'),'-f',raw,'--length-scale',p,'--sentence-silence','0.28'],input=spoken(t),text=True,check=True,capture_output=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',f'asetrate={int(22050*pit)},aresample={SR},atempo={1/pit:.4f},highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=4000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=2,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-2:LRA=9','-ar',str(SR),'-ac','1',out],check=True); txt.write_text(spoken(t))
    w=wave.open(out); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
A=list(ThreadPoolExecutor(int(os.environ.get('JOBS',4))).map(synth,enumerate(rows,1)))
if os.environ.get('ONLY_VOICE'): sys.exit()
THINK=D0.get('think',2.4)
GAP={q:.55 for q,_,_ in Q}|{a:THINK for _,a,_ in Q}|{e:.3 for _,_,e in Q}|{END:.5,END+1:.3}|({HALF:.5}|({RAP:.5} if rapid else {})|{RAP+1+2*i:1.0 for i in range(len(rapid))}|{RAP+2+2*i:1.3 for i in range(len(rapid))} if half else {})
t=.25; PQ=.4; tl=[]; V=[]
for i,((s,txt),a) in enumerate(zip(rows,A),1):
    t+=GAP.get(i,.15); h=SR//FPS
    if D0.get('wide') and any(i==x[0] for x in Q): t=max(t,PQ+10.2); PQ=t   # YouTube wants every chapter, the start too, to last 10 s
    env=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a),h)]); env=env/np.percentile(env,95)
    v=np.cumsum(env>.12)/max(1,(env>.12).sum()); at=lambda f:float(np.searchsorted(v,f)/FPS)
    words=shown(txt).split(); size=lambda w:len(w)*(2 if re.search(r'\d',w) else 1)+1+3*(w[-1] in '.!?')   # digits and stops take longer to say
    tot=sum(size(w) for w in words if w!='/'); c=0; ch=[[]]
    for w in words:
        if w=='/': ch.append([]); continue
        ch[-1].append([w,round(t+at(c/tot),3)]); c+=size(w)
    tl.append(dict(n=i,s=s,t0=round(t,3),t1=round(t+len(a)/SR,3),env=[round(float(min(1,e)),2) for e in env],caps=ch)); V.append((t,a)); t+=len(a)/SR
D=t+2.6; N=int(D*SR); voice=np.zeros(N)
for s,a in V: k=int(s*SR); voice[k:k+len(a)]+=a
L={x['n']:x for x in tl}; rng=np.random.default_rng(3); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3)
def put(b,s,a): k=int(s*SR); b[k:k+len(a)]+=a[:len(b)-k]
def pluck(f,d=.9,g=.3):
    x=np.arange(int(d*SR))/SR; return g*np.exp(-5*x)*(np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-6*x)+.2*np.sin(6*np.pi*f*x)*np.exp(-12*x))*np.minimum(1,x*400)
m=lambda k:440*2**((k-69)/12); B=60/D0['bpm']; K=D0['key']; b=0
CH=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]] if K>=0 else [[57,60,64,69],[65,69,72,77],[60,64,67,72],[67,71,74,79]]
while b*B<D:
    c=[x+K for x in CH[int(b//4)%4]]; put(mus,b*B,pluck(m(c[0]-24+(0 if b%2==0 else 7)),.6,.5))
    for k,o in enumerate([0,.5]):
        for j,q in enumerate(c[1:]): put(mus,(b+o)*B+.008*j,pluck(m(q),.35,.13 if k else .07))
    if (b//16)%2 or b<16: put(mus,b*B,pluck(m(c[[3,2,1,2][b%4]]+12),.8,.2))
    x=np.arange(int(.05*SR))/SR; put(mus,(b+.5)*B,rng.standard_normal(len(x))*np.exp(-90*x)*.06); b+=1
def ding(s): [put(fx,s+i*.09,pluck(m(f),.8,.35)) for i,f in enumerate((76,79,84))]
def buzz(s): x=np.arange(int(.4*SR))/SR; put(fx,s,.16*np.sign(np.sin(2*np.pi*130*x))*np.exp(-4*x))
def pop(s): x=np.arange(int(.12*SR))/SR; put(fx,s,.35*np.sin(2*np.pi*(300*x+2600*x*x))*np.exp(-22*x))
def whoosh(s): n=int(.4*SR); z=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same'); put(fx,s,z*np.sin(np.pi*np.arange(n)/n)**2*.55)
ev=[(0,'intro',0)]+[(L[q]['t0']-.35,'q',i) for i,(q,_,_) in enumerate(Q)]+([(L[HALF]['t0']-.3,'half',0)] if half else [])+([(L[RAP]['t0']-.3,'rapid',0)] if rapid else [])+[(L[END]['t0']-.3,'end',0)]
ev.sort(); scenes=[round(e[0],3) for e in ev]
for i in range(len(rapid)): put(fx,L[RAP+1+2*i]['t0']-.1,pluck(1200,.1,.25)); ding(L[RAP+2+2*i]['t0'])
for s in scenes[1:]: whoosh(s-.1)
for (q,a,e),d in zip(Q,D0['q']):
    ok=d['c']==d['p']
    for i in range(3): put(fx,L[a]['t0']-THINK+.15+i*.72,pluck(1900,.06,.2))
    (ding if ok else buzz)(L[a]['t1']-.1)
    if not ok: ding(L[e]['t0']+.75)
    whoosh(L[e]['t0']+1.0)
    for c in sorted({int(x['c']) for x in d['b'] if x['c']>=1}): pop(max(L[e]['t0']+1.4,L[e]['caps'][c][0][1]))
ding(L[END]['t0'])
env=np.convolve(np.abs(voice),np.ones(SR//5)/(SR//5),'same'); duck=1-.55*np.minimum(1,env/.05); fade=np.minimum(1,(D-np.arange(N)/SR)/1.5)
mix=voice*.95+mus[:N]*.2*duck*fade+fx[:N]*.5; mix/=max(1,np.abs(mix).max()/.95)
w=wave.open(f'build/{T}/mix.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((mix*32767).astype(np.int16).tobytes())
open(f'build/{T}/timeline.js','w').write('const TL='+json.dumps(dict(D=round(D,3),scenes=scenes,kinds=[e[1:] for e in ev],qn=Q,half=HALF,rap=RAP,end=END,lines=tl))+';\nconst TOPIC='+json.dumps(D0)+';\n'); print(T,'duration',round(D,1))
