"""Voice clean-up + original score and sound effects, all synthesised -> build/mix.wav"""
import json, sys, subprocess as sp, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from kd import P, cue, TM
from plan import SC, END
SR = 48000; N = int(END*SR); rng = np.random.default_rng(12); S = {n: (a/30, b/30) for n, a, b in SC}
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def note(m): return 440*2**((m-69)/12)
def put(buf, t, x, g=1, pan=0):
    i = int(t*SR)
    if i < 0 or i >= buf.shape[1]: return
    n = min(len(x), buf.shape[1]-i); buf[0, i:i+n] += x[:n]*g*np.sqrt((1-pan)/2)*1.41; buf[1, i:i+n] += x[:n]*g*np.sqrt((1+pan)/2)*1.41
W = lambda d: rng.normal(0, 1, int(d*SR)); tt = lambda d: np.arange(int(d*SR))/SR
def fade(x, a=.8, b=.8): t = np.arange(len(x))/SR; return x*np.minimum(1, t/a)*np.minimum(1, (len(x)/SR-t)/b)
_c = {}
def piano(m, d=4.5):
    if m not in _c: t = tt(d); f = note(m); x = sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)**.5*t)*np.exp(-t*(.7+.55*k))/k**1.6 for k in range(1, 9)); _c[m] = filt(x*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.4), 2600)
    return _c[m]
def pad(m, d, br=900):
    t = tt(d); f = note(m); x = np.zeros(len(t))
    for det in (-.08, .0, .09): ph = 2*np.pi*f*2**(det/12)*t+rng.random()*6; x += sum(np.sin(k*ph+k)/k**1.4 for k in range(1, 7))
    return filt(x*np.minimum(1, t/2.2)*np.minimum(1, (d-t)/2.4), br)/3
def sub(f0, d, a=.03): t = tt(d); return np.sin(2*np.pi*f0*t)*np.minimum(1, t/a)*np.exp(-t/(d*.35))
def heart(): x = np.zeros(int(.7*SR)); [x.__setitem__(slice(int(o*SR), int(o*SR)+int(.3*SR)), x[int(o*SR):int(o*SR)+int(.3*SR)]+g*sub(48, .3, .008)) for o, g in ((0, 1), (.24, .7))]; return x
def tick(hi=1): t = tt(.05); return (np.sin(2*np.pi*(2400 if hi else 1800)*t)+.5*filt(W(.05), 3000, 'high'))*np.exp(-t*120)
# A minor world: root A2 = 45.   mood per scene
MOOD = {}
for m, ns in dict(sil='village_night huts agyaat lampsout candles', dark='where morning flies bombcard two_lakes question valley_fog monoun_map monoun_road ignored d3_night filling calendar quiet goma two_dates cap', calm='title d3_day crater young depth bluewater villages dayvillage evening d3_blue camps d3_day2 blue', under='cutaway layers litre bottle sleeping refill empty_how sidecut filed sigurdsson', tick='rumble whitecloud', erupt='d3_erupt', pulse='co2card d3_flow count empty4 suspects coldred d3_red', low='witness padosi motorcycle flyquote', synth='teams fizz rust bmj smell science limnic who landslide otherways ignored37', hope='raft fountain three_pipes ask2 kivu_map timeline flat lastq', wild='forest unsolved next').items():
    for n in ns.split(): MOOD[n] = m
CHD = dict(dark=[(0, 7, 12, 15), (-4, 3, 8, 12), (0, 7, 12, 14), (-5, 2, 7, 11)], calm=[(3, 10, 15, 19), (-2, 5, 10, 14), (0, 7, 12, 15), (-4, 3, 8, 12)], under=[(0, 7, 12, 13), (0, 6, 12, 15)], tick=[(0, 7, 13)], erupt=[(0, 1, 7), (-1, 6, 12)], pulse=[(0, 7, 15), (-4, 3, 8)], low=[(0, 7, 12), (-4, 3, 12)], synth=[(0, 7, 15), (-2, 5, 14), (-4, 3, 12), (-5, 7, 14)], hope=[(-4, 8, 12, 15), (3, 10, 15, 19), (-2, 5, 14, 17), (0, 7, 12, 15)], wild=[(0, 6, 13), (-1, 6, 12)], sil=[])
LV = dict(dark=.15, calm=.15, under=.15, tick=.10, erupt=.22, pulse=.14, low=.055, synth=.12, hope=.16, wild=.17, sil=0)
def music():
    b = np.zeros((2, N+SR*9)); runs = []
    for n, a, e in [(n, *S[n]) for n, _, _ in SC]:
        if runs and runs[-1][0] == MOOD[n]: runs[-1][2] = e
        else: runs.append([MOOD[n], a, e])
    for m, a, e in runs:
        L = e-a; ch = CHD[m]; r = np.random.default_rng(int(a)+3)
        if m == 'sil': continue
        k = max(1, round(L/7.5)); st = L/k
        for i in range(k):
            for j, q in enumerate(ch[i % len(ch)]): put(b, a+i*st, pad(45+q, st+2.2, dict(calm=1300, hope=1400, synth=700).get(m, 620)), LV[m]*(1 if j == 0 else .55), r.uniform(-.5, .5))
            put(b, a+i*st, filt(pad(33+ch[i % len(ch)][0], st+2, 200), 160), LV[m]*1.3)
        if m in ('calm', 'hope'):
            beat = .92; sc_ = [0, 3, 5, 7, 10, 12, 15]; d = int(r.integers(1, 5))
            for i in range(int(L/beat)):
                if i % 8 in (0, 2, 3, 5): d = int(np.clip(d+r.choice([-2, -1, 1, 2]), 0, 6)); put(b, a+i*beat, piano(69+sc_[d]), .085*(1.15 if i % 8 == 0 else .75), r.uniform(-.4, .4))
        if m in ('dark', 'wild'):
            for i in range(int(L/4.4)): put(b, a+1+i*4.4, piano(57+int(r.choice([0, 3, 7, 8, 12]))), .075, r.uniform(-.5, .5))
        if m == 'under':
            for i in range(int(L/3.1)): put(b, a+.8+i*3.1, piano(45+int(r.choice([0, 1, 7]))), .08); 
        if m == 'synth':
            arp = [0, 7, 12, 15, 12, 7]; 
            for i in range(int(L/.42)): q = ch[int(i*.42/st) % len(ch)][0]; t = tt(.5); f = note(57+q+arp[i % 6]); x = filt(np.sign(np.sin(2*np.pi*f*t))*.4+np.sin(2*np.pi*f*t), 1100)*np.exp(-t*9)*np.minimum(1, t/.006); put(b, a+i*.42, x, .040, .5*np.sin(i*.7))
        if m in ('pulse', 'low'):
            for i in range(int(L/1.12)): put(b, a+i*1.12, heart(), .30 if m == 'pulse' else .15)
        if m == 'tick' or m == 'erupt':
            for i in range(int(L)): put(b, a+i, tick(i % 2), .10 if m == 'tick' else .0, .2)
    ir = rng.normal(0, 1, (2, int(3*SR)))*np.exp(-np.arange(int(3*SR))/SR/.7); ir = np.stack([filt(x, 3200) for x in ir]); ir /= np.sqrt((ir**2).sum(1, keepdims=True)); wet = np.stack([fftconvolve(b[c], ir[c])[:b.shape[1]] for c in (0, 1)]); return (b+.42*wet)[:, :N]
def insects(d, k=1):
    t = tt(d); x = np.zeros(len(t))
    for f, rate, g in ((4300, 11, 1), (5100, 14.3, .6), (3650, 8.1, .5)): x += g*np.sin(2*np.pi*f*t+rng.random())*np.clip(np.sin(2*np.pi*rate*t+rng.random()*6), 0, 1)**3*(.55+.45*np.sin(2*np.pi*t/(2.7+rng.random()*2)+rng.random()*6))
    return x*k
def wind(d, f=420): x = filt(W(d), f); t = tt(d); return x*(.6+.4*np.sin(2*np.pi*.13*t+1)*np.sin(2*np.pi*.071*t))*6
def rumble(d): x = filt(W(d), 65, o=3)*9+.6*filt(W(d), 130)*2; t = tt(d); return x*(.75+.25*np.sin(2*np.pi*3.1*t))
def waves(d): x = filt(filt(W(d), 1500), 120, 'high'); t = tt(d); return x*(.25+.75*np.clip(np.sin(2*np.pi*.19*t), 0, 1)**1.5)*2.2
def hiss(d): return filt(filt(W(d), 9000), 2200, 'high')*1.4+filt(np.minimum(np.abs(W(d))**6*.02, 1.2), 7000, 'high')*.4
def sfx():
    b = np.zeros((2, N+SR*6)); last = {}
    def whoosh(d=.5): x = filt(filt(W(d), 2200), 250, 'high'); t = np.linspace(0, 1, len(x)); return x*np.sin(np.pi*t)**2*3
    def pop_(): t = tt(.11); return np.sin(2*np.pi*(420*t+1500*t*t))*np.exp(-t*38)*np.minimum(1, t/.002)
    def thud(): x = sub(56, .8, .004); n = filt(W(.09), 900); x[:len(n)] += .4*n; return x
    def pen(): x = filt(filt(W(.42), 5200), 1500, 'high'); t = tt(.42); return x*(.5+.5*np.sin(2*np.pi*9*t))*np.minimum(1, (.42-t)/.1)
    def click(): t = tt(.02); return filt(W(.02), 1800, 'high')*np.exp(-t*260)
    def boom(): t = tt(2.6); return np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*6))))*np.exp(-t*1.7)*np.minimum(1, t/.01)
    for t, k in json.load(open(P+'/build/events.json')):
        if t-last.get(k, -9) < dict(pop=.25, slide=.35, thud=.3, pen=.3, type=.6, boom=1)[k]: continue
        last[k] = t; p = rng.uniform(-.35, .35)
        if k == 'pop': put(b, t, pop_(), .10, p)
        elif k == 'slide': put(b, t, whoosh(.32), .13, p)
        elif k == 'thud': put(b, t+.1, thud(), .55)
        elif k == 'pen': put(b, t, pen(), .11, p)
        elif k == 'type': [put(b, t+i*.083, click(), .22*rng.uniform(.6, 1), .2) for i in range(9)]
    for n, a, e in [(n, *S[n]) for n, _, _ in SC][1:]: put(b, a-.22, whoosh(.5), .10, rng.uniform(-.3, .3))
    for l in (19, 38, 55, 73, 92): put(b, TM[l]['s']-.12, boom(), .75)
    put(b, S['title'][0], boom(), .8); put(b, cue(6)-.05, boom(), .6); put(b, cue(71)-.1, boom(), .7); put(b, cue(39, 'saintees')-.1, boom(), .55)
    def bed(a, e, x, g, f1=.8, f2=.8, pan=0): put(b, a, fade(x[:int((e-a)*SR)], f1, f2), g, pan)
    # night insects; they fall silent when the cloud has passed
    g3 = cue(3, 'gadgadahat'); bed(0, S['where'][1], insects(20), .045, 1.5, 1.2); bed(S['huts'][0], g3+.3, insects(20), .045, .5, .5); bed(cue(47, 'diye'), cue(48, 'gadgadahat'), insects(30), .045, .8, .4, -.2); bed(S['valley_fog'][0]+7, S['valley_fog'][1]+.3, insects(12), .03); a, e = S['lampsout']; x = insects(e-a+.1); t = np.arange(len(x))/SR; bed(a, e-1.2, x*np.clip(1-t/6.5, 0, 1)**1.5, .06, .3, 1)
    bed(S['candles'][0], S['candles'][1], insects(8), .02)
    # the rumble
    bed(g3-.1, cue(4)+.6, rumble(12), .55, .7, 1.6); bed(cue(48, 'gadgadahat')-.1, S['rumble'][1]+.6, rumble(16), .50, .6, 1.4); te = TM[51]['s']; bed(te-1.0, S['d3_erupt'][1]+.8, rumble(24), .48, 1.6, 4); bed(te+.2, S['d3_erupt'][1], hiss(24), .055, .6, 6); put(b, te+.25, boom(), 1.0); put(b, cue(51, 'pachchees')+.5, filt(W(3.4), 900)*np.sin(np.pi*np.linspace(0, 1, int(3.4*SR)))**2*2, .22)
    # wind
    for n, g in (('morning', .10), ('valley_fog', .10), ('d3_flow', .13), ('padosi', .10), ('empty4', .10), ('monoun_road', .10), ('agyaat', .035), ('camps', .05), ('unsolved', .05), ('forest', .05), ('next', .08), ('where', .05)): a, e = S[n]; bed(a, e, wind(e-a+.1), g)
    # water
    for n, g in (('d3_day', .06), ('bluewater', .09), ('title', .06), ('quiet', .08), ('d3_day2', .08), ('d3_blue', .07), ('lastq', .11), ('d3_red', .07), ('d3_night', .04)): a, e = S[n]; bed(a, e, waves(e-a+.1), g, .5, .5)
    bed(808.0, END, waves(3), .10, .4, 1.2)
    # fizz and bubbles
    f = cue(74, 'phat')-.25; pp = thud(); put(b, f, pp, .8); bed(f, S['fizz'][0]+9.6, hiss(9), .20, .02, 2.5); bed(cue(72, 'karne'), S['d3_red'][1], hiss(5), .08, .3, .4); bed(cue(35, 'phod'), S['bottle'][1], hiss(3), .10, .05, .6); a, e = S['fountain']; bed(a, e, hiss(e-a+.1), .045); bed(S['three_pipes'][0], S['three_pipes'][1], hiss(14), .03)
    for n in ('cutaway', 'layers', 'limnic', 'sidecut', 'otherways'):
        a, e = S[n]
        for q in np.arange(a+1, e-.3, .23): d = rng.uniform(.05, .10); t = tt(d); f0 = rng.uniform(300, 700); put(b, q+rng.uniform(0, .15), np.sin(2*np.pi*(f0*t+f0*3*t*t))*np.sin(np.pi*t/d), .025, rng.uniform(-.6, .6))
    a = cue(84, 'koi'); [put(b, a+i*.12+rng.uniform(0, .06), filt(W(.25), 500)*np.exp(-tt(.25)*16)*3, .22, -.4) for i in range(11)]; put(b, a+1.5, filt(W(1.2), 1400)*np.exp(-tt(1.2)*3.4), .4, -.2)   # rocks, splash
    a, e = cue(85, 'kuch', 1), TM[86]['s']; bed(a, e, filt(W(e-a+.1), 4200)*.8+filt(W(e-a+.1), 9000, 'high')*.4, .06, .4, .4)   # rain
    a, e = S['motorcycle']; t = tt(e-a); x = filt(np.sign(np.sin(2*np.pi*34*t+.6*np.sin(2*np.pi*.4*t)))*(.7+.3*rng.random(len(t))), 260); bed(a, e, x, .085, .8, 1.5, -.1)
    x = np.zeros(int(.5*SR)); x[:len(tick())] = tick(); 
    a = cue(4, 'darwaza'); t = tt(.9); put(b, a, np.sin(2*np.pi*(210*t+60*np.sin(2*np.pi*2.2*t)))*filt(np.abs(W(.9)), 30)*np.sin(np.pi*t/.9), .10, .2); put(b, cue(4, 'wapas')+1.35, thud(), .35)   # door
    put(b, cue(44, 'chali')+.25, thud(), .5)
    for o in np.arange(S['quiet'][0], S['quiet'][1], 1.3): put(b, o, heart(), .14)
    return b[:, :N]
def voice():
    f = 'highpass=f=70,afftdn=nf=-34:nr=6,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=3200:t=q:w=1.2:g=1.8,acompressor=threshold=-22dB:ratio=2.4:attack=8:release=140:makeup=1.5,loudnorm=I=-15.5:TP=-2:LRA=8,aresample=48000'
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', P+'/audio/vo_raw.mp3', '-af', f, '-ac', '1', '-c:a', 'pcm_s16le', P+'/build/vo.wav'], check=True); x = wavfile.read(P+'/build/vo.wav')[1]/32768; return np.pad(x, (0, max(0, N-len(x))))[:N]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: a, b_, d = ex.submit(voice), ex.submit(music), ex.submit(sfx); v, m, s = a.result(), b_.result(), d.result()
    h = int(.02*SR); e = np.sqrt(np.maximum(0, fftconvolve(v**2, np.ones(h)/h, 'same'))); g = (e > .02).astype(float); w = int(.35*SR); g = np.minimum(1, fftconvolve(g, np.hanning(w)/np.hanning(w).sum(), 'same')*1.6)
    rms = lambda x: np.sqrt((x**2).mean()); vr = rms(v[e > .02]); m *= vr*10**(-15/20)/rms(m); T = np.arange(N)/SR; fd = np.clip((END-.1-T)/2.2, 0, 1)
    s *= vr*.9/.18*.55; mu = m*(1-.5*np.clip(g, 0, 1))*fd; sf = s*(1-.28*np.clip(g, 0, 1))*fd; out = mu+sf+v; db = lambda x: round(20*np.log10(x+1e-9), 1)
    print('voice', db(vr), 'music under', db(rms(mu[:, e > .02])/vr), 'music in pauses', db(rms(mu[:, e <= .02])/vr), 'sfx under', db(rms(sf[:, e > .02])/vr), 'sfx peak', round(np.abs(sf).max(), 2), 'peak', round(np.abs(out).max(), 2))
    for n, a0, b0 in SC: i, j = a0*SR//30, min(N, b0*SR//30); q = db(rms(sf[:, i:j])/vr), db(rms(mu[:, i:j])/vr); (q[0] > -9 or q[1] > -9) and print('  loud bed', n, q)
    out = np.tanh(out*1.02/.95)*.95 if np.abs(out).max() > .9 else out; wavfile.write(P+'/build/mix_raw.wav', SR, (np.clip(out.T, -1, 1)*32767).astype(np.int16)); wavfile.write(P+'/build/bed.wav', SR, (np.clip((mu+sf).T, -1, 1)*32767).astype(np.int16))
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', P+'/build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=10,aresample=48000', '-c:a', 'pcm_s16le', P+'/build/mix.wav'], check=True)
