"""Voice clean-up + original score and sound effects, all synthesised -> build/mix.wav"""
import json, sys, subprocess as sp, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from kd import P, cue, TM
from plan import SC, END, CHAP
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
for m, ns in dict(dark='d3_cold burnrun mohar unsolved policefile statement d3_door burnshirt sick capburn twocountries crevice cadieux archive', calm='titlecard name route factory threecards trek quartz hammer sketch smellmorn bookstan', under='skyq bar remember spyplane d3_rock halfhour langs whisper investigators headok labitems beerproof housescan theories compare mayo condon dndfile', tick='geese gridclose', erupt='d3_cblast d3_blast d3_takeoff', pulse='d3_ctouch d3_descend d3_touch d3_turn crowdwant radioactive', low='motel dawnout road solotki bus hospital doorbell onefoot weight stanq pamphlet verdicts', synth='tribune photo23 thermal turnpoint helisearch found truthq sneak samples y1968 silver coin cbc', hope='tour maybe evidence d3_empty d3_empty2', sil='silence', wild='cooper endcard').items():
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
    for l in CHAP: put(b, TM[l]['s']-.12, boom(), .55)
    put(b, cue(24)-.2, boom(), .8); put(b, cue(18)-.1, boom(), .5); put(b, cue(171, 'kuch')-.1, boom(), .55); put(b, cue(232)-.1, boom(), .5)
    def bed(a, e, x, g, f1=.8, f2=.8, pan=0): put(b, a, fade(x[:int((e-a)*SR)], f1, f2), g, pan)
    def birds(d, dens=1.1):
        x = np.zeros((2, int(d*SR)))
        for q in np.arange(.4, d-.8, 1/dens):
            q += rng.uniform(0, .5); f0 = rng.uniform(2300, 4200); k = int(rng.integers(2, 6)); pn = rng.uniform(-.8, .8)
            for i in range(k): dd = rng.uniform(.06, .13); t = tt(dd); y = np.sin(2*np.pi*(f0*t+rng.choice([-1, 1])*f0*1.6*t*t))*np.sin(np.pi*t/dd)**2; put(x, q+i*.14, y, rng.uniform(.4, 1), pn)
        return x
    def bed2(a, e, x, g):
        for ch in (0, 1): i = int(a*SR); y = fade(x[ch][:int((e-a)*SR)], .6, .6)*g; b[ch, i:i+len(y)] += y[:b.shape[1]-i]
    def honk(): d = rng.uniform(.16, .28); t = tt(d); f = rng.uniform(330, 470)*(1+.25*np.minimum(1, t/.06)-.12*t/d); ph = 2*np.pi*np.cumsum(f)/SR; return filt(np.tanh(3*np.sin(ph)+1.2*np.sin(2*ph)), 2400)*np.sin(np.pi*np.minimum(1, t/d))**.5
    def murmur(d):
        """muffled voices: formant-filtered buzz in syllable bursts, no words"""
        out = np.zeros(int(d*SR))
        for f0, sp_, g in ((118, .21, 1), (176, .26, .7)):
            t = tt(d); w_ = np.sin(2*np.pi*.7*t+f0)+.6*np.sin(2*np.pi*1.9*t); ph = 2*np.pi*np.cumsum(f0*(1+.09*w_))/SR; src = 2*((ph/(2*np.pi)) % 1)-1; en = np.zeros(len(t)); q = 0
            while q < d-.3: L = rng.uniform(.10, sp_); i = int(q*SR); n = int(L*SR); en[i:i+n] = np.sin(np.pi*np.linspace(0, 1, n))[:len(en)-i]*rng.uniform(.4, 1); q += L+(rng.uniform(.02, .06) if rng.random() < .8 else rng.uniform(.3, .6))
            a_ = filt(filt(src, 620), 280, 'high')*en; b2 = filt(filt(src, 1300), 900, 'high')*en*.35; out += g*filt(a_+b2, 1100)
        return out
    def hum(d, f=74): t = tt(d); return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.503*t)+.35*np.sin(2*np.pi*f*2.01*t+np.sin(2*np.pi*.3*t)))*(.8+.2*np.sin(2*np.pi*5.2*t))
    def gust(d=2.6): x = filt(filt(W(d), 2600), 120, 'high'); t = tt(d); return x*np.minimum(1, t/.04)*np.exp(-t*1.5)*3
    def engine(d, f=31): t = tt(d); return filt(np.sign(np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.5*t)))*(.75+.25*rng.random(len(t))), 210)
    def fire(d): t = tt(d); return filt(W(d), 900)*1.6*(.7+.3*np.sin(2*np.pi*1.7*t))+filt(np.minimum(np.abs(W(d))**7*.004, 1.3), 2500, 'high')*.7
    # forest: birds by day, silent while the object is there
    for n, g in (('titlecard', .05), ('trek', .06), ('quartz', .06), ('dawnout', .05), ('hammer', .06), ('road', .035), ('solotki', .025), ('tour', .055), ('d3_empty2', .04), ('d3_empty', .03)): a, e = S[n]; bed2(a, e, birds(e-a+.1), g)
    bed2(0, cue(6), birds(cue(6)+.1), .05); bed(0, S['burnrun'][0], wind(S['burnrun'][0]+.1), .05)
    for n, g in (('mohar', .04), ('dawnout', .04), ('motel', .04), ('d3_descend', .04), ('d3_rock', .04), ('d3_door', .035), ('langs', .035), ('silence', .09), ('d3_touch', .035), ('sick', .07), ('road', .04), ('found', .06), ('sneak', .05), ('crevice', .05), ('d3_empty', .07), ('d3_empty2', .07), ('cooper', .10)): a, e = S[n]; bed(a, e, wind(e-a+.1), g)
    a, e = S['motel']; bed(a, e, insects(e-a+.1), .035)
    a, e = S['hammer']; T0 = np.arange(a, e, .02); h_ = [q for q, r_ in zip(T0, T0[1:]) if np.sin(q*5.2) > -.95 >= np.sin(r_*5.2)]; [put(b, q, filt(W(.09), 2600, 'high')*np.exp(-tt(.09)*60)+.5*np.sin(2*np.pi*2900*tt(.09))*np.exp(-tt(.09)*45), .16, .3) for q in h_]
    a = cue(47, 'achanak'); [put(b, a+rng.uniform(0, 3.0), honk(), .10, rng.uniform(-.7, .8)) for _ in range(34)]; bed(a, a+3.2, filt(filt(W(3.3), 1400), 300, 'high')*(.5+.5*np.sin(2*np.pi*11*tt(3.3))), .25, .2, 1)
    # the object: low hum, hiss, voices, door, turn
    for a, e, g in ((S['d3_cold'][0]+cue(5)-0, S['d3_cold'][1], .05), (cue(52), S['d3_descend'][1], .055), (*S['d3_rock'], .05), (*S['d3_door'], .045), (*S['langs'], .03), (*S['d3_touch'], .05), (S['d3_turn'][0], S['d3_blast'][0]+2, .07), (*S['d3_ctouch'], .05)): bed(a, e, hum(e-a+.1), g, 1, .6)
    bed(cue(69), S['d3_rock'][1], hiss(7), .08, .3, .5); bed(S['d3_rock'][0]+3, cue(69), hiss(12), .022); bed(S['d3_cold'][0]+cue(6), S['d3_cold'][1], hiss(14), .018)
    bed(cue(7, 'insaanon')-.2, S['d3_cold'][1], murmur(5), .12, .2, .4, .3); bed(cue(72)-.2, cue(74)-.1, murmur(9), .13, .4, .5, .3)
    put(b, cue(55, 'udi')-.2, whoosh(1.6), .35, -.4); put(b, cue(57, 'chattaan'), thud(), .5); d_ = whoosh(.8)
    for q in (cue(71, 'darwaza'), cue(83, 'band')): put(b, q-.1, d_, .16, .2); put(b, q+.6, thud(), .4)
    for q in (cue(10, 'pighal'), cue(90, 'pighal')): bed(q-.2, q+1.8, hiss(2.1), .16, .03, 1.2)
    a, e = S['gridclose']; bed(a, e, hum(e-a+.1, 92), .06, .3, .3)
    # the blast, then two seconds of nothing but wind
    for q in (cue(12, 'lapet')-.1, cue(97)-.1): put(b, q, gust(), .42); put(b, q, boom(), .62); bed(q+.1, q+3.0, fire(3), .11, .1, 1)
    for n, g in (('burnrun', .16), ('burnshirt', .15)): a, e = S[n]; bed(a, e, fire(e-a+.1), g, .1, .8)
    a = cue(101, 'uthi')-.3; put(b, a, gust(3.4), .2); put(b, cue(102, 'gayab')-.7, whoosh(1.5), .5, .4); t = tt(3.6); bed(a, a+3.6, np.sin(2*np.pi*(70*t+38*t*t))*.8, .065, .2, .8)
    x = np.zeros(int(.5*SR)); [put(b, q, heart(), .16) for n in ('sick', 'silence') for q in np.arange(S[n][0], S[n][1]-.4, .95)]
    # road, bus, hospital, door bell
    a = cue(107, 'guzar')-.6; bed(a, S['solotki'][0]+2, engine(6), .10, 1.2, 1.2, .5); a = cue(113, 'mana')+.1; bed(a, S['bus'][1] if a > cue(114) else cue(114), engine(4), .10, .3, .4, .5); a = cue(114)-.1; bed(a, S['bus'][1], engine(5, 24), .15, .3, .5)
    a, e = S['hospital']; [put(b, q, tick(i % 2), .07, .4) for i, q in enumerate(np.arange(a, cue(117, 'ufo'), 1.0))]; a, e = S['halfhour']; [put(b, q, tick(i % 2), .16) for i, q in enumerate(np.arange(a, e-.1, .16))]
    q = cue(121, 'ghanti')-.05; t = tt(1.6); [put(b, q+o, (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*6))*np.exp(-t*3), .16, .2) for o, f in ((0, 830), (.42, 660))]
    for q in (cue(131, 'photo')-.1, cue(130)+.6, cue(130)+1.7, cue(130)+2.9): put(b, q, click(), .5); put(b, q+.05, filt(W(.12), 3000, 'high')*np.exp(-tt(.12)*30), .12)
    a, e = S['helisearch']; t = tt(e-a+.1); bed(a, e, filt(W(e-a+.1), 420)*np.clip(np.sin(2*np.pi*10.5*t), 0, 1)**2*5+engine(e-a+.1, 40)*.25, .22, 1, 1)
    # geiger
    def geig(a, e, r0, r1, g=.2):
        q = a
        while q < e: u = (q-a)/(e-a); q += rng.exponential(1/(r0+(r1-r0)*u)); put(b, q, click()*1.2, g*rng.uniform(.7, 1), .3)
    geig(cue(140)-.1, S['labitems'][1], 1.2, 1.2, .16); geig(S['radioactive'][0]+.5, cue(161), 2, 34, .24); geig(cue(161), S['radioactive'][1], 36, 30, .2); geig(*S['housescan'], 6, 9, .15); geig(S['crevice'][0]+1.5, cue(164), 1.5, 4, .16); geig(cue(164), cue(166), 24, 14, .15)
    for n in ('bar', 'beerproof'): a, e = S[n]; t = tt(.5); [put(b, a+rng.uniform(.5, e-a-1), np.sin(2*np.pi*rng.uniform(2500, 3400)*t)*np.exp(-t*13), .04, rng.uniform(-.6, .6)) for _ in range(5)]; bed(a, e, murmur(e-a+.1), .05, .5, .5)
    q = cue(211)-.1; t = tt(3); [put(b, q+i*.09, np.sin(2*np.pi*f*t)*np.exp(-t*2.2), .035, -.4+.2*i) for i, f in enumerate((1319, 1568, 1976, 2637))]; t = tt(1.4); [put(b, q_-.1, np.sin(2*np.pi*3150*t)*np.exp(-t*5)+.5*np.sin(2*np.pi*4720*t)*np.exp(-t*7), .07) for q_ in (cue(209, 'mint'), cue(213), cue(214))]
    a = cue(234)-.1; e = S['cooper'][1]; bed(a, e, filt(W(e-a+.1), 700)*2.2+hum(e-a+.1, 110)*.25, .11, .8, 1.2); put(b, cue(235, 'kud')-.2, gust(2), .35, -.4); bed(a, e, filt(W(e-a+.1), 6000, 'high'), .02)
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
