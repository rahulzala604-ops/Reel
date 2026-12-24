"""Synthesised score + effects (no samples), ducked under the voice -> build/mix.wav"""
import json,wave,subprocess
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
B=Path(__file__).resolve().parent.parent; T=json.load(open(B/"voice/timestamps.json")); SR=48000; D=T["duration"]; N=round(D*SR)
L=T["lines"]; ST=[0]+[l["start"]-.12 for l in L[1:]]; rng=np.random.default_rng(5)
def wt(i,w):
    n=lambda s:"".join(c for c in s.lower() if c.isalnum() or c=="-")
    return next(x["s"] for x in L[i]["words"] if n(x["w"])==n(w))
tt=lambda d:np.arange(int(d*SR))/SR
def flt(x,k,f,o=2): return sosfilt(butter(o,f,k,fs=SR,output="sos"),x)
mus=np.zeros((N,2)); fx=np.zeros((N,2))
def put(bus,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]; bus[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.414; bus[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.414
def env(d,a,r): t=tt(d); return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def nz(d): return rng.standard_normal(int(d*SR))
# ---------- music: drone in D, tanpura, bowed melody, pulse
mid=lambda m:440*2**((m-69)/12)
t=np.arange(N)/SR
cur=lambda pts:np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
S=lambda i:ST[i]
dr=sum(np.sin(2*np.pi*mid(m)*t*(1+d)+p)*g for m,g,p in[(26,.5,0),(38,.4,1),(45,.16,2),(50,.08,.5)] for d in(-.0012,.0013))
dr*=(1+.25*np.sin(2*np.pi*.09*t))*cur([(0,.0),(3,.8),(S(6)-1,1.2),(S(6),.7),(S(23),.8),(S(26),1.5),(S(28),1.1),(S(30),.6),(S(33),1.1),(S(36),.7),(D-3,.6),(D,0)])
wind=flt(rng.standard_normal(N),"bandpass",[180,900])*(.5+.5*np.sin(2*np.pi*.07*t+1))*cur([(0,.10),(S(5),.05),(S(6),.02),(S(23),.02),(S(24),.08),(S(30),.03),(S(39),.1),(D,.02)])
for c,s in((0,1),(1,-1)): mus[:,c]+=dr*.16+np.roll(wind,s*900)*.35
def pluck(f,d=4.5,br=.5): # Karplus-Strong via comb filter
    n=int(SR/f); from scipy.signal import lfilter
    x=np.zeros(int(d*SR)); x[:n]=flt(nz(n/SR+.001)[:n],"lowpass",1200+4000*br)
    a=np.zeros(n+2); a[0]=1; g=.9965**(220/f if f<220 else 1); a[n]=-g*.5; a[n+1]=-g*.5
    y=lfilter([1],a,x); return y/np.max(np.abs(y))*np.clip((d-tt(d))/.5,0,1)[:len(y)]
tan=[pluck(mid(m)) for m in(45,50,50,38)]
x=S(6)
while x<D-6:
    quiet=.35 if S(23)<x<S(30) or S(33)<x<S(36) else 1
    for j,p in enumerate(tan):
        put(mus,p,x+j*.95,.085*quiet,(-.4,.3,.1,-.1)[j])
    x+=4.2
def bow(m,d,g=1,m2=None): # bowed string, soft, with slide and vibrato
    q=tt(d); mm=np.interp(q,[0,.25],[m-(1.0 if m2 is None else m-m2),m]); vib=.16*np.sin(2*np.pi*5.1*q)*np.clip(q-.35,0,1); ph=2*np.pi*np.cumsum(mid(mm+vib))/SR
    y=sum(np.sin(ph*h+h)/h**1.35 for h in range(1,13)); y=flt(y,"lowpass",2300)+.03*flt(nz(d),"bandpass",[1500,5000]); return y*env(d,.28,.6)*g
def phrase(t0,ns,g=.05):
    pr=None
    for m,d in ns: put(mus,bow(m,d+.45,1,pr),t0,g,.15); t0+=d; pr=m
# Bhairav-like colours on D
phrase(S(6)+.2,[(62,1.4),(63,.7),(66,1.6),(67,.8),(66,2.0)])
phrase(S(8),[(69,1.8),(70,.8),(69,1.4),(67,.8),(66,1.0),(63,.8),(62,2.2)],.035)
phrase(S(12),[(66,1.2),(67,.7),(69,2.0),(74,1.6),(73,.6),(74,2.4)],.055)
phrase(S(15),[(62,1.6),(63,.8),(66,2.2),(63,.8),(62,2.4)],.03)
phrase(S(18),[(69,1.5),(70,.8),(74,2.4),(73,.8),(74,1.4),(70,.9),(69,2.6),(67,1),(66,2.4)],.042)
phrase(S(27),[(62,2),(61,1),(62,2.4)],.045)
phrase(S(29),[(62,1.6),(66,1.2),(69,2.6)],.05)
phrase(S(31),[(69,1.4),(70,.8),(74,2.6),(73,.8),(74,1.6),(78,2.8)],.05)
phrase(S(36),[(66,1.4),(69,1.2),(74,3)],.055)
phrase(S(39),[(74,1.8),(73,.8),(70,1.2),(69,2),(67,.8),(66,1.6),(63,.9),(62,4.2)],.06)
def drum(f=52,d=.9): q=tt(d); return np.sin(2*np.pi*(f*q+18*(1-np.exp(-q*28))/28*2))*np.exp(-q*5.5)+.12*flt(nz(d),"lowpass",500)*np.exp(-q*40)
def pulse(a,b,step,g0,g1):
    x=a
    while x<b: g=g0+(g1-g0)*(x-a)/(b-a); put(mus,drum(),x,g); put(mus,drum(46,.6),x+step*.32,g*.55); x+=step
pulse(S(1),S(5),1.6,.05,.16); pulse(S(22),S(27),1.2,.08,.27); pulse(S(33),S(35),1.5,.08,.16); pulse(S(30),S(32),2.0,.07,.12)
def pad(ms,a,b,g):
    d=b-a;q=tt(d);y=sum(np.sin(2*np.pi*mid(m)*q*(1+e)+m)*.5+.18*np.sin(4*np.pi*mid(m)*q*(1+e)) for m in ms for e in(-.0016,.0016));put(mus,flt(y,"lowpass",1400)*env(d,min(2,d/2),min(2,d/2)),a,g)
pad([50,57,62,66],S(6)-.6,S(8),.028); pad([50,57,66,69],S(18),S(22),.022); pad([51,57,63],S(24),S(28),.03); pad([50,57,62,66],S(29),S(33),.026); pad([50,57,62,66,69],S(36),S(39),.03); pad([50,57,62,66],S(39),D-.2,.032)
# ---------- effects
def whoosh(d=.7,lo=300,hi=2600,up=1):
    y=np.zeros(int(d*SR));x=nz(d);k=8;w=len(y)//k
    q=tt(d)/d; bands=[flt(x,"bandpass",[f*.7,f*1.4]) for f in np.geomspace(lo,hi,k)]
    pos=q*(k-1) if up else (1-q)*(k-1)
    for i,b in enumerate(bands): y+=b*np.exp(-(pos-i)**2)
    return y*np.sin(np.pi*q)**1.6
def hit(f=42,d=2.2): q=tt(d); return (np.sin(2*np.pi*(f*q+3*(1-np.exp(-q*20))))*np.exp(-q*2.4)+.3*flt(nz(d),"lowpass",900)*np.exp(-q*14))
def key(): d=.09;q=tt(d); return flt(nz(d),"bandpass",[1400,6500])*np.exp(-q*95)+.5*np.sin(2*np.pi*230*q)*np.exp(-q*70)
def bell(f=520,d=4.5): q=tt(d); return sum(np.sin(2*np.pi*f*r*q)*np.exp(-q*k)*g for r,k,g in[(1,1.1,1),(2.01,1.8,.6),(2.76,2.6,.45),(5.4,4.5,.25),(.5,.8,.4)])*.4
def drop(f=900): d=.5;q=tt(d); return np.sin(2*np.pi*(f*q+500*q*q))*np.exp(-q*22)*.8
def ping(f=880): d=1.6;q=tt(d); return np.sin(2*np.pi*f*q)*np.exp(-q*4)*.5
def rustle(d=.6): return flt(nz(d),"highpass",2500)*env(d,.05,.3)*(.4+.6*np.abs(np.interp(tt(d),np.linspace(0,d,14),rng.standard_normal(14))))
def rumble(d,lo=30,hi=170): return flt(nz(d),"bandpass",[lo,hi])*env(d,min(1,d/3),min(1.2,d/3))*2.2
def water(d,hi=1600): return flt(nz(d),"bandpass",[250,hi])*env(d,.8,.8)*(.6+.4*np.sin(2*np.pi*.6*tt(d)+np.sin(2*np.pi*1.7*tt(d))))
def tick(): d=.05;q=tt(d);return np.sin(2*np.pi*2100*q)*np.exp(-q*130)
for i in range(1,41): put(fx,whoosh(.6,220,1500,i%2),ST[i]-.18,.035,(-.35,.35)[i%2])
def typ(t0,n,cps,g=.12):
    for j in range(n): put(fx,key(),t0+j/cps,g*(.75+.5*rng.random()),-.1)
typ(ST[0]+.1,7,7); typ(wt(0,"Patan")-.15,14,22); typ(ST[11]+.2,7,8)
put(fx,hit(),wt(3,"raaz"),.38); put(fx,rumble(3.2),S(4),.3)
put(fx,hit(48),wt(5,"kisne"),.36); put(fx,hit(40),wt(5,"zameen"),.4)
put(fx,whoosh(1.5,150,3500),S(6)-1.45,.12); put(fx,hit(36,3.2),S(6)+.15,.5); put(fx,bell(293.66,6),S(6)+.25,.16)
put(fx,ping(),wt(7,"Ahmedabad"),.1); put(fx,ping(1100),wt(7,"Patan"),.12); put(fx,bell(620),S(8)+.3,.07,.4)
for j in range(15): put(fx,tick(),S(9)+.3+j*(wt(9,"baad")-S(9)-.3)/15,.08)
put(fx,hit(44),wt(9,"baad"),.22)
put(fx,whoosh(.8,2000,250,0),wt(11,"maut"),.13); put(fx,hit(38),wt(11,"maut"),.26)
put(fx,whoosh(1.3,200,2600),S(13)+.5,.09); put(fx,whoosh(1.6,150,2200,0),S(14)+.4,.1)
for i,ts in((14,(1.8,2.6)),(17,(.3,1.4,2.5)),(21,(.5,1.9,3.1))):
    for j in ts: put(fx,drop(800+300*rng.random()),S(i)+j,.13,rng.uniform(-.5,.5))
put(fx,rustle(1.0),S(15),.07); put(fx,hit(50),wt(15,"Prabandha"),.18)
for j in range(7): put(fx,tick(),wt(16,"saat")+j*.09,.1)
put(fx,hit(40),wt(17,"tees"),.28); put(fx,rumble(3,200,900),S(18),.03)
for w in("sau","hazaar"):
    a=wt(19,w); [put(fx,tick(),a+j*.05,.07) for j in range(15)]; put(fx,hit(46),a+.75,.24)
for w in("Vishnu","devi-devta","apsarayein"): put(fx,bell(560),wt(20,w),.05)
put(fx,water(4.5,900),S(21),.05); put(fx,water(S(23)-S(22)),S(22),.06); put(fx,hit(36,3),wt(22,"dushman")-.2,.46)
put(fx,water(S(24)-S(23)+.6),S(23)-.2,.09); put(fx,rumble(4.6),S(24),.38)
put(fx,water(S(26)-S(25)+.8,4200),S(25)-.2,.2); put(fx,rumble(S(27)-S(25)),S(25),.55); put(fx,hit(34,3),wt(25,"Baadh"),.42)
put(fx,flt(nz(5),"bandpass",[500,2600])*env(5,1,1.5),S(26),.05); put(fx,hit(32,3),wt(26,"doob"),.36)
for j in range(9): put(fx,flt(nz(.12),"lowpass",700)*np.exp(-tt(.12)*40),S(27)+.2+j*.36,.16,-.4+j*.1)
put(fx,whoosh(1.0,250,3800),wt(28,"palat")-.75,.13); put(fx,hit(44),wt(28,"palat")+.25,.32)
put(fx,flt(nz(4),"bandpass",[900,4000])*env(4,1,1.5),S(29)+.6,.025)
put(fx,rustle(.5),S(30),.13); put(fx,hit(60,.8),S(30)+.42,.3)
for j in range(12): put(fx,flt(nz(.16),"bandpass",[1800,6000])*env(.16,.05,.1),S(31)+.3+j*.38,.035,rng.uniform(-.5,.5))
for j in range(5): q=tt(.25); put(fx,np.sin(2*np.pi*(1700+rng.random()*900)*q)*np.exp(-q*50),S(31)+.7+j*.83,.05,rng.uniform(-.4,.4))
put(fx,bell(880,3),wt(32,"muskura"),.05); put(fx,hit(38),wt(33,"sawaal"),.34)
for w in("gupt","surang","Sidhpur"): put(fx,ping(740),wt(34,w),.12); put(fx,ping(740),wt(34,w)+.33,.04)
put(fx,hit(52,1.4),wt(35,"nahi")+.1,.5)
put(fx,hit(40,3),wt(36,"hazaar"),.32); put(fx,bell(440,5),wt(36,"World"),.09)
put(fx,rustle(.7),wt(37,"jeb")-.5,.08); put(fx,rustle(.6),wt(38,"palatiye")-.1,.09); put(fx,bell(1175,2.5),wt(38,"Rani"),.05)
put(fx,flt(nz(4),"bandpass",[300,2200])*env(4,1.2,1.8),wt(39,"mit"),.07)
put(fx,hit(36,3.5),L[40]["end"]+.35,.34); put(fx,bell(293.66,4),L[40]["end"]+.4,.11)
# shared reverb
q=tt(2.4); ir=np.stack([flt(rng.standard_normal(len(q)),"lowpass",4200)*np.exp(-q*2.7) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
rv=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
mus=rv(mus,.45); fx=rv(fx,.22)
w=wave.open(str(B/"voice/voice.wav")); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
# levels by measured RMS while speaking
sp=np.zeros(N); 
for l in L: sp[int(l["start"]*SR):int(l["end"]*SR)]=1
m=sp>0; rms=lambda x:np.sqrt((x**2).mean()); vr=rms(v[m]); db=lambda x:20*np.log10(x)
k=int(.25*SR); duck=fftconvolve(np.pad(sp,(k,k),mode="edge"),np.hanning(2*k+1)/np.hanning(2*k+1).sum(),"valid")[:N]
mus*=vr*10**(-19/20)/rms(mus[m]); mus*=(1+(10**(7/20)-1)*(1-duck))[:,None]
pk=np.abs(fx).max(); fx*=min(1,.55*np.abs(v).max()/pk); fx*=(1-.25*duck)[:,None]
print("under voice: music %.1f dB, fx %.1f dB vs voice"%(db(rms(mus[m])/vr),db(rms(fx[m])/vr)),"| peaks fx %.2f voice %.2f"%(np.abs(fx).max(),np.abs(v).max()))
f=np.clip((D-t)/1.5,0,1); mix=(v[:,None]+mus+fx)*f[:,None]
x=(np.clip(mix/max(1,np.abs(mix).max()/.98),-1,1)*32767).astype(np.int16)
o=wave.open(str(B/"build/mix.wav"),"wb");o.setparams((2,2,SR,0,"NONE",""));o.writeframes(x.tobytes());o.close()
for nm,a in(("music",mus),("sfx",fx)):
    y=(np.clip(a/np.abs(a).max()*.8,-1,1)*32767).astype(np.int16);(B/nm).mkdir(exist_ok=True);o=wave.open(str(B/nm/("score.wav" if nm=="music" else "effects.wav")),"wb");o.setparams((2,2,SR,0,"NONE",""));o.writeframes(y.tobytes());o.close()
