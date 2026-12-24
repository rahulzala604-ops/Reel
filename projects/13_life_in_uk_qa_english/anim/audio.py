"""Builds the timeline (anim/timeline.js) and the full mix (build/mix.wav): voices + synthesised music + sfx."""
import json, wave, numpy as np
SR=48000; FPS=30
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
rows=[l.rstrip('\n').split('|') for l in open('voice_lines.txt') if l[0]!='#']
caps=dict(l.rstrip('\n').split('|') for l in open('captions.txt') if l[0]!='#')
Q=[(3,4,5),(6,7,8),(9,10,11),(12,13,14),(15,16,17),(18,19,20)]; RIGHT=[0,1,0,1,0,1]; THINK=2.4
GAP={f'{q[0]:02d}':.55 for q in Q}|{f'{q[1]:02d}':THINK for q in Q}|{f'{q[2]:02d}':.3 for q in Q}|{'21':.5,'22':.3}
t=.25; tl=[]; V=[]
for n,s,_ in rows:
    a=rd(f'audio/{n}.wav'); t+=GAP.get(n,.15); h=SR//FPS
    env=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a),h)]); env=env/np.percentile(env,95)
    voiced=np.cumsum(env>.12)/max(1,(env>.12).sum())           # caption time follows voiced time, so pauses stay in sync
    at=lambda f:float(np.searchsorted(voiced,f)/FPS)
    words=caps[n].split(); tot=sum(len(w)+1 for w in words if w!='/'); c=0; chunks=[[]]
    for w in words:
        if w=='/': chunks.append([]); continue
        chunks[-1].append([w,round(t+at(c/tot),3)]); c+=len(w)+1
    tl.append(dict(n=int(n),s=s,t0=round(t,3),t1=round(t+len(a)/SR,3),env=[round(float(min(1,e)),2) for e in env],caps=chunks))
    V.append((t,a)); t+=len(a)/SR
D=t+2.6; N=int(D*SR); voice=np.zeros(N)
for s,a in V: i=int(s*SR); voice[i:i+len(a)]+=a
L={x['n']:x for x in tl}
rng=np.random.default_rng(3); mus=np.zeros(N+SR*3); fx=np.zeros(N+SR*3)
def put(buf,s,a): i=int(s*SR); buf[i:i+len(a)]+=a[:len(buf)-i]
def pluck(f,d=.9,g=.3):
    x=np.arange(int(d*SR))/SR; return g*np.exp(-5*x)*(np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-6*x)+.2*np.sin(6*np.pi*f*x)*np.exp(-12*x))*np.minimum(1,x*400)
m=lambda k:440*2**((k-69)/12)
B=60/112; ch=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]]; b=0
while b*B<D:
    c=ch[int(b//4)%4]; put(mus,b*B,pluck(m(c[0]-24+(0 if b%2==0 else 7)),.6,.5))
    for k,o in enumerate([0,.5]):
        for q in c[1:]: put(mus,(b+o)*B+.008*(q%3),pluck(m(q),.35,.13 if k else .07))
    if (b//16)%2 or b<16:
        put(mus,b*B,pluck(m(c[[3,2,1,2][b%4]]+12),.8,.2))
        if b%4==3: put(mus,(b+.5)*B,pluck(m(c[2]+12),.6,.15))
    x=np.arange(int(.05*SR))/SR; put(mus,(b+.5)*B,rng.standard_normal(len(x))*np.exp(-90*x)*.06); b+=1
def tone(fs,d,step=.09,g=.35):
    for i,f in enumerate(fs): yield i*step,pluck(m(f),d,g)
def ding(s): [put(fx,s+o,a) for o,a in tone([76,79,84],.8)]
def buzz(s):
    x=np.arange(int(.4*SR))/SR; put(fx,s,.16*np.sign(np.sin(2*np.pi*130*x))*np.exp(-4*x))
def pop(s):
    x=np.arange(int(.12*SR))/SR; put(fx,s,.35*np.sin(2*np.pi*(300*x+2600*x*x))*np.exp(-22*x))
def whoosh(s):
    n=int(.4*SR); z=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same'); put(fx,s,z*np.sin(np.pi*np.arange(n)/n)**2*.55)
def tick(s): put(fx,s,pluck(1900,.06,.2))
scenes=[0]+[round(L[q[0]]['t0']-.35,3) for q in Q]+[round(L[21]['t0']-.3,3)]
for s in scenes[1:]: whoosh(s-.1)
for (q,a,e),ok in zip(Q,RIGHT):
    for i in range(3): tick(L[a]['t0']-THINK+.15+i*.72)
    (ding if ok else buzz)(L[a]['t1']-.1)
    if not ok: ding(L[e]['t0']+.75)
    whoosh(L[e]['t0']+1.0)
    for f in (.35,.55,.8): pop(L[e]['t0']+(L[e]['t1']-L[e]['t0'])*f)
ding(L[21]['t0'])
env=np.convolve(np.abs(voice),np.ones(SR//5)/(SR//5),'same'); duck=1-.55*np.minimum(1,env/.05)
fade=np.minimum(1,(D-np.arange(N)/SR)/1.5); mix=voice*.95+mus[:N]*.2*duck*fade+fx[:N]*.5
mix/=max(1,np.abs(mix).max()/.95)
w=wave.open('build/mix.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((mix*32767).astype(np.int16).tobytes())
open('anim/timeline.js','w').write('const TL='+json.dumps(dict(D=round(D,3),scenes=scenes,lines=tl))+';\n'); print('duration',D,scenes)
