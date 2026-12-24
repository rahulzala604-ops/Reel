"""Sparse documentary score, synthesised: drone, low pulse, santoor notes on the turns. python3 score.py <project>"""
import json, sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
P = sys.argv[1]; tm = json.load(open(P + '/audio/timing.json')); SR = 48000; D = tm['total_duration']; n = int(D * SR); T = np.arange(n) / SR
L = {s['id']: s['start'] for s in tm['segments']}; E = {s['id']: s['end'] for s in tm['segments']}; rg = np.random.default_rng(2); mix = np.zeros((n, 2)); SA = 110.
def put(x, t, g, pan=0.):
    i = int(max(t, 0) * SR); x = x[:max(0, n - i)] * g; mix[i:i + len(x)] += np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1)
def env(ks): return np.interp(T, [k[0] for k in ks], [k[1] for k in ks])
def pluck(f, d=3.):
    x = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * f * k * np.sqrt(1 + .0004 * k * k) * x + k) * np.exp(-x * (1.1 + k)) / k ** 1.3 for k in range(1, 8)) * np.minimum(x / .003, 1)
def drum(f=55, d=.35): x = np.arange(int(.9 * SR)) / SR; return np.sin(2 * np.pi * (f * x + 2.2 * (1 - np.exp(-x / .03)))) * np.exp(-x / d * 2.2)
def tik(): x = np.arange(int(.08 * SR)) / SR; return sosfilt(butter(2, [1800, 6000], 'band', fs=SR, output='sos'), rg.normal(0, 1, len(x))) * np.exp(-x / .015)
# drone level follows the story; silence around both run-outs
hush = lambda i: [(L[i] - .5, 1), (L[i] - .1, .05), (E[i] + 1., .05), (E[i] + 2.2, 1)]
lev = env([(0, 0), (2, .5), (L[4], .9), (L[5], .4), (L[10], .5), (L[15], .55), (L[21], 1.), (L[23], .5), (L[26], 1.2), (L[28], .5), (L[33], .6), (L[35], 1.2), (D - 1.5, 1), (D, 0)]) * env([(0, 1)] + hush(11) + hush(31) + [(D, 1)])
minor = env([(0, 0), (L[15] - .3, 0), (L[15] + .5, 1), (L[17], 1), (L[17] + .8, 0), (L[28] - .3, 0), (L[28] + .5, 1), (L[33], 1), (L[33] + 1, 0), (D, 0)])
for ch in (0, 1):
    d = 0
    for f, a in [(SA / 2, 1.), (SA, .7), (SA * 1.5, .45), (SA * 2, .25)]:
        for k in range(1, 6): d = d + a / k ** 1.5 * np.sin(2 * np.pi * f * k * (1 + .0008 * (ch - .5)) * T + k) * (.65 + .35 * np.sin(2 * np.pi * (.13 + .05 * k) * T + 2 * k + ch))
    d = d + .35 * minor * np.sin(2 * np.pi * SA * 1.2 * (1 + .001 * ch) * T) + .35 * (1 - minor) * lev * np.sin(2 * np.pi * SA * 2.5 * (1 + .001 * ch) * T)
    mix[:, ch] += .05 * d * lev
bt = 60 / 92                                      # pulse sections: 2007 last over, the chase, 1983 -> 2013
for a, b, g in [(L[2], L[4], .35), (L[12], E[14], .45), (L[18], E[20], .7), (L[24], E[25] - .3, .7), (L[26] + .1, E[27], .8), (L[34], D - 2.5, .6)]:
    t = a; k = 0
    while t < b:
        if k % 4 in (0, 3): put(drum(52 if k % 4 == 0 else 78), t, .5 * g)
        if k % 2: put(tik(), t, .10 * g, .3)
        if g > .6: put(tik(), t + bt / 2, .05 * g, -.3)
        t += bt; k += 1
S = [1, 9 / 8, 5 / 4, 3 / 2, 5 / 3, 2, 9 / 4, 5 / 2, 3, 10 / 3, 4]
def phrase(t, ns, step=.42, g=.14):
    for k, x in enumerate(ns): put(pluck(SA * 2 * S[x]), t + k * step, g, .4 * (-1) ** k)
phrase(E[4] + .2, [0, 3, 5], .3, .2); phrase(L[5], [0, 2, 3]); phrase(L[7], [3, 2, 4]); phrase(L[9] + .3, [2, 3, 4, 5]); phrase(L[13], [3, 5, 7]); phrase(L[17], [0, 3, 4]); phrase(L[21], [3, 5, 6, 7, 8], .22, .2)
phrase(L[22], [2, 4, 5]); phrase(L[26], [0, 3, 5, 7, 8, 10], .2, .22); phrase(L[27], [5, 7, 8]); phrase(L[33], [5, 4, 3, 1], .8); phrase(L[34], [2, 3, 4], .5); phrase(L[35], [0, 2, 3, 5], .55, .18); phrase(E[35] + .4, [7, 8, 10], .5, .18)
ir = rg.normal(0, 1, (int(2.2 * SR), 2)) * np.exp(-np.arange(int(2.2 * SR)) / SR / .5)[:, None]; ir = sosfilt(butter(1, 4000, fs=SR, output='sos'), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
mix = mix * .8 + .45 * np.stack([fftconvolve(mix[:, c], ir[:, c])[:n] for c in (0, 1)], 1); mix *= .7 / np.abs(mix).max()
wavfile.write(P + '/audio/score.wav', SR, (mix * 32767).astype('<i2'))
