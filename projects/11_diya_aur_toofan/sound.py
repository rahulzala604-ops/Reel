"""Diya aur Toofan: synthesises the whole soundtrack from story.py. python3 sound.py out.wav"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from story import *
SR = 48000; n = int(SR * DUR); T = np.arange(n) / SR; rg = np.random.default_rng(7)
mix, wet = np.zeros((n, 2)), np.zeros((n, 2))
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lpf(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def put(x, t, g=1., pan=0., send=.3):
    i = int(t * SR); x = x[:n - i] * g; st = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1)
    mix[i:i + len(x)] += st; wet[i:i + len(x)] += st * send
w = wind(T); w = np.array(w)
# storm: low body + whistling bands that open with every gust, wide
for ch in (0, 1):
    a = rg.normal(0, 1, n); lo = bp(a, 70, 420); mid = bp(a, 420, 1100); hi = bp(rg.normal(0, 1, n), 1500, 4200)
    wh = np.sin(2 * np.pi * np.cumsum(430 + 230 * w + 25 * np.sin(2 * np.pi * .9 * T + ch)) / SR) * bp(rg.normal(0, 1, n), 2, 9) * 2.2
    s = .30 * lo * (.10 + w) + .22 * mid * w ** 1.6 + .10 * hi * w ** 2.1 + .030 * wh * w ** 1.5
    duck = 1 - .75 * ss(3.75, 4.05, T) * (1 - ss(4.28, 4.36, T)); calm = 1 - .85 * ss(6.8, 8.5, T); mix[:, ch] += 1.7 * s * duck * calm
    rain = bp(rg.normal(0, 1, n), 2500, 9000) * .016 + bp((rg.random(n) < .0016) * rg.normal(0, 1, n), 1200, 6000) * .35
    mix[:, ch] += rain * ss(.2, 1.4, T) * (1 - .93 * ss(7, 8.8, T)) * (1 - .6 * ss(3.75, 4.05, T) * (1 - ss(4.3, 5.2, T)))
# flame flutter while it fights
fl = bp(rg.normal(0, 1, n), 90, 700) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(9 + 16 * w) / SR)) ** 3
Hh = np.array([hero(t)[0] for t in T[::480]]); mix += (fl * np.interp(T, T[::480], Hh) * 1.5)[:, None]
# thunder: crack then roll
x = np.arange(int(3.2 * SR)) / SR; cr = rg.normal(0, 1, len(x))
put(bp(cr, 300, 5000) * np.exp(-x / .05), FLASH + .12, .28, -.2, .8)
roll = lpf(cr, 130) * (np.exp(-x / .9) * (1 + .7 * np.sin(2 * np.pi * 3.1 * x) * np.sin(2 * np.pi * 1.7 * x))) * np.minimum(x / .04, 1); put(roll, FLASH + .14, 3.0, .1, .4)
# heartbeat of the ember in the hush
for t, g in [(3.62, .22), (3.80, .14), (4.02, .17), (4.18, .11)]:
    x = np.arange(int(.3 * SR)) / SR; put(np.sin(2 * np.pi * (48 * x + 1.6 * (1 - np.exp(-x / .03)))) * np.exp(-x / .075), t, g, 0, .1)
def pluck(f, d=2.2, b=1.):                     # santoor-like struck string
    x = np.arange(int(d * SR)) / SR; y = 0
    for k in range(1, 9):
        for dt in (-.0008, .0009): y = y + np.sin(2 * np.pi * f * k * (1 + dt) * np.sqrt(1 + .0004 * k * k) * x + k) * np.exp(-x * (1.5 + 1.1 * k)) / k ** 1.25 * b ** (k - 1)
    return y * np.minimum(x / .002, 1) * .5
def whoomp():
    x = np.arange(int(.5 * SR)) / SR; return lpf(rg.normal(0, 1, len(x)), 500) * np.exp(-x / .09) * 1.2 + np.sin(2 * np.pi * (70 * x + 3 * (1 - np.exp(-x / .04)))) * np.exp(-x / .11) * .7
SA = 146.83; raga = [1, 9 / 8, 5 / 4, 3 / 2, 5 / 3]; note = lambda k: SA * 2 * raga[k % 5] * 2 ** (k // 5)
# the spark: airy shimmer following its flight
def shimmer(t0, t1, up):
    x = np.arange(int((t1 - t0) * SR)) / SR; u = x / x[-1]; f = 1700 + up * 900 * u + 130 * np.sin(2 * np.pi * 7 * x)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .35 + bp(rg.normal(0, 1, len(x)), 3000, 9000) * .5) * np.sin(np.pi * u) ** .7 * (.6 + .4 * np.sin(2 * np.pi * 19 * x))
put(shimmer(SPARK, IGN[0], 1), SPARK, .085, -.35, 1.); put(pluck(note(4), 1.5), SPARK, .13, 0, .9)
for i, t in enumerate(IGN):
    far = 1 / (1 + .16 * (i // 2)); pan = (-.6 if i % 2 == 0 else .6) * far
    put(whoomp(), t, .34 * far, pan, .3); put(pluck(note([0, 2, 3, 4, 5, 7, 8, 9, 10, 9, 10, 12, 13, 14][i])), t, .34 * far ** .6, pan, .6)
# temple bell
x = np.arange(int(2.6 * SR)) / SR; bell = sum(a * np.sin(2 * np.pi * SA * 2 * r * x) * np.exp(-x / d) for r, a, d in [(1, .7, 2.2), (2, .8, 1.5), (2.4, .45, 1.1), (3.01, .5, .8), (4.2, .35, .5), (5.43, .25, .3), (.5, .5, 2.4)]) * np.minimum(x / .002, 1)
put(bell, TEMPLE, .20, 0, .9); put(shimmer(TEMPLE, RETURN, -1), TEMPLE, .07, 0, 1.)
# homecoming: the diya flares, full chord
put(whoomp(), RETURN, .75, 0, .4)
for k, dt in [(0, 0), (3, .03), (5, .06), (7, .09), (10, .13)]: put(pluck(note(k), 1.6 if 0 else 2.5), RETURN + dt, .30, (k - 5) / 14, .7)
put(bell * .8, RETURN + .02, .10, 0, .9); put(pluck(note(12)), 9.18, .16, .2, .9); put(pluck(note(10)), 9.36, .12, -.2, .9)
put(shimmer(TEXT[0], TEXT[1], 1), TEXT[0], .07, 0, 1.); put(pluck(note(10)), TEXT[1], .16, .1, .9); put(pluck(note(15)), TEXT[1] + .16, .14, -.1, .9); put(pluck(note(5)), 10.55, .15, 0, .9)
# tanpura drone wakes with the first neighbour
env = .25 * ss(5.2, 6.2, T) + .75 * ss(6.2, 8.5, T)
for ch in (0, 1):
    d = 0
    for f, a in [(SA / 2, 1.), (SA, .8), (SA * 1.5, .5), (SA * 2, .35)]:
        for k in range(1, 8): d = d + a / k ** 1.2 * np.sin(2 * np.pi * f * k * (1 + .0007 * (ch - .5)) * T + k + ch) * (.6 + .4 * np.sin(2 * np.pi * (.31 + .11 * k) * T + k * 2 + ch))
    mix[:, ch] += .042 * d * env; wet[:, ch] += .02 * d * env
ir = rg.normal(0, 1, (int(1.8 * SR), 2)) * np.exp(-np.arange(int(1.8 * SR)) / SR / .42)[:, None]
for ch in (0, 1): ir[:, ch] = lpf(ir[:, ch], 5200)
ir /= np.sqrt((ir ** 2).sum(0)); mix += np.stack([fftconvolve(wet[:, c], ir[:, c])[:n] for c in (0, 1)], 1) * .8
for c in (0, 1): mix[:, c] = sosfilt(butter(2, 32, 'high', fs=SR, output='sos'), mix[:, c])
mix = np.tanh(mix * float(sys.argv[2]) if len(sys.argv) > 2 else mix * 1.4) * .74
mix *= (np.minimum(T / .03, 1) * (1 - ss(DUR - .7, DUR, T)))[:, None]
wavfile.write(sys.argv[1], SR, (mix * 32767).astype('<i2'))
