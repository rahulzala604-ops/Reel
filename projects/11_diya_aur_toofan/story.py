"""One clock for picture and sound: every event of the film lives here."""
import numpy as np
FPS, DUR = 30, 11.5
W, L, Z0, N = 1.15, 1.7, 1.5, 14            # lane half-width, house length, first house, side diyas
WICK = np.array([0.0, 0.655, -0.10])         # hero wick
FLASH = 1.30                                 # lightning
SPARK = 4.35                                 # the wind takes the spark
IGN = [5.25, 5.68, 6.02, 6.29, 6.51, 6.69, 6.84, 6.97, 7.08, 7.18, 7.27, 7.35, 7.42, 7.48]
TEMPLE = 7.66
TEXT = (8.95, 9.95)                         # a spark writes the greeting in the sky
RETURN = 8.42                                # a spark comes home
GUSTS = [(0.62, .75), (1.75, .9), (2.55, 1.05), (3.3, 1.2), (4.3, .85)]

def ss(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def keys(t, ks):
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if t <= b: return va + (vb - va) * ss(a, b, t)
    return ks[-1][1]
def wind(t):
    w = 0.10 + 0.25 * ss(.4, 1.6, t) * (1 - ss(6.8, 8.2, t))
    for g, a in GUSTS:
        w += a * np.where(t < g, 0, (1 - np.exp(-np.maximum(t - g, 0) / .07)) * np.exp(-np.maximum(t - g, 0) / .42))
    return w
def flash(t):
    f = 0
    for d, a in [(0, 1.), (.13, .55), (.24, .9)]:
        x = t - FLASH - d
        f += a * np.exp(-x / .07) if x >= 0 else 0
    return f
def diya(i):
    side = -1 if i % 2 == 0 else 1
    return np.array([side * (W - .20), 0.445, Z0 + L * (i // 2)])
TEMPLE_P = np.array([0, 1.0, 13.0])

def catch(t, t0):                            # how a flame takes: pop, overshoot, settle
    x = t - t0
    if x < 0: return 0.
    return float((1 - np.exp(-x / .06)) * (1 + .9 * np.exp(-x / .16)))
def hero(t):
    """height, bend(rad), brightness, eye openness"""
    H = keys(t, [(0, .17), (.62, .18), (.85, .12), (1.3, .165), (1.75, .165), (1.95, .095), (2.4, .135),
                 (2.55, .135), (2.75, .07), (3.2, .10), (3.3, .10), (3.5, .040), (4.0, .031), (4.3, .040), (4.5, .031), (RETURN, .038)])
    if t > RETURN: H = .04 + .17 * catch(t, RETURN)
    bend = 1.05 * np.tanh(.95 * wind(t)) + .10 * np.sin(9 * t) + .05 * np.sin(23 * t)
    if t > RETURN: bend *= .55
    I = (H / .17) ** 1.5 * (1 + .07 * np.sin(31 * t) + .05 * np.sin(47 * t + 1))
    eye = keys(t, [(0, 1), (.6, 1), (.75, .3), (1.2, 1), (1.7, 1), (1.85, .22), (2.3, .8), (2.5, .8), (2.65, .2),
                   (3.1, .6), (3.3, .5), (3.42, .08), (4.05, .08), (4.25, .8), (8.42, 1.0)])
    for b in (.30, 5.0, 7.0, 9.1):
        eye *= 1 - .95 * np.exp(-((t - b) / .05) ** 2)
    if 9.15 < t < 9.75 or t > 10.55: eye = 2.          # happy eyes
    return H, bend, I, float(np.clip(eye, .06, 2))
def camera(t):
    k = lambda ks: keys(t, ks)
    pos = np.array([k([(0, -.05), (4.2, .04), (6.6, .10), (10, 0)]),
                    k([(0, .80), (4.25, .74), (5.3, 1.02), (7.4, 1.38), (8.3, 1.36), (9.6, .92)]),
                    k([(0, -1.18), (3.9, -.74), (4.25, -.74), (5.3, -1.75), (7.5, -2.3), (8.3, -2.3), (9.6, -1.22), (11.5, -1.13)])])
    look = np.array([k([(0, 0), (4.2, .02), (10, 0)]),
                     k([(0, .77), (3.9, .72), (4.25, .72), (5.3, .92), (7.2, 1.10), (8.3, 1.08), (9.6, .84)]), 0.])
    foc = k([(0, 1.55), (4.25, 1.55), (5.3, 1.38), (7.4, 1.32), (10, 1.3)])
    s = .010 * float(wind(t)) + .02 * float(flash(t - .25))
    pos += s * np.array([np.sin(37 * t), np.sin(43 * t + 1), 0])
    return pos, look, foc

# ---- sparks: list of (t0, t1, path(u))
def _path(a, b, lift, swirl, ph):
    a, b = np.array(a, float), np.array(b, float)
    def f(u):
        e = u ** .85
        p = a + (b - a) * e + np.array([0, lift * 4 * u * (1 - u), 0])
        r = swirl * np.sin(np.pi * u)
        return p + r * np.array([np.sin(ph + 9 * u), .7 * np.cos(ph + 9 * u), 0])
    return f
def sparks():
    out = [(SPARK, IGN[0], _path(WICK + [0.02, .03, 0], diya(0) + [0, .04, 0], .30, .15, 0.))]
    for i in range(1, N):
        out.append((IGN[i - 1] + .04, IGN[i], _path(diya(i - 1) + [0, .1, 0], diya(i) + [0, .04, 0], .35, .10, i)))
    out.append((IGN[-1], TEMPLE, _path(diya(N - 1), TEMPLE_P, .8, .1, 0)))
    out.append((TEMPLE - .02, RETURN, _path(TEMPLE_P + [0, .6, 0], WICK + [0, .03, 0], .62, .22, 2.)))
    return out
