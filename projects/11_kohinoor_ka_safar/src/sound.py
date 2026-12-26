"""Voice clean-up + original score and sound effects, all synthesised -> build/mix.wav"""
import json, subprocess as sp, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
from scipy.io import wavfile
from kd import P, cue, TM
from plan import SC, END
SR = 48000; N = int(END*SR); rng = np.random.default_rng(7); S = {n: (a/30, b/30) for n, a, b in SC}
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def note(m): return 440*2**((m-69)/12)
def put(buf, t, x, g=1, pan=0):
    i = int(t*SR); 
    if i < 0 or i >= buf.shape[1]: return
    n = min(len(x), buf.shape[1]-i); buf[0, i:i+n] += x[:n]*g*np.sqrt((1-pan)/2)*1.41; buf[1, i:i+n] += x[:n]*g*np.sqrt((1+pan)/2)*1.41
def env(n, a, d): t = np.arange(n)/SR; return np.minimum(1, t/a)*np.exp(-np.maximum(0, t-a)/d)
_c = {}
def pluck(m, d=3.2):          # tanpura / santoor-like string with a jawari buzz
    if (m, d) not in _c:
        n = int(d*SR); f = note(m); t = np.arange(n)/SR; x = sum(np.sin(2*np.pi*f*k*(1+.00012*k*k)*t+k)*np.exp(-t*(.55+.24*k))*(1/k**.85)*(1+.7*np.exp(-((k-7)/3)**2)) for k in range(1, 18) if f*k < 9000); x *= np.minimum(1, t/.003); _c[(m, d)] = x/np.abs(x).max()
    return _c[(m, d)]
def pad(m, d):                # soft bowed strings
    n = int(d*SR); t = np.arange(n)/SR; f = note(m); x = np.zeros(n)
    for det in (-.06, .0, .07): ph = 2*np.pi*f*2**(det/12)*t+rng.random()*6+.8*np.sin(2*np.pi*4.6*t)*.012*f/100; x += sum(np.sin(k*ph)/k**1.5 for k in range(1, 8))
    e = np.minimum(1, t/1.6)*np.minimum(1, (d-t)/1.8); return filt(x*e, 1500)/3
def flute(m, d):
    n = int(d*SR); t = np.arange(n)/SR; f = note(m); vib = 1+.004*np.sin(2*np.pi*5.2*t)*np.minimum(1, t/.5); ph = 2*np.pi*np.cumsum(f*vib*(1-.03*np.exp(-t*16)))/SR; x = np.sin(ph)+.28*np.sin(2*ph)+.08*np.sin(3*ph)+.05*filt(rng.normal(0, 1, n), 2500); return x*np.minimum(1, t/.09)*np.minimum(1, (d-t)/.25)
def drum(f=62, d=.5, slap=0): n = int(d*2.2*SR); t = np.arange(n)/SR; x = np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*28))/28*2))*np.exp(-t/(d*.36)); return x+slap*filt(rng.normal(0, 1, n), 1800, 'high')*np.exp(-t*70)
D = 50                        # tonic D3 = Sa
MOOD = dict(d3_room='mys', claims='mys', bachcha='sad', river='calm', mystery='mys', order1628='royal', scale='royal', d3_throne='royal', rubies='royal', delhi='royal', persia='war', sack='war', loot='war', caravan='mys', blood='war', years='war', shuja='sad', kashmir='royal', ranjit='royal', lahore1839='sad', company='war', table1849='sad', treaty='sad', dalhousie='mys', medea='calm', expo='royal', d3_cut='mys', crowns='royal', court='mys', camilla='calm', route='royal', d3_end='sad')
# scales as semitones from Sa: Bhairav, Yaman, Bhairavi, Pilu-ish
SCL = dict(mys=[0, 1, 4, 5, 7, 8, 11, 12], royal=[0, 2, 4, 6, 7, 9, 11, 12], war=[0, 1, 3, 5, 7, 8, 10, 12], sad=[0, 2, 3, 5, 7, 8, 11, 12], calm=[0, 2, 4, 5, 7, 9, 10, 12])
CH = dict(mys=[(0, 7, 12), (1, 8, 13), (0, 7, 12), (-4, 4, 8)], royal=[(0, 7, 16), (2, 9, 18), (-1, 7, 14), (0, 7, 12)], war=[(0, 7, 15), (-4, 8, 12), (-2, 5, 10), (0, 7, 12)], sad=[(0, 7, 15), (-4, 8, 12), (5, 8, 12), (-5, 7, 11)], calm=[(0, 7, 16), (5, 9, 12), (-2, 5, 10), (0, 7, 12)])
def music():
    b = np.zeros((2, N+SR*8)); drone = np.zeros_like(b); t = 0; i = 0
    while t < END-3:          # tanpura: Pa Sa Sa sa
        for j, m in enumerate((D-5, D, D, D-12)): put(drone, t+j*.92+rng.uniform(-.01, .01), pluck(m, 4.6), .16, (-.3, .2, .3, -.1)[j])
        t += 3.68
    for n, a, e in [(n, *S[n]) for n, _, _ in SC]:
        md = MOOD[n]; q = SCL[md]; L = e-a; k = max(1, round(L/5.2)); st = L/k; r = np.random.default_rng(len(n)*31+int(a))
        for i in range(k):
            for m, g in zip(CH[md][i % 4], (.15, .085, .06)): put(b, a+i*st, pad(D-12+m if m < 8 else D+m-12, st+1.6), g, r.uniform(-.4, .4))
        beat = dict(war=.5, royal=.62, mys=.8, sad=.95, calm=.7)[md]; nb = int(L/beat); deg = int(r.integers(0, 4))
        for i in range(nb):   # sparse melody that walks the raga
            T = a+i*beat
            if md in ('royal', 'calm') and i % 8 not in (3, 7): deg = int(np.clip(deg+r.choice([-2, -1, 1, 1, 2]), 0, 7)); put(b, T, pluck(D+12+q[deg], 2.2), .085*(1.2 if i % 4 == 0 else .8), r.uniform(-.5, .5))
            if md in ('mys',) and i % 6 in (0, 1, 3): deg = int(np.clip(deg+r.choice([-1, 1, 2, -2]), 0, 7)); put(b, T, pluck(D+12+q[deg], 3.4), .07, r.uniform(-.5, .5))
            if md == 'sad' and i % 5 == 0: deg = int(np.clip(deg+r.choice([-2, -1, 1, 2]), 0, 7)); put(b, T, flute(D+12+q[deg], beat*4.2), .042, .15)
            if md == 'war':
                put(b, T, drum(58, .55, .1), (.42, .12, .2, .3, .1, .3, .2, .12)[i % 8]); 
                if i % 8 in (3, 6, 7): put(b, T+beat/2, drum(96, .25, .3), .14, .3)
                if i % 4 == 0: put(b, T, pluck(D-12+q[int(r.integers(0, 5))], 2), .12)
            if md == 'royal' and i % 8 in (0, 3, 5): put(b, T, drum(72 if i % 8 == 0 else 104, .4, .14), .17)
    w = b+drone; ir = rng.normal(0, 1, (2, int(2.6*SR)))*np.exp(-np.arange(int(2.6*SR))/SR/.55); ir = np.stack([filt(x, 3800) for x in ir]); ir /= np.sqrt((ir**2).sum(1, keepdims=True))
    wet = np.stack([fftconvolve(w[c], ir[c])[:w.shape[1]] for c in (0, 1)]); return (w+.34*wet)[:, :N]
def sfx():
    b = np.zeros((2, N+SR*4)); last = {}; W = lambda n: rng.normal(0, 1, int(n*SR))
    def whoosh(d=.5): x = filt(filt(W(d), 2600), 300, 'high'); t = np.linspace(0, 1, len(x)); return x*np.sin(np.pi*t)**2*3
    def pop_(): t = np.arange(int(.11*SR))/SR; return np.sin(2*np.pi*(420*t+1500*t*t))*np.exp(-t*38)*np.minimum(1, t/.002)
    def thud(): return drum(70, .34, .5)+.4*np.pad(filt(W(.09), 900), (0, int(.34*2.2*SR)-int(.09*SR)))
    def pen(): x = filt(filt(W(.42), 5200), 1500, 'high'); t = np.arange(len(x))/SR; return x*(.5+.5*np.sin(2*np.pi*9*t))*np.minimum(1, (.42-t)/.1)
    def click(): t = np.arange(int(.02*SR))/SR; return filt(W(.02), 1800, 'high')*np.exp(-t*260)
    def boom(): t = np.arange(int(1.8*SR))/SR; return np.sin(2*np.pi*(44*t+9*(1-np.exp(-t*6))))*np.exp(-t*2.3)*np.minimum(1, t/.01)
    def ting(): t = np.arange(int(1.6*SR))/SR; return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(3+i))/(i+1) for i, f in enumerate((2093, 3136, 4186, 5274)))
    for t, k in json.load(open(P+'/build/events.json')):
        gap = dict(pop=.22, slide=.3, thud=.25, pen=.3, type=.6, boom=1)[k]
        if t-last.get(k, -9) < gap: continue
        last[k] = t; p = rng.uniform(-.35, .35)
        if k == 'pop': put(b, t, pop_(), .16, p)
        elif k == 'slide': put(b, t, whoosh(.32), .16, p)
        elif k == 'thud': put(b, t+.1, thud(), .5)
        elif k == 'pen': put(b, t, pen(), .13, p)
        elif k == 'boom': put(b, t, boom(), .6)
        elif k == 'type': [put(b, t+i*.083, click(), .22*rng.uniform(.6, 1), .2) for i in range(9)]
    for n, a, e in [(n, *S[n]) for n, _, _ in SC][1:]: put(b, a-.25, whoosh(.55), .22, rng.uniform(-.3, .3))
    for n in ('sack', 'years', 'lahore1839', 'table1849'):   # projector
        a, e = S[n]; a = TM[37]['s'] if n == 'years' else a; e = TM[52]['s'] if n == 'lahore1839' else e; [put(b, t, click(), .07*rng.uniform(.7, 1), -.1) for t in np.arange(a, e-.05, 1/16)]
    for l, w in ((1, 'kohinoor'), (6, 'heere'), (9, 'raja'), (20, 'kohinoor'), (32, 'koh'), (44, 'kohinoor'), (74, 'laalach')): put(b, cue(l, w)-.05, ting(), .06, .1)
    a, e = S['sack']; x = filt(W(e-a-1.6), 500)*(.6+.4*filt(np.abs(W(e-a-1.6)), 3)); put(b, a+1.6, x*np.minimum(1, np.minimum(np.linspace(0, 9, len(x)), np.linspace(9, 0, len(x)))), .30)   # fire
    for n in ('river', 'medea'): a, e = S[n]; x = filt(W(e-a), 700); t = np.arange(len(x))/SR; put(b, a, x*(.55+.45*np.sin(2*np.pi*.23*t))*np.minimum(1, np.minimum(t, (e-a)-t)), .13)   # water
    for t in np.arange(S['dalhousie'][0]+.2, cue(59, 'kapde')-.2, .56): [put(b, t+o, drum(150, .07, .5), .10, .2) for o in (0, .13, .26)]   # hooves
    a, e = cue(64, 'dobara'), cue(65, 'lagbhag'); x = filt(filt(W(e-a), 5200), 2400, 'high'); t = np.arange(len(x))/SR; put(b, a, x*(.7+.3*np.sin(2*np.pi*23*t))*np.minimum(1, np.minimum(t*2, (e-a-t)*3)), .05)   # grinding wheel
    for t in (cue(54)+.2, cue(54)+.6, cue(54)+1.2, cue(54)+1.6): put(b, t, drum(52, .5, .9), .28, rng.uniform(-.6, .6))
    return b[:, :N]
def voice():
    f = 'highpass=f=75,afftdn=nf=-32:nr=8,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=140:makeup=1.5,loudnorm=I=-15.5:TP=-2:LRA=8,aresample=48000'
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', P+'/audio/vo_raw.mp3', '-af', f, '-ac', '1', '-c:a', 'pcm_s16le', P+'/build/vo.wav'], check=True); x = wavfile.read(P+'/build/vo.wav')[1]/32768; return np.pad(x, (0, max(0, N-len(x))))[:N]
if __name__ == '__main__':
    v, m, s = voice(), music(), sfx(); h = int(.02*SR); e = np.sqrt(np.convolve(v**2, np.ones(h)/h, 'same')); g = (e > .02).astype(float); w = int(.35*SR); g = np.minimum(1, fftconvolve(g, np.hanning(w)/np.hanning(w).sum(), 'same')*1.6)
    rms = lambda x: np.sqrt((x**2).mean()); vr = rms(v[e > .02]); m *= vr*10**(-15/20)/rms(m); duck = 1-.50*np.clip(g, 0, 1); T = np.arange(N)/SR; fade = np.minimum(1, T/1.2)*np.clip((END-.1-T)/2.2, 0, 1)
    s *= vr*.9/.18*.55; mu = m*duck*fade; out = mu+s*fade+v; print('voice dB', 20*np.log10(vr), 'music under voice', 20*np.log10(rms(mu[:, e > .02])/vr), 'music in pauses', 20*np.log10(rms(mu[:, e <= .02])/vr), 'sfx peak', np.abs(s).max(), 'peak', np.abs(out).max())
    out = np.tanh(out*1.02/.95)*.95 if np.abs(out).max() > .9 else out; wavfile.write(P+'/build/mix_raw.wav', SR, (np.clip(out.T, -1, 1)*32767).astype(np.int16)); wavfile.write(P+'/build/music.wav', SR, (np.clip((mu+s*fade).T, -1, 1)*32767).astype(np.int16))
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', P+'/build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000', '-c:a', 'pcm_s16le', P+'/build/mix.wav'], check=True)
