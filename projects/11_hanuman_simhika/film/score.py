"""Original score and sound effects, synthesised in numpy and timed to the shots. -> audio/score.wav"""
import numpy as np, os
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 44100; T = 47.0; N = int(SR * T); rng = np.random.default_rng(3)
dry, wet = np.zeros((N, 2)), np.zeros((N, 2))
def tt(d): return np.arange(int(SR * d)) / SR
def flt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def put(x, at, g=1, pan=0, rv=.3):
    i = int(at * SR); x = x[:max(0, N - i)] * g; s = np.c_[x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)] * 1.41
    dry[i:i + len(x)] += s; wet[i:i + len(x)] += s * rv
def env(t, a, r): d = t[-1]; return np.clip(t / a, 0, 1) * np.clip((d - t) / r, 0, 1)
D = 146.83; hz = lambda n: D * 2 ** (n / 12)
def drum(f=62, d=1.4, hard=1): t = tt(d); return np.sin(2 * np.pi * (f * t + f * 1.4 * (1 - np.exp(-t * 28)) / 28)) * np.exp(-t * 3.6) + .35 * hard * flt(rng.normal(0, 1, len(t)), 900) * np.exp(-t * 32)
def tak(f=330): t = tt(.25); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 26) + .7 * flt(rng.normal(0, 1, len(t)), [900, 5000], 'band') * np.exp(-t * 45))
def saws(f, d, cut, n=5, det=.006):
    t = tt(d); x = sum(2 * ((f * (1 + det * (k - n // 2) / 2) * t + rng.random()) % 1) - 1 for k in range(n)) / n; return flt(x, cut)
def pad(notes, at, d, g, cut=900, a=1.2, r=1.5):
    for i, n in enumerate(notes):
        for s in (-1, 1): x = saws(hz(n), d, cut); put(x * env(tt(d)[:len(x)], a, r), at, g / len(notes), s * .5, .6)
def braam(n, at, d, g):
    t = tt(d); x = saws(hz(n), d, 1500, 7, .012) + saws(hz(n - 12), d, 700, 5); lo = flt(x, 220); k = np.exp(-t * 1.6); put(np.tanh(1.6 * (x * k + lo * (1 - k))) * env(t, .04, d * .6), at, g, 0, .5)
def shankh(at, d, g, n=0):
    t = tt(d); gl = 1 - .06 * np.exp(-t * 5) + .004 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t - .6, 0, 1); ph = 2 * np.pi * np.cumsum(hz(n) * 2 * gl) / SR
    x = sum(a * np.sin(k * ph) for k, a in ((1, 1), (2, .55), (3, .32), (4, .16), (5, .08))) + .05 * flt(rng.normal(0, 1, len(t)), [400, 1800], 'band'); put(np.tanh(x) * env(t, .35, .7) * (.8 + .2 * np.clip(t / d * 2, 0, 1)), at, g, .1, .9)
def flute(seq, at, g):
    d = sum(b for _, b in seq); t = tt(d); f = np.zeros(len(t)); a = np.zeros(len(t)); p = 0
    for n, b in seq:
        i, j = int(p * SR), int((p + b) * SR); f[i:j] = hz(n) * 2; u = np.arange(len(f[i:j])) / SR; a[i:j] = .75 + .25 * np.sin(np.pi * u / b); p += b
    k = np.ones(int(.07 * SR)); k /= len(k); f = np.convolve(np.pad(f, len(k), 'edge'), k, 'same')[len(k):-len(k)]; a = np.convolve(a, k, 'same')
    f *= 1 + .006 * np.sin(2 * np.pi * 5.4 * t) * np.clip(np.sin(t * .9) + .4, 0, 1); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + .28 * np.sin(2 * ph) + .08 * np.sin(3 * ph) + .10 * flt(rng.normal(0, 1, len(t)), [1500, 5000], 'band'); put(x * a * env(t, .15, .8), at, g, -.1, .9)
def bell(n, at, g, d=4): t = tt(d); f = hz(n) * 4; put(sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * q) for r, a, q in ((1, 1, 1.2), (2.01, .5, 2), (2.76, .4, 2.6), (5.4, .2, 5))), at, g, rng.uniform(-.5, .5), .9)
def pluck(n, at, g, d=3.5):
    f = hz(n); L = int(SR / f); b = rng.uniform(-1, 1, L); M = int(SR * d); y = np.zeros(M)
    for s in range(0, M, L): e = min(L, M - s); y[s:s + e] = b[:e]; b = .497 * (b + np.roll(b, 1))
    put(y * env(tt(d)[:M], .004, .5), at, g, rng.uniform(-.3, .3), .5)
def noise(at, d, f, g, a, r, kind='band', pan=0): t = tt(d); put(flt(rng.normal(0, 1, len(t)), f, kind) * env(t, a, r), at, g, pan, .4)
def thunder(at, g): t = tt(3); x = flt(rng.normal(0, 1, len(t)), 160, 'low') * 5 * np.exp(-t * 1.3) * (.6 + .4 * np.sin(t * 13 + np.sin(t * 7) * 3)); put(x * np.clip(t / .03, 0, 1), at, g, rng.uniform(-.4, .4), .6)
def splash(at, g, d=2.2): t = tt(d); put(flt(rng.normal(0, 1, len(t)), [300, 6000], 'band') * np.exp(-t * 2.3) * np.clip(t / .03, 0, 1), at, g, 0, .4)
def boom(at, g): t = tt(3.5); put(np.sin(2 * np.pi * (34 * t + 70 * (1 - np.exp(-t * 9)) / 9)) * np.exp(-t * 1.3), at, g, 0, .3); put(drum(50, 2, 2), at, g * .6)
def roar(at, d, g):
    t = tt(d); f = 58 + 26 * np.sin(np.pi * t / d) + 5 * flt(rng.normal(0, 1, len(t)), 25) * 6; ph = np.cumsum(f) / SR; x = 2 * (ph % 1) - 1 + .8 * (2 * ((ph * 1.51) % 1) - 1) + .9 * rng.normal(0, 1, len(t)) * (.5 + .5 * np.sin(2 * np.pi * 27 * t))
    y = flt(x, [90, 420], 'band') * 1.6 + flt(x, [700, 1500], 'band') * .7; put(np.tanh(2.2 * y) * env(t, .25, d * .5), at, g, 0, .8)
def whoosh(at, d, g): t = tt(d); c = np.sin(np.pi * t / d) ** 2; x = rng.normal(0, 1, len(t)); put((flt(x, [200, 900], 'band') * (1 - c) + flt(x, [700, 3500], 'band') * c) * c, at, g, 0, .4)
def groove(at, end, bpm, g, dens=1):
    b = 60 / bpm / 2; k = 0
    pat = 'D.tkD.t.D.D.tkt.'
    while at < end:
        c = pat[k % 16]; a = g * (1 if k % 16 in (0, 8) else .7)
        if c == 'D': put(drum(66 if k % 16 else 52, 1.1), at, a, 0, .35)
        if c == 't' and dens: put(tak(300), at, a * .5, -.4, .3)
        if c == 'k' and dens: put(tak(420), at, a * .45, .4, .3)
        at += b; k += 1
# --- beds
t = tt(T); sea = flt(rng.normal(0, 1, N), [120, 900], 'band') * (.55 + .45 * np.sin(2 * np.pi * t / 5.3)); wind = flt(rng.normal(0, 1, N), [350, 800], 'band') * (.5 + .5 * np.sin(2 * np.pi * t / 3.7 + 1))
lvl = np.interp(t, [0, 1, 5, 5.3, 8.5, 26.9, 27.3, 28, 31.5, 36, 45, 47], [0, .16, .2, .06, .14, .16, .0, .03, .12, .06, .06, 0]); put((sea + wind * .8) * lvl, 0, 1, 0, .2)
# 1 flight
pad([-12, -5, 0], 0, 5.6, .30, 500, 2, 1.2); [pluck(n, .3 + i * .55, .22) for i, n in enumerate([-5, 0, 0, -12, -5, 0, 0, -12])]; thunder(1.0, .5); thunder(3.6, .5); whoosh(2.2, 2.4, .5); put(drum(48, 1.6), 3.0, .5); put(drum(48, 1.6), 4.0, .6); put(drum(54, 1.6), 4.5, .5)
# 2 sense
pad([-12, -11, 12], 5.1, 3.5, .20, 420, 1.2, .5); [put(drum(44, .5, 0), 5.3 + i * .85 + o, .7 - o * .8, 0, .1) for i in range(4) for o in (0, .22)]; bell(13, 6.9, .05)
# 3 shadow is caught
pad([-12, -6, 1], 8.5, 5, .30, 600, 1.0, .8); whoosh(9.4, 1.0, .5); splash(10.15, .55); braam(-12, 10.2, 2, .4); boom(11.1, 1.0); braam(-11, 11.1, 2.6, .6); [put(drum(50, 1), 12.0 + i * .37, .4 + .12 * i) for i in range(4)]
# 4 Simhika rises
pad([-12, -11, -5, 1], 13.5, 5.2, .36, 900, .6, .4); [thunder(x, .6) for x in (14.0, 15.9, 17.4)]; noise(13.7, 3.4, 260, 1.1, 2.2, 1, 'low'); splash(14.8, .4, 3); groove(13.5, 18.4, 104, .55, 0); roar(16.1, 2.3, .55); braam(-12, 13.5, 2.4, .5); braam(-11, 15.8, 2.4, .5)
# 5 Hanuman grows
pad([-12, 0, 7, 12], 18.5, 2.6, .42, 1500, .3, .5); pad([-10, 2, 9, 14], 20.8, 2.8, .46, 2200, .3, .3); shankh(18.8, 2.6, .30); shankh(21.2, 2.1, .30, 7); groove(18.5, 23.4, 132, .75); thunder(19.4, .5); boom(22.2, .8); thunder(22.2, .5)
# 6 dive, jaws shut
groove(23.5, 26.9, 160, .75); pad([-12, -5, 1, 8], 23.5, 3.5, .40, 1800, .3, .1); x = tt(3.4); put(np.sin(2 * np.pi * np.cumsum(200 * 2 ** (x / 1.7)) / SR) * (x / 3.4) ** 2, 23.6, .10, 0, .6); whoosh(25.0, 2.1, .7); boom(27.1, 1.1); put(tak(140), 27.1, 1.2)
# 7 light from inside
[put(drum(44, .5, 0), 28.0 + p + o, (.8 if o == 0 else .55), 0, .1) for p in (0, .8, 1.5, 2.1, 2.6, 3.0, 3.3) for o in (0, .18)]; x = tt(3.9); put(flt(rng.normal(0, 1, len(x)), [3000, 9000], 'band') * (x / 3.9) ** 3, 28.05, .5, 0, .5); pad([0, 7, 12, 19], 28.6, 3.4, .5, 3000, 3.0, .08); roar(29.8, 2.2, .45); [bell(n, 29 + i * .3, .05) for i, n in enumerate([0, 2, 4, 7, 9, 12, 14, 16, 19])]
# 8 release
boom(31.95, 1.2); splash(32.0, .7, 3.5); shankh(32.1, 3.6, .34); pad([-12, 0, 4, 7, 12], 32, 2.2, .6, 2800, .03, .5); pad([-7, 5, 9, 12, 17], 34, 2.6, .55, 2400, .2, 1.4); groove(32, 35.6, 120, .7); [bell(n, 32.1 + i * .45, .10) for i, n in enumerate([0, 4, 7, 12, 7, 4, 12, 16])]
# 9-10 peace: bansuri in Bhupali
pad([-12, 0, 4, 7], 35.8, 4.4, .30, 900, 1.2, 1.4); pad([-5, 2, 7, 11], 39.4, 3.2, .28, 900, 1.2, 1.2); pad([-12, 0, 4, 7], 42, 5, .30, 900, 1.2, 3); flute([(7, .7), (9, .5), (12, 1.3), (9, .4), (7, .6), (4, 1.2), (2, .4), (4, .5), (7, 1.0), (4, .4), (2, .5), (0, 2.6)], 36.1, .20); [pluck(n, 36 + i * .6, .16) for i, n in enumerate([-5, 0, 0, -12] * 4)]; [bell(n, a, .07) for n, a in ((12, 37.6), (7, 39.5), (12, 42.6), (16, 42.9), (19, 43.2))]
x = tt(2.8); ir = np.stack([rng.normal(0, 1, len(x)) * np.exp(-x * 2.4) for _ in (0, 1)], 1); ir = flt(ir.T, 5200).T; ir /= np.sqrt((ir ** 2).sum(0))
mixd = dry + .55 * np.stack([fftconvolve(wet[:, c], ir[:, c])[:N] for c in (0, 1)], 1); mixd[int(27.45 * SR):int(28 * SR)] *= .35
mixd = flt(mixd.T, 28, 'high').T; mixd = np.tanh(mixd / np.percentile(np.abs(mixd), 99.7) * .95); mixd[-SR:] *= np.linspace(1, 0, SR)[:, None]
o = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio', 'score.wav'); wavfile.write(o, SR, (mixd * .9 * 32767).astype('i2')); print('ok', mixd.std())
