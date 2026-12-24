"""Sculpts the characters as signed-distance fields and saves meshes to build/mesh/*.npz.
Faces look along -Y, Z is up. Run: python sculpt.py [name ...]"""
import sys, os
import numpy as np
from skimage.measure import marching_cubes
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build', 'mesh')
A = lambda *v: np.array(v, np.float32)

class Field:
    def __init__(s, lo, hi, step):
        s.lo, s.step = np.array(lo, np.float32), step
        ax = [np.arange(l, h, step, dtype=np.float32) for l, h in zip(lo, hi)]
        s.P = np.stack(np.meshgrid(*ax, indexing='ij'), -1)
        s.d = np.full(s.P.shape[:3], 9, np.float32)
        s.c = np.zeros(s.P.shape, np.float32)
    def add(s, d, col, k=.05):
        h = np.clip(.5 + .5 * (s.d - d) / k, 0, 1)
        s.d = s.d * (1 - h) + d * h - k * h * (1 - h)
        s.c = s.c * (1 - h[..., None]) + np.array(col, np.float32) * h[..., None]
    def cut(s, d, k=.03, col=None):
        h = np.clip(.5 - .5 * (s.d + d) / k, 0, 1)
        s.d = s.d * (1 - h) - d * h + k * h * (1 - h)
        if col is not None: s.c = s.c * (1 - h[..., None]) + np.array(col, np.float32) * h[..., None]
    def ell(s, c, r):
        q = (s.P - A(*c)) / A(*r); n = np.linalg.norm(q, axis=-1)
        g = np.linalg.norm(q / A(*r), axis=-1) + 1e-6
        return n * (n - 1) / g
    def cap(s, a, b, r1, r2=None):
        r2 = r1 if r2 is None else r2; a, b = A(*a), A(*b); ba = b - a
        t = np.clip(((s.P - a) @ ba) / (ba @ ba + 1e-9), 0, 1)
        return np.linalg.norm(s.P - a - t[..., None] * ba, axis=-1) - (r1 + (r2 - r1) * t)
    def save(s, name, col=None):
        v, f, n, _ = marching_cubes(s.d, 0, spacing=(s.step,) * 3)
        i = np.clip(np.round(v / s.step).astype(int), 0, np.array(s.d.shape) - 1)
        c = s.c[i[:, 0], i[:, 1], i[:, 2]]
        v = v + s.lo
        if col: c = col(v, c)
        os.makedirs(OUT, exist_ok=True)
        np.savez(f'{OUT}/{name}.npz', v=v.astype('f4'), f=f[:, ::-1].astype('i4'), c=np.clip(c, 0, 1).astype('f4'))
        print(name, len(v))

FUR, SKIN, LIP = (.42, .17, .045), (.80, .40, .22), (.62, .24, .14)
DARK = (.05, .02, .012)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

def head():
    f = Field((-1.35, -1.5, -1.5), (1.35, 1.35, 1.45), .022)
    f.add(f.ell((0, .1, .25), (.84, .92, .9)), FUR)
    f.add(f.ell((0, -.2, -.42), (.6, .62, .46)), FUR, .2)
    f.add(f.cap((0, .15, -.4), (0, .22, -1.6), .46, .52), FUR, .15)
    for s in (-1, 1):
        f.add(f.ell((s * .43, -.56, -.2), (.3, .28, .26)), SKIN, .16)
        f.add(f.cap((s * .54, -.66, .33), (s * .12, -.86, .24), .1, .11), SKIN, .12)
        f.add(f.ell((s * .93, .08, .02), (.09, .26, .36)), SKIN, .07)
        f.cut(f.ell((s * 1.02, .0, .04), (.07, .16, .24)), .06)
    f.add(f.ell((0, -.76, -.40), (.44, .36, .30)), SKIN, .14)
    for s in (-1, 1): f.add(f.ell((s * .17, -.95, -.34), (.2, .14, .14)), SKIN, .1)
    f.add(f.ell((0, -.7, -.68), (.24, .22, .17)), SKIN, .14)
    f.add(f.cap((0, -.84, .22), (0, -1.03, -.1), .085, .12), SKIN, .1)
    for s in (-1, 1):
        f.add(f.ell((s * .11, -1.02, -.14), (.09, .09, .07)), SKIN, .05)
        f.cut(f.ell((s * .07, -1.1, -.2), (.035, .05, .028)), .03, DARK)
        f.cut(f.ell((s * .33, -.92, .05), (.2, .17, .135)), .08)
    # lips and a calm smile line
    xs = np.linspace(-.25, .25, 13); d0 = f.d.copy()
    def pt(x, dz=0):                       # sit exactly on the muzzle surface
        z = -.49 + .9 * x * x + dz; i = int(round((x - f.lo[0]) / f.step)); k = int(round((z - f.lo[2]) / f.step))
        return (x, f.lo[1] + f.step * int(np.argmax(d0[i, :, k] < 0)), z)
    for a, b in zip(xs[:-1], xs[1:]):
        f.add(f.cap(pt(a, .03), pt(b, .03), .018), LIP, .04)
        f.add(f.cap(pt(a, -.035), pt(b, -.035), .024), LIP, .04)
    for a, b in zip(xs[:-1], xs[1:]):
        f.cut(f.cap(pt(a), pt(b), .012), .015, DARK)
    def col(v, c):
        x, y, z = v.T
        face = ss(1.08, .88, np.sqrt((x / .66) ** 2 + ((z + .13) / .74) ** 2)) * ss(-.3, -.5, y)
        ear = (np.abs(x) > .86) * 1.
        m = np.maximum(face, ear)[:, None]
        lip = (np.linalg.norm(c - A(*LIP), axis=1) < .16)[:, None] | (c.sum(1) < .25)[:, None]
        return np.where(lip, c, A(*FUR) * (1 - m) + A(*SKIN) * m)
    f.save('head', col)

def hand(f, w, d, side, flat, col=SKIN):
    """w wrist, d direction of the fingers, side = direction across the palm."""
    d = d / np.linalg.norm(d); side = side - d * (side @ d); side /= np.linalg.norm(side); n = np.cross(d, side)
    f.add(f.cap(w, w + d * .07, .035, .042), FUR, .03)
    for i in range(4):
        o = side * (i - 1.5) * .023
        a = w + d * .085 + o
        if flat:
            f.add(f.cap(a, a + d * (.105 - .012 * abs(i - 1.4)), .0145, .011), col, .008)
        else:
            b = a + d * .035 + n * .02; c = b + n * .045 - d * .03
            f.add(f.cap(a, b, .017), col, .01); f.add(f.cap(b, c, .016), col, .01)
    t = w + d * .035 - side * .04
    e = t - side * .02 + d * .055 + (0 if flat else 1) * (n * .05 + side * .03)
    f.add(f.cap(t, e, .017, .013), col, .015)

def body(name, arms, legs):
    """arms/legs: {'R': (elbow, wrist, hand_dir, flat)}, {'R': (knee, ankle)}; R is x<0."""
    pts = np.array([p for v in arms.values() for p in v[:2]] + [p for v in legs.values() for p in v] + [(-.4, -.25, -.2), (.4, .25, .8)], 'f4')
    lo, hi = pts.min(0) - .26, pts.max(0) + .26
    f = Field(lo, hi, .0115); g = Field(lo, hi, .0115)
    F = FUR
    f.add(f.ell((0, 0, .42), (.235, .145, .225)), F)
    f.add(f.ell((0, .0, .14), (.15, .105, .2)), F, .08)
    f.add(f.ell((0, .01, 0), (.165, .125, .12)), F, .06)
    f.add(f.cap((0, .02, .55), (0, .0, .78), .1, .1), F, .06)
    for s in (-1, 1):
        f.add(f.ell((s * .095, -.095, .475), (.108, .06, .08)), F, .025)
        f.add(f.cap((s * .06, .03, .66), (s * .25, .02, .59), .065, .065), F, .05)
        f.add(f.ell((s * .155, .05, .36), (.075, .08, .17)), F, .05)
        for z in (.33, .25, .17): f.add(f.ell((s * .042, -.098, z), (.042, .03, .037)), F, .018)
    for k, (el, wr, hd, flat) in arms.items():
        s = -1 if k == 'R' else 1
        sh, el, wr = A(s * .255, .01, .565), A(*el), A(*wr)
        f.add(f.ell(sh, (.115, .105, .11)), F, .04)
        f.add(f.cap(sh, el, .08, .058), F, .04)
        m = sh * .5 + el * .5; f.add(f.ell(m + A(0, -.018, 0), (.084, .084, .1)), F, .04)
        f.add(f.cap(el, el * .55 + wr * .45, .06, .068), F, .03)
        f.add(f.cap(el * .55 + wr * .45, wr, .068, .04), F, .03)
        hd = A(*hd); side = A(1, 0, 0) if abs(hd[0]) < .8 * np.linalg.norm(hd) else A(0, 0, 1)
        if name == 'namaste': side = A(0, 1, 0)
        hand(f, wr, hd, side * (1 if name != 'namaste' else 1), flat)
    for k, (kn, an) in legs.items():
        s = -1 if k == 'R' else 1
        hp, kn, an = A(s * .095, .01, -.03), A(*kn), A(*an)
        f.add(f.cap(hp, kn, .105, .066), F, .04)
        cm = kn * .68 + an * .32
        f.add(f.cap(kn, cm, .062, .07), F, .03); f.add(f.cap(cm, an, .07, .04), F, .03)
        sh = (an - kn) / np.linalg.norm(an - kn)
        toe = A(0, -1, 0) - sh * (-sh[1]); toe = toe / (np.linalg.norm(toe) + 1e-6)
        toe = toe * .5 + sh * .85 if name != 'stand' else A(s * .2, -1, -.1)
        toe /= np.linalg.norm(toe)
        f.add(f.cap(an, an + toe * .15 + sh * .02, .042, .036), SKIN, .03)
        for i in range(4): f.add(f.cap(an + toe * .15 + A((i - 1.5) * .022, 0, 0), an + toe * .2 + A((i - 1.5) * .024, 0, 0), .015), SKIN, .012)
        # dhoti leg, pleated
        end = kn * .62 + an * .38
        g.add(g.cap(hp, kn, .135, .112), (1, .3, .02), .05); g.add(g.cap(kn, end, .112, .085), (1, .3, .02), .05)
    g.add(g.ell((0, .01, .02), (.182, .142, .11)), (1, .3, .02), .05)
    P = g.P; ang = np.arctan2(P[..., 0], P[..., 1] + 1e-4)
    g.d = g.d + .006 * np.sin(P[..., 2] * 95 + 5 * np.abs(P[..., 0]) * 9) + .005 * np.sin(ang * 14 + P[..., 2] * 20)
    g.d = np.maximum(g.d, P[..., 2] - .1)
    f.save('body_' + name); g.save('dhoti_' + name)

POSES = {
 'fly': (dict(R=((-.29, -.05, .9), (-.2, -.1, 1.2), (.1, -.1, 1), False), L=((.42, .1, .32), (.40, -.08, .08), (-.1, -.3, -1), False)),
         dict(R=((-.12, -.1, -.46), (-.13, .06, -.9)), L=((.13, -.3, -.33), (.14, .1, -.62)))),
 'stand': (dict(R=((-.45, -.02, .33), (-.4, -.24, .5), (.1, -.3, 1), False), L=((.5, .1, .33), (.24, -.08, .12), (-1, -.2, -.3), False)),
         dict(R=((-.2, -.05, -.47), (-.24, .03, -.93)), L=((.2, -.05, -.47), (.25, .03, -.93)))),
 'namaste': (dict(R=((-.34, -.1, .28), (-.045, -.27, .4), (.12, -.1, 1), True), L=((.34, -.1, .28), (.045, -.27, .4), (-.12, -.1, 1), True)),
         dict(R=((-.12, -.12, -.46), (-.12, .1, -.88)), L=((.12, -.24, -.38), (.12, .1, -.74)))),
}

def demon():
    """Simhika: upper head and lower jaw are separate so the mouth can open. Hinge at (0,.55,-.25)."""
    SK, D2, G = (.035, .06, .085), (.012, .02, .035), (.35, .07, .08)
    f = Field((-1.9, -1.8, -.75), (1.9, 1.6, 2.1), .026)
    f.add(f.ell((0, .15, .35), (.95, 1.0, .75)), SK)
    f.add(f.ell((0, -.75, .1), (.68, .62, .34)), SK, .25)
    f.add(f.cap((0, .5, .2), (0, .9, -.8), .7, .8), SK, .3)
    for s in (-1, 1):
        f.add(f.cap((s * .78, -.62, .62), (s * .16, -1.02, .36), .16, .15), SK, .1)
        f.add(f.ell((s * .68, -.45, .08), (.28, .36, .24)), SK, .15)
        f.cut(f.ell((s * .43, -.98, .36), (.24, .2, .13)), .08, D2)
        f.cut(f.ell((s * .13, -1.36, .2), (.055, .1, .06)), .06, D2)
        p = A(s * .55, -.1, .85)                              # curled coral horns
        for i in range(12):
            a = i / 11; q = A(s * (.55 + .85 * np.sin(a * 2.0)), -.1 + .35 * a, .85 + 1.05 * a - .25 * a * a)
            f.add(f.cap(p, q, .2 * (1 - a) + .035, .2 * (1 - a) + .02), D2, .04); p = q
        for i in range(5):
            f.add(f.cap((s * (.85 + .05 * i), -.3 + .22 * i, .45 - .1 * i), (s * (1.25 + .06 * i), -.1 + .3 * i, .62 - .14 * i), .1, .015), D2, .06)
    for i in range(6): f.add(f.cap((0, -.75 + .3 * i, .62 + .1 * min(i, 3)), (0, -.62 + .33 * i, .95 + .12 * min(i, 3)), .1, .015), D2, .06)
    mouth = f.ell((0, -.55, -.27), (.62, .95, .36)); f.cut(mouth, .08, G)
    N = .02 * np.sin(f.P[..., 0] * 17) * np.sin(f.P[..., 1] * 15 + 1) * np.sin(f.P[..., 2] * 19) + .009 * np.sin(f.P[..., 0] * 41 + 2) * np.sin(f.P[..., 1] * 37) * np.sin(f.P[..., 2] * 43)
    f.d += N; f.save('demon_top')
    j = Field((-1.2, -1.6, -1.35), (1.2, 1.1, .1), .024)
    j.add(j.ell((0, -.5, -.55), (.66, .86, .3)), SK); j.add(j.ell((0, .35, -.5), (.7, .5, .42)), SK, .2)
    j.add(j.ell((0, -1.15, -.62), (.3, .25, .24)), SK, .15)
    j.cut(j.ell((0, -.5, -.27), (.53, .82, .3)), .08, G)
    j.add(j.ell((0, -.45, -.46), (.3, .62, .1)), (.42, .05, .08), .06)
    for i in range(5): j.add(j.cap((.12 * (i - 2), -1.15, -.75), (.17 * (i - 2), -1.3, -1.12), .06, .012), D2, .05)
    j.d += .018 * np.sin(j.P[..., 0] * 17) * np.sin(j.P[..., 1] * 15 + 1) * np.sin(j.P[..., 2] * 19)
    j.save('demon_jaw')
    t = Field((-.8, -1.6, -.75), (.8, .1, .1), .014); b = Field((-.8, -1.6, -.75), (.8, .1, .1), .014)
    for i in range(17):
        a = (i / 16 - .5) * 2.75; L = .3 if i in (5, 11) else .15 + .05 * (i % 2)
        x, y = .57 * np.sin(a), -.5 - .84 * np.cos(a)
        t.add(t.cap((x, y, -.03), (x * .93, y * .97, -.06 - L), .062, .006), (.75, .7, .5), .01)
        x, y = .54 * np.sin(a + .08), -.5 - .8 * np.cos(a + .08); L = .3 if i in (4, 12) else .14
        b.add(b.cap((x, y, -.45), (x * .96, y * .98, -.38 + L), .06, .006), (.75, .7, .5), .01)
    t.save('teeth_top'); b.save('teeth_jaw')

def claw():
    """Giant webbed hand, wrist at origin, fingers up +Z and curling toward -Y."""
    SK, D2 = (.035, .06, .085), (.02, .02, .025)
    f = Field((-1.1, -1.3, -2.2), (1.2, .5, 1.9), .022)
    f.add(f.cap((0, .1, -2.4), (0, 0, 0), .34, .25), SK); f.add(f.ell((0, 0, .32), (.42, .2, .4)), SK, .12)
    for i in range(4):
        a = (i - 1.5) * .28; p = A(.25 * (i - 1.5), -.02, .6); r = .13; b = .15
        for L, bend in ((.5, .3), (.4, .5), (.3, .5)):
            b += bend; q = p + L * A(np.sin(a), -np.sin(b), np.cos(b))
            f.add(f.cap(p, q, r, r * .85), SK, .04); f.add(f.ell(q, (r * .98,) * 3), SK, .05); p, r = q, r * .82
        f.add(f.cap(p, p + .34 * A(np.sin(a), -np.sin(b + .4), np.cos(b + .4)), .075, .006), D2, .02)
    p = A(-.36, -.05, .2)
    for q, r in ((A(-.75, -.25, .5), .13), (A(-.85, -.6, .75), .11)): f.add(f.cap(p, q, r), SK, .05); p = q
    f.add(f.cap(p, p + A(.05, -.3, .08), .075, .006), D2, .02)
    f.d += .012 * np.sin(f.P[..., 0] * 23) * np.sin(f.P[..., 1] * 21) * np.sin(f.P[..., 2] * 25)
    f.save('claw')

if __name__ == '__main__':
    jobs = {'head': head, 'demon': demon, 'claw': claw, **{k: (lambda k=k: body(k, *POSES[k])) for k in POSES}}
    for n in sys.argv[1:] or jobs: jobs[n]()
