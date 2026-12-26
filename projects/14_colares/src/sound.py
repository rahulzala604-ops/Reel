"""Voice clean-up with the film's breaths + original score and effects, all synthesised -> build/mix.wav"""
import sys, subprocess as sp, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from plan import SH, END, GAPS, film, P
SR = 48000; N = int(END*SR); rng = np.random.default_rng(14); O = list(SH); q = film
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def note(m): return 440*2**((m-69)/12)
def put(b, t, x, g=1, pan=0):
    i = int(t*SR)
    if i < 0 or i >= b.shape[1]: return
    n = min(len(x), b.shape[1]-i); b[0, i:i+n] += x[:n]*g*np.sqrt((1-pan)/2)*1.41; b[1, i:i+n] += x[:n]*g*np.sqrt((1+pan)/2)*1.41
W = lambda d: rng.normal(0, 1, int(d*SR)); tt = lambda d: np.arange(int(d*SR))/SR
def fade(x, a=.8, b=.8): t = np.arange(len(x))/SR; return x*np.minimum(1, t/a)*np.minimum(1, (len(x)/SR-t)/b)
_c = {}
def piano(m, d=5):
    if m not in _c: t = tt(d); f = note(m); _c[m] = filt(sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)**.5*t)*np.exp(-t*(.6+.5*k))/k**1.7 for k in range(1, 9))*np.minimum(1, t/.005)*np.minimum(1, (d-t)/.4), 2200)
    return _c[m]
def strings(m, d, br=900):
    t = tt(d); f = note(m); x = np.zeros(len(t)); vib = .0025*np.sin(2*np.pi*5.1*t+rng.random()*6)*np.minimum(1, t/2)
    for det in (-.09, .0, .08): ph = 2*np.pi*np.cumsum(f*2**(det/12)*(1+vib))/SR+rng.random()*6; x += sum(np.sin(k*ph+k)/k**1.25 for k in range(1, 9))
    return filt(x*np.minimum(1, t/2.4)*np.minimum(1, (d-t)/2.6), br)/3
def drone(d): t = tt(d); return (np.sin(2*np.pi*36.7*t)+.7*np.sin(2*np.pi*55.3*t+1)+.35*np.sin(2*np.pi*73.9*t+np.sin(2*np.pi*.11*t)))*(.75+.25*np.sin(2*np.pi*.083*t))
def boom(d=3.4, f=34): t = tt(d); x = np.sin(2*np.pi*(f*t+10*(1-np.exp(-t*6))))*np.exp(-t*1.3)*np.minimum(1, t/.008); n = filt(W(d), 300)*np.exp(-t*5)*1.6; return x+n*.5
def heart(): x = np.zeros(int(.7*SR)); [x.__setitem__(slice(int(o*SR), int(o*SR)+int(.3*SR)), g*np.sin(2*np.pi*47*tt(.3))*np.minimum(1, tt(.3)/.008)*np.exp(-tt(.3)/.1)) for o, g in ((0, 1), (.26, .7))]; return x
def riser(d): t = tt(d); u = t/d; x = filt(W(d), 1800)*u**2.5*.9; ph = 2*np.pi*np.cumsum(180+520*u**2)/SR; return x+np.sin(ph)*u**3*.35+np.sin(ph*1.06)*u**3*.3
def taiko(): t = tt(1.1); return np.sin(2*np.pi*(62*t+5*(1-np.exp(-t*20))))*np.exp(-t*5)+filt(W(1.1), 700)*np.exp(-t*24)*.8
# score: D minor world (D2 = 38). [first shot, mood, level]; each mood lasts until the next one
SCORE = [('vill_dawn', 'still', .10), ('hut_calm', 'dread', .11), ('hut_beam', 'pulse', .14), ('hut_mark', 'mourn', .13), ('vill_beams', 'build', .15), ('title', 'theme', .24), ('map', 'mystery', .13), ('nights', 'dread', .14), ('beam_down', 'pulse', .14), ('marks_a', 'mourn', .13), ('chupa', 'build', .14), ('boats', 'mourn', .14), ('ch2', 'theme', .16), ('doctor', 'mystery', .12), ('patient', 'mourn', .12), ('marks_b', 'pulse', .12), ('statement', 'mystery', .12), ('docsight_a', 'wonder', .15), ('register', 'dread', .13), ('ch3', 'theme', .17), ('letter', 'march', .13), ('plate', 'mystery', .12), ('mosq', 'march', .12), ('look', 'dread', .15), ('cyl', 'wonder', .19), ('formation', 'build', .15), ('noanswer', 'still', .11), ('ch4', 'theme', .17), ('shutdown', 'march', .12), ('corridor', 'mystery', .12), ('interview', 'mourn', .10), ('empty', 'still', .055), ('open', 'mystery', .13), ('frames', 'dread', .13), ('ch5', 'theme', .16), ('orbit', 'wonder', .13), ('marks_c', 'build', .14), ('vault', 'dread', .15), ('statue', 'mourn', .13), ('plane', 'fly', .14), ('end', 'theme', .22)]
CHD = dict(still=[(0, 7), (0, 8)], dread=[(0, 1, 7), (-2, 5, 6), (0, 6, 7)], pulse=[(0, 7, 12), (0, 7, 13), (-4, 3, 8)], mourn=[(0, 7, 15), (-4, 8, 15), (3, 10, 14), (-5, 7, 11)], build=[(0, 7, 12), (1, 8, 13), (3, 10, 15), (4, 7, 13)], theme=[(0, 7, 12, 15), (-4, 3, 8, 15), (-7, 5, 8, 12)], mystery=[(0, 7, 14), (-4, 7, 12), (-2, 5, 14), (-5, 2, 11)], wonder=[(0, 7, 14, 21), (3, 10, 17, 22), (-4, 8, 15, 19), (-2, 10, 14, 17)], march=[(0, 7, 12), (0, 8, 12), (-2, 5, 10), (-5, 7, 11)], fly=[(0, 7, 14, 17), (-4, 8, 12, 19), (3, 10, 14, 19)])
def music():
    b = np.zeros((2, N+SR*9))
    for i, (n, m, lv) in enumerate(SCORE):
        a = SH[n][0]; e = SH[SCORE[i+1][0]][0] if i+1 < len(SCORE) else END; L = e-a; r = np.random.default_rng(i+5); ch = CHD[m]; k = max(1, round(L/6.5)); st = L/k
        for j in range(k):
            c = ch[j % len(ch)]; br = dict(wonder=1700, theme=1300, fly=1500, mourn=1100).get(m, 650)*(1+.8*j/k if m == 'build' else 1)
            for h, s in enumerate(c): put(b, a+j*st-.6*(a > 1), strings(50+s, st+2.8, br), lv*(1 if h == 0 else .6), r.uniform(-.6, .6))
            put(b, a+j*st-.4*(a > 1), filt(strings(38+c[0], st+2.6, 260), 210), lv*1.5)
        put(b, max(0, a-.5), fade(drone(L+1.5), 1.6, 1.4), lv*(1.0 if m in ('dread', 'pulse', 'build', 'still') else .45))
        if m in ('mystery', 'mourn', 'wonder', 'fly'):
            beat = dict(mystery=1.18, mourn=1.5, wonder=.72, fly=.8)[m]; sc = [0, 2, 3, 7, 8, 10, 12, 14]; d = int(r.integers(2, 6))
            for z in range(int(L/beat)):
                if z % 8 in (0, 1, 3, 6) or m == 'wonder': d = int(np.clip(d+r.choice([-2, -1, 1, 2]), 0, 7)); put(b, a+.3+z*beat, piano((74 if m == 'wonder' else 62)+sc[d]), lv*(.75 if z % 8 == 0 else .45), r.uniform(-.4, .4))
        if m == 'pulse': [put(b, a+z*1.08, heart(), lv*2.2) for z in range(int(L/1.08))]
        if m == 'march': [put(b, a+z*.62, taiko(), lv*(.95 if z % 4 == 0 else .35), .2*(-1)**z) for z in range(int(L/.62))]
        if m == 'build': [put(b, a+z*.5, taiko(), lv*.9*(z*.5/L)**1.5*(1 if z % 2 == 0 else .5), .3*(-1)**z) for z in range(int(L/.5))]
        if m == 'theme':   # four note motif: D - A - Bb - F
            for z, s in enumerate((62, 69, 70, 65) if L < 5 else (62, 69, 70, 65, 62, 69, 74, 72)): put(b, a+.9+z*.62, piano(s), lv*1.0, -.2); put(b, a+.9+z*.62, piano(s-12), lv*.7, .2)
        if m in ('fly', 'mystery'):
            bt = .31 if m == 'fly' else .59; [put(b, a+z*bt, filt(np.sin(2*np.pi*note(50+ch[int(z*bt/st) % len(ch)][z % 3])*tt(.4))+.3*np.sign(np.sin(2*np.pi*note(50)*tt(.4))), 700)*np.exp(-tt(.4)*10)*np.minimum(1, tt(.4)/.006), lv*.42, .5*np.sin(z*.7)) for z in range(int(L/bt))]
    n = int(3.6*SR); ir = rng.normal(0, 1, (2, n))*np.exp(-np.arange(n)/SR/.95); ir = np.stack([filt(x, 3000) for x in ir]); ir /= np.sqrt((ir**2).sum(1, keepdims=True)); return (b+.5*np.stack([fftconvolve(b[c], ir[c])[:b.shape[1]] for c in (0, 1)]))[:, :N]
def insects(d):
    t = tt(d); x = np.zeros(len(t))
    for f, rate, g in ((4300, 11, 1), (5100, 14.3, .6), (3650, 8.1, .5), (2350, 3.1, .35)): x += g*np.sin(2*np.pi*f*t)*np.clip(np.sin(2*np.pi*rate*t+rng.random()*6), 0, 1)**3*(.55+.45*np.sin(2*np.pi*t/(2.7+rng.random()*2)+rng.random()*6))
    return x
def wind(d, f=420): t = tt(d); return filt(W(d), f)*(.6+.4*np.sin(2*np.pi*.13*t+1)*np.sin(2*np.pi*.071*t))*6
def waves(d): t = tt(d); return filt(filt(W(d), 1500), 120, 'high')*(.25+.75*np.clip(np.sin(2*np.pi*.17*t+rng.random()*6), 0, 1)**1.5)*2.2
def beam(d): t = tt(d); return (np.sin(2*np.pi*88*t)+.6*np.sin(2*np.pi*132.7*t+.8*np.sin(2*np.pi*.4*t))+.25*np.sin(2*np.pi*1320*t)*(.5+.5*np.sin(2*np.pi*6.3*t))+.16*np.sin(2*np.pi*1987*t))*(.8+.2*np.sin(2*np.pi*4.4*t))+filt(filt(W(d), 6000), 2500, 'high')*.25
def fire(d): t = tt(d); return filt(W(d), 900)*1.4*(.7+.3*np.sin(2*np.pi*1.7*t))+filt(np.minimum(np.abs(W(d))**7*.004, 1.3), 2500, 'high')*.7
def engine(d, f=29): t = tt(d); return filt(np.sign(np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.5*t)))*(.75+.25*rng.random(len(t))), 210)
def click(): t = tt(.02); return filt(W(.02), 1800, 'high')*np.exp(-t*260)
def thud(): x = np.sin(2*np.pi*54*tt(.9))*np.minimum(1, tt(.9)/.004)*np.exp(-tt(.9)*4.5); n = filt(W(.12), 900); x[:len(n)] += .5*n; return x
def whoosh(d): x = filt(filt(W(d), 2000), 200, 'high'); t = np.linspace(0, 1, len(x)); return x*np.sin(np.pi*t)**2*3
def paper(d=.4): x = filt(filt(W(d), 6500), 1200, 'high'); t = tt(d); return x*(.4+.6*np.abs(np.sin(2*np.pi*7*t+1)))*np.sin(np.pi*t/d)
def reel(d): x = np.zeros(int(d*SR)); [x.__setitem__(slice(i, i+960), x[i:i+960]+click()[:len(x[i:i+960])]*(1 if k % 2 else .6)) for k, i in enumerate(range(0, len(x), SR//24))]; return x+filt(W(d), 500)*.12
def sfx():
    b = np.zeros((2, N+SR*6))
    def bed(a, e, x, g, f1=.6, f2=.6, pan=0): put(b, a, fade(x[:int((e-a)*SR)], f1, f2), g, pan)
    def over(f, names, g, **k):
        for n in names.split(): a, e = SH[n]; a = max(0, a-.25); e += .25; bed(a, e, f(e-a+.1), g, **k)
    over(insects, 'vill_dawn hut_calm hut_face vill_beams camp_dark nights skylights beam_down frozen fire queue docsight_a jeeps troop look meteor', .030); over(insects, 'hut_beam chupa blood', .012)
    over(waves, 'vill_dawn orbman map bay boats leave docsight_a mosq cyl formation meteor statue finale', .075); over(wind, 'orbman skylights boats cyl formation orbit plane empty corridor title end', .035); over(fire, 'fire', .16)
    a, e = SH['hut_beam'][0], q(22.0); bed(a, e, beam(e-a+.1), .085, 1.2, .25); put(b, a-1.6, riser(1.7), .16); put(b, a, boom(), .6); put(b, q(21.9), whoosh(.7), .3)
    for n, g in (('vill_beams', .035), ('orbman', .04), ('nights', .03), ('skylights', .045), ('beam_down', .085), ('chupa', .055), ('blood', .06), ('docsight_a', .03), ('docsight_b', .03), ('cyl', .05), ('formation', .03), ('look', .025)): bed(*SH[n], beam(SH[n][1]-SH[n][0]+.1), g, .5, .5)
    put(b, SH['beam_down'][0], boom(), .45); bed(q(21.4), q(28), filt(filt(W(7), 9000), 2500, 'high')*.5, .10, .05, 5)
    # cards and turning points
    for n in ('ch2', 'ch3', 'ch4', 'ch5'): put(b, SH[n][0]-1.0, riser(1.1), .10); put(b, SH[n][0]+.05, boom(), .62)
    put(b, SH['title'][0]-2.4, riser(2.5), .26); put(b, SH['title'][0]+.1, boom(4.2, 30), 1.0); put(b, SH['end'][0]+1.2, boom(4.2, 30), .6); put(b, q(92.1), boom(), .5); put(b, q(209.3), boom(), .5); put(b, SH['cyl'][0]-1.6, riser(1.7), .16); put(b, SH['cyl'][0]+.1, boom(4), .75); put(b, SH['frames'][0], boom(), .4)
    for i, n in enumerate(O[1:]): 
        if n not in ('title', 'empty', 'tape', 'ch2', 'ch3', 'ch4', 'ch5'): put(b, SH[n][0]-.25, whoosh(.55), .06, .4*(-1)**i)
    for t in (128.2, 130.7, 131.8, 134.4, 135.4, 137.0, 139.5): put(b, q(t), np.sin(2*np.pi*46*tt(.5))*np.exp(-tt(.5)*7)*np.minimum(1, tt(.5)/.006), .4); put(b, q(t), click(), .22)
    # typewriter, pens, papers, stamp, pins
    for n, k in (('statement', .55), ('files_a', .0), ('noanswer', .0)):
        a, e = SH[n]; z = a+.3
        while k and z < e-.5: put(b, z, click(), .30*rng.uniform(.6, 1), .15); put(b, z+.004, filt(W(.05), 500)*np.exp(-tt(.05)*70), .5); z += rng.uniform(.09, .2) if rng.random() < .93 else .7
    for n in 'files_a letter sketches papers register register_b open'.split(): [put(b, SH[n][0]+z, paper(.45), .10, rng.uniform(-.4, .4)) for z in np.arange(.4, SH[n][1]-SH[n][0]-.5, 2.1)]
    for n in ('letter', 'register', 'register_b'): a, e = SH[n]; bed(a+.8, e-.4, filt(filt(W(e-a), 5200), 1700, 'high')*(np.clip(np.sin(2*np.pi*4.3*tt(e-a))+.3*np.sin(2*np.pi*1.7*tt(e-a)), 0, 1)), .055, .1, .3)
    for z in np.arange(SH['mapdesk'][0]+.5, SH['mapdesk'][1]-.3, .19): put(b, z, click(), .16, rng.uniform(-.5, .5))
    put(b, q(282.0), thud(), 1.0); put(b, q(282.0), whoosh(.3), .15)
    a, e = SH['plate']; [put(b, a+.35+i*.0, np.sin(2*np.pi*f*tt(2.6))*np.exp(-tt(2.6)*g), .035) for i, (f, g) in enumerate(((1180, 1.6), (2790, 2.4), (4350, 3.6)))]
    # vehicles, boots, film reel, camera clicks, lights
    a, e = SH['jeeps']; bed(a, e+.4, engine(e-a+.5), .20, .8, .6, -.2); a, e = SH['troop']; [put(b, z, filt(W(.13), 900)*np.exp(-tt(.13)*35), .5, .3*(-1)**i) for i, z in enumerate(np.arange(a+.1, e, .5))]
    for n in ('filmcam', 'ch3', 'tape'): a, e = SH[n]; bed(a, e, reel(e-a+.1), .11 if n == 'filmcam' else .045, .3, .3)
    for t in (228.9, 229.35, 229.8, 294.0, 295.9, 297.0): put(b, q(t), click(), .5); put(b, q(t)+.06, filt(W(.1), 3000, 'high')*np.exp(-tt(.1)*32), .12)
    for z in np.arange(SH['corridor'][0]+.15, SH['corridor'][1]-.3, .34): put(b, z, thud(), .30, rng.uniform(-.4, .4)); put(b, z, click(), .4)
    a, e = SH['empty']; bed(a, e, filt(filt(W(e-a+.1), 7000), 900, 'high'), .035, 1, 1); a, e = SH['interview']; bed(a, e, np.sin(2*np.pi*100*tt(e-a+.1))*.5+np.sin(2*np.pi*200*tt(e-a+.1))*.25, .014)
    a, e = SH['vault']; bed(a, e, filt(np.sign(np.sin(2*np.pi*(47+6*np.sin(2*np.pi*.6*tt(e-a+.1)))*tt(e-a+.1))), 260), .05, .8, .8); put(b, SH['end'][0]+.5, thud(), .9)
    a, e = SH['plane']; t = tt(e-a+.1); eng = filt(np.sign(np.sin(2*np.pi*78*t+.6*np.sin(2*np.pi*.7*t)))+.5*np.sign(np.sin(2*np.pi*39*t)), 480)*(1-np.clip((t-(q(380.7)-a))/1.2, 0, 1)); bed(a, e, eng, .13, 1, .3)
    for t0, t1 in ((377.7, 380.5),): bed(q(t0), q(t1), filt(filt(W(t1-t0+.1), 2600), 700, 'high'), .06, .05, .05); put(b, q(t0), click(), .5); put(b, q(t1), click(), .5)
    a, e = SH['orbit']; [put(b, z, np.sin(2*np.pi*1650*tt(.09))*np.sin(np.pi*tt(.09)/.09), .035, .4) for z in np.arange(a+.6, e, 1.15)]; put(b, SH['meteor'][0]+1.2, whoosh(1.8), .16, -.3)
    return b[:, :N]
def voice():
    f = 'highpass=f=70,afftdn=nf=-34:nr=6,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=3200:t=q:w=1.2:g=1.8,acompressor=threshold=-22dB:ratio=2.4:attack=8:release=140:makeup=1.5,loudnorm=I=-15.5:TP=-2:LRA=8,aresample=48000'
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', P+'/audio/vo_raw.mp3', '-af', f, '-ac', '1', '-c:a', 'pcm_s16le', P+'/build/vo.wav'], check=True); x = wavfile.read(P+'/build/vo.wav')[1]/32768; o = []; p = 0
    for g, d in GAPS: i = int(g*SR); s = x[p:i].copy(); r = min(480, len(s)); s[-r:] *= np.linspace(1, 0, r); o += [s, np.zeros(int(round(d*SR)))]; p = i
    x = np.concatenate(o+[x[p:]]); return np.pad(x, (0, max(0, N-len(x))))[:N]
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: a, b_, d = ex.submit(voice), ex.submit(music), ex.submit(sfx); v, m, s = a.result(), b_.result(), d.result()
    h = int(.02*SR); e = np.sqrt(np.maximum(0, fftconvolve(v**2, np.ones(h)/h, 'same'))); w = int(.5*SR); g = np.clip(fftconvolve((e > .02).astype(float), np.hanning(w)/np.hanning(w).sum(), 'same')*1.6, 0, 1)
    rms = lambda x: np.sqrt((x**2).mean()); vr = rms(v[e > .02]); m *= vr*10**(-12.5/20)/rms(m); T = np.arange(N)/SR; fd = np.clip((END-.1-T)/2.4, 0, 1)
    s *= vr/.18*.5; mu = m*(1-.55*g)*fd; sf = s*(1-.35*g)*fd; out = mu+sf+v; db = lambda x: round(20*np.log10(x+1e-9), 1)
    print('voice', db(vr), 'music under', db(rms(mu[:, e > .02])/vr), 'music in pauses', db(rms(mu[:, e <= .02])/vr), 'sfx under', db(rms(sf[:, e > .02])/vr), 'sfx peak', round(np.abs(sf).max(), 2), 'peak', round(np.abs(out).max(), 2))
    for n, (a0, b0) in SH.items():
        i, j = int(a0*SR), min(N, int(b0*SR)); z = db(rms(sf[:, i:j])/vr), db(rms(mu[:, i:j])/vr); (z[0] > -11 or z[1] > -11 or n in ('title', 'end', 'empty')) and print('  ', n, 'sfx/music', z)
    out = np.tanh(out*1.02/.95)*.95 if np.abs(out).max() > .9 else out; save = lambda f, x: wavfile.write(P+'/build/'+f, SR, (np.clip(x.T, -1, 1)*32767).astype(np.int16)); save('mix_raw.wav', out); save('bed.wav', mu+sf)
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', P+'/build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000', '-c:a', 'pcm_s16le', P+'/build/mix.wav'], check=True)
