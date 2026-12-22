"""All sound is synthesised here, on the same clock as src/story.hpp. Writes audio/mix.wav (48 kHz stereo, 12 s)."""
import os,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;N=SR*12;t=np.arange(N)/SR;rng=np.random.default_rng(12);os.makedirs('audio',exist_ok=True)
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2):return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def S(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def norm(x):return x/np.abs(x).max()
L=np.zeros(N);R=np.zeros(N)
def add(x,g,pan=0.):
    global L,R;L+=x*g*np.sqrt((1-pan)/2)*1.414;R+=x*g*np.sqrt((1+pan)/2)*1.414
def put(x,at,g,pan=0.):
    i=int(at*SR);b=np.zeros(N);n=min(len(x),N-i);b[i:i+n]=x[:n];add(b,g,pan)
wn=lambda n=N:rng.standard_normal(n)
# space: open water, one soft slap from the shelter, a long dark tail
ir=np.zeros(int(2.8*SR));q=np.arange(len(ir))/SR;ir=lp(wn(len(ir))*np.exp(-q*2.1),1500)*np.clip(q/.04,0,1);ir/=np.sqrt((ir**2).sum())
far=lambda x:fftconvolve(x,ir)[:N]
# --- story clock (mirrors story.hpp)
IN,OUT=3.85,5.55;V0=2.15;T=OUT-IN;qq=np.clip(OUT-t,0,None);speed=np.where(qq<T,V0*qq/T,V0);dist=np.where(qq<T,.5*V0/T*qq**2,.5*V0*T+V0*(qq-T));wheel=-dist
out=np.where(t<5.4,6.6*t,35.64+7.26*(1-np.exp(-(t-5.4)/1.1)));u=np.clip(t-8.55,0,None);fz=20.5+out-np.where(u<1.4,7.4*u*u/2.8,5.18+7.4*(u-1.4))
# --- drizzle: a very soft bed plus separate near drops on concrete and in water
for p in(-.6,.6):add(bp(wn(),1400,7000,1),.0075,p);add(lp(wn(),700),.0035,p)
for i in range(230):
    n=int(.03*SR);e=np.arange(n)/SR;wet=rng.random()<.45;f=rng.uniform(900,2300)
    d=(np.sin(2*np.pi*(f*e+f*7*e*e))*np.exp(-e*170) if wet else hp(wn(n),2500)*np.exp(-e*420)*.5);put(d,rng.uniform(0,11.9),rng.uniform(.002,.013),rng.uniform(-.9,.9))
# --- harbour water against the piles: slow irregular swells
for c in(.3,2.0,3.9,6.3,8.1,10.2):
    n=int(1.7*SR);e=np.arange(n)/SR;w=lp(wn(n),520)*np.clip(e/.35,0,1)*np.exp(-np.clip(e-.35,0,None)*2.6)
    g=sum(np.sin(2*np.pi*np.cumsum(np.full(n,f)+60*np.sin(e*9+f))/SR)*np.exp(-((e-a)/.05)**2) for f,a in((310,.42),(420,.58),(260,.83)))
    put(w*1.0+g*.05,c,.045,rng.uniform(-.5,.5))
# --- ferry: diesel firing pulses, low hull tone and wash; level and brightness follow distance
rate=8.6+1.2*S(8.6,10.2,t)-2.2*S(4.6,6.2,t)*(1-S(8.4,9.2,t));ph=np.cumsum(rate)/SR;pulse=np.exp(-(ph%1)*7)
eng=lp(pulse*wn(),190)*1.6+.35*np.sin(2*np.pi*ph*4)*pulse+.25*np.sin(2*np.pi*ph*6+.6)*pulse;eng=norm(hp(eng,42)+.35*bp(eng,90,400))
wash=norm(bp(wn(),150,900,1)*(.7+.3*np.sin(2*np.pi*.4*t)));prox=np.clip((20.5/fz),0,1)**1.8*(1-.93*S(4.6,6.4,t)*(1-S(8.5,10.6,t)))
add(eng*prox,.34);add(far(eng*prox),.05,-.4);add(far(np.roll(eng,900)*prox),.05,.4);add(lp(wash,650)*prox,.10,.15)
# --- bicycle: tyre peeling off a wet surface, freewheel ticks spaced by distance, brake pads, forks settling
on=S(IN-.9,IN+.25,t);tyre=norm(bp(wn(),900,5200,1));pan=np.clip(wheel*1.1,-.9,0.)
i=on*(speed/V0)**1.3*np.clip(1/(1+.9*dist),0,1);add(tyre*i*(.75+.25*np.sin(wheel/.342*2)),.17,-.25);add(lp(wn(),420)*i,.08,-.2)
k=np.floor((wheel+20)/.0597);hits=np.where(np.diff(k)>0)[0]
for h in hits:
    if t[h]<IN-.8:continue
    n=int(.022*SR);e=np.arange(n)/SR;c=(np.sin(2*np.pi*3150*e)+.6*np.sin(2*np.pi*4720*e+.4)+.4*np.sin(2*np.pi*1870*e))*np.exp(-e*330)
    put(c,t[h],.085*rng.uniform(.75,1.1)/(1+.8*dist[h])*on[h],max(-.8,-.35+.6*wheel[h]))
b=S(4.5,4.7,t)*S(5.57,5.44,t);f=690+45*(1-speed/V0);sq=np.sin(2*np.pi*np.cumsum(f+9*bp(wn(),5,40))/SR);sq=sq+.3*np.sin(4*np.pi*np.cumsum(f)/SR)
add(lp(norm(sq*(1+.7*bp(wn(),20,90)*8)),2600)*b*(.4+.6*S(4.9,5.5,t)),.022,-.15);add(bp(wn(),1500,3800)*b,.012,-.15)
n=int(.35*SR);e=np.arange(n)/SR;put(lp(np.sin(2*np.pi*88*e)*np.exp(-e*22)+.25*bp(wn(n),300,1500)*np.exp(-e*60),1800),5.55,.15,-.15)
for a,f0,g in((5.60,1430,.010),(5.71,1210,.006),(5.86,1660,.004)):
    n=int(.12*SR);e=np.arange(n)/SR;put(np.sin(2*np.pi*f0*e)*np.exp(-e*48)+.4*np.sin(2*np.pi*f0*2.41*e)*np.exp(-e*70),a,g,-.1)
# --- three drips from the mudguard, each a different bubble
for a,f0,p in((6.75,820,.4),(7.9,610,-.2),(9.0,960,.4)):
    n=int(.24*SR);e=np.arange(n)/SR;d=np.sin(2*np.pi*np.cumsum(f0*(1+2.1*e))/SR)*np.exp(-e*30)*np.clip(e/.004,0,1);tick=hp(wn(n),3000)*np.exp(-e*600)*.18
    put(d+tick,a,.085,p);x=np.zeros(N);x[int(a*SR):int(a*SR)+n]=d;add(far(x),.010)
# --- the ferry answers from inside the fog: one low two-pipe horn, muffled first, opening as it turns back
def horn(a,dur,dark):
    e=t-a;env=S(0,.16,e)*S(dur+.35,dur-.05,e);x=np.zeros(N)
    for f0,g in((146.8,1),(185.0,.8)):
        fr=f0*(1-.05*np.exp(-np.clip(e,0,None)*9)-.03*S(dur-.1,dur+.4,e));p=2*np.pi*np.cumsum(fr)/SR
        for h in range(1,12):x+=g*np.sin(h*p+h*.7)/h**1.25*(1+.04*np.sin(2*np.pi*5.1*t+h))
    return norm(lp(x*env,dark))
h=horn(8.72,1.05,620);add(h,.022,.08);add(far(h),.017,-.5);add(far(np.roll(h,1300)),.017,.5)
h=horn(10.5,.95,1500);add(h,.034,.05);add(far(h),.018,-.5);add(far(np.roll(h,1300)),.018,.5)
# searchlight relay: a tiny distant clunk, then warmth in the low end as the light arrives
n=int(.2*SR);e=np.arange(n)/SR;put(lp(np.sin(2*np.pi*210*e)*np.exp(-e*40)+.3*bp(wn(n),500,1500)*np.exp(-e*70),1200),10.05,.03,.05)
fade=np.clip(t/.06,0,1)*S(12.0,11.55,t);mix=np.stack([L,R],1)*fade[:,None];mix=np.tanh(mix*2.4)/2.4
mix*=.70/np.abs(mix).max();wavfile.write('audio/mix.wav',SR,(mix*32767).astype('i2'))
print('second rms dB',[round(20*np.log10(np.sqrt((mix[i*SR:(i+1)*SR]**2).mean())+1e-9),1) for i in range(12)])
