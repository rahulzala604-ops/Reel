"""Story 2 - Lift ki rassi toot jaye to? What-if explainer."""
from blender_kit import *

SHIRT = (.05, .20, .55)
def hero(): return Person(shirt=SHIRT, pants=(.10, .10, .13), skin=1)
CW, CD, CH = 1.7, 1.6, 2.45                       # cabin size

def cabin(front=False, ceil=True, disp="20"):
    """cabin interior/exterior centred on origin, floor at z=0; open toward -Y"""
    e = empty(); wall = mat("cabw", (.50, .47, .43), .33, .75, bump_amt=.03, bump_scale=90); trim = mat("trim", (.75, .55, .25), .25, 1.)
    fl = mat("cabf", (.16, .13, .12), .35, noise_amt=.4, noise_scale=8)
    box(fl, (0, 0, -.05), (CW + .1, CD + .1, .1), parent=e); box(wall, (0, CD / 2 + .03, CH / 2), (CW + .1, .06, CH), parent=e)
    for x in (-1, 1):
        box(wall, (x * (CW / 2 + .03), 0, CH / 2), (.06, CD, CH), parent=e); tube(trim, [(x * (CW / 2 - .07), -CD / 2 + .15, .95), (x * (CW / 2 - .07), CD / 2 - .1, .95)], .02, e)
        box(trim, (x * (CW / 2 - .02), CD / 2 - .02, CH / 2), (.05, .05, CH), parent=e)
    for x in (-.42, 0, .42): box(trim, (x, CD / 2 - .005, CH / 2), (.012, .02, CH), parent=e, bev=0)
    tube(trim, [(-CW / 2 + .1, CD / 2 - .07, .95), (CW / 2 - .1, CD / 2 - .07, .95)], .02, e)
    if ceil:
        box(wall, (0, 0, CH + .04), (CW + .1, CD + .1, .08), parent=e)
        for x in (-.4, .4): box(glow("cl", (1, .93, .82), 3.5), (x, 0, CH - .01), (.42, 1.1, .03), parent=e)
    box(plast("dispb", (.01, .01, .012)), (0, CD / 2 - .02, 2.16), (.52, .05, .27), parent=e)
    bp = box(mat("bp", (.30, .30, .32), .3, .9), (CW / 2 - .02, .25, 1.25), (.03, .26, .62), parent=e)
    for i in range(10): cyl(glow("btn%d" % (i == 7), (1, .6, .15) if i == 7 else (.8, .8, .75), 5 if i == 7 else .5), (CW / 2 - .045, .19 + .12 * (i % 2), 1.02 + .11 * (i // 2)), .032, .02, (0, pi / 2, 0), e)
    return e

def floors(e, names, col=(1, .12, .04)):
    return [text(glow("dis%s" % col[1], col, 2.2), n, (0, CD / 2 - .052, 2.155), .22, parent=e, depth=.002) for n in names]

def clights(p=1.):
    a = area((0, -.1, CH - .06), (0, -.1, 0), 38 * p, .9, (1, .92, .8)); b = area((-.6, -3.2, 2.2), (0, 0, 1.2), 72 * p, 1.4, (.75, .85, 1)); return a, b

def drop(T, last=False):
    reset((.03, .04, .06)); e = cabin(); h = hero(); a, b = clights(1.25); D = floors(e, ["20", "19", "18", "17", "16", "15"])
    red = point((0, .3, 2.2), 0, (1, .08, .03), .2)
    return h, a, b, D, red

def s01(T):
    h, a, b, D, red = drop(T); j, fz = 1.55, 4.3      # jolt, freeze
    def u(t):
        q = max(0, min(t, fz) - j); fl = 1. if q == 0 else (.25 + .75 * (noise.noise((q * 11, 3, 0)) > -.05)); a.data.energy = 48 * fl; b.data.energy = 90 * (1 if q == 0 else .55 + .3 * fl); red.data.energy = 22 * (q > 0) * (.5 + .5 * math.sin(q * 14))
        k = 0 if q == 0 else min(5, 1 + int(q * 1.7))
        for i, o in enumerate(D): o.hide_render = i != k
        f = ss(q, .25, 1.0); s = shake(q, .05 * (q > 0) + .10 * math.exp(-q * 5) * (q > 0), 8)
        h.pose((0, .15, .34 * f + .03 * math.sin(q * 5) * f), 0, hip=.84, lean=-.08 * f, side=.08 * math.sin(q * 6) * f, lh=mv((-.25, -.05, .82), (-.62, -.15, 1.62), f), rh=mv((.25, -.05, .82), (.60, -.10, 1.70), f),
               lf=mv((-.11, 0, 0), (-.24, -.18, .10), f), rf=mv((.11, 0, 0), (.22, .16, .04), f), look=(.15 * math.sin(q * 7) * f, -.12 * f))
        h.face(smile=mix(.35, -.7, f), open=.95 * f, brow=f, angry=-.6 * f, wide=1.8 * f, blink=blink(t) * (1 - f))
        z = ss(q, 1.6, 2.75)
        cam(V((.10 - .1 * z, -3.05 + .95 * z, 1.55 + .1 * z)) + s, V((0, .1, 1.45 + .25 * z)) + s * .5, 48 - 4 * z, roll=.05 * math.sin(q * 5) * f)
    return u


# ---------------------------------------------------------------- shaft
def shaft(z0, z1, cw=True):
    c = mat("shaftc", (.20, .20, .21), .9, noise_amt=.4, noise_scale=.8, bump_amt=.3, bump_scale=6); st = steel_m(); h = z1 - z0; m = (z0 + z1) / 2
    box(c, (0, 1.75, m), (3.8, .2, h), bev=0)
    for x in (-1, 1): box(c, (x * 1.75, 0, m), (.2, 3.6, h), bev=0)
    for x in (-1, 1):
        box(st, (x * 1.10, 0, m), (.05, .10, h), bev=0); box(st, (x * 1.18, 0, m), (.12, .20, h), bev=0)
    for z in range(int(z0), int(z1), 3):
        for x in (-1, 1): box(dsteel_m(), (x * 1.42, 0, z + .5), (.5, .3, .08))
        box(mat("beam", (.32, .31, .29), .8), (0, 1.62, z), (3.4, .14, .25))
        box(glow("wl", (1, .72, .38), 10), (-1.25, 1.55, z + 1.5), (.10, .06, .34)); point((-1.1, 1.2, z + 1.5), 26, (1, .7, .4), .15)

def car():
    """cabin from outside: frame, yellow crosshead, cabin shell with lit window"""
    e = empty(); w = mat("carw", (.55, .56, .58), .4, .6); y = plast("cary", (.80, .42, .03)); k = dsteel_m()
    for x in (-1, 1): box(w, (x * .82, 0, 1.2), (.06, 1.5, 2.4), parent=e); box(y, (x * .93, 0, 1.3), (.12, .22, 3.1), parent=e)
    box(w, (0, .72, 1.2), (1.7, .06, 2.4), parent=e); box(w, (0, 0, 2.42), (1.75, 1.55, .08), parent=e); box(k, (0, 0, -.04), (1.75, 1.55, .12), parent=e)
    box(y, (0, 0, 2.86), (2.0, .24, .26), parent=e); box(y, (0, 0, -.22), (2.0, .24, .22), parent=e); box(glow("cl", (1, .93, .82), 3.5), (0, 0, 2.36), (1.2, .9, .03), parent=e)
    box(k, (0, 0, 3.05), (.9, .16, .12), parent=e); point((0, -.2, 2.0), 30, (1, .9, .75), .2, e)
    return e

def rope(m, x, y, z0, z1, r=.014): return cyl(m, (x, y, (z0 + z1) / 2), r, z1 - z0, seg=8)

def s02(T):
    reset((.02, .025, .035)); shaft(-6, 26); C = car(); h = hero(); C.location = (0, 0, 0); h.root.parent = C
    base = mat("cab0", (.45, .46, .48), .35, 1.); X = [-.35 + i * .10 for i in range(8)]
    R = [rope(base, x, 0, 3.05, 26, .018) for x in X]; G = [rope(glow("cabg", (1, .40, .05), 2.4), x, 0, 3.05, 26, .021) for x in X]
    N = [text(glow("num", (1, .52, .06), 2), str(i + 1), (0, -.55, 4.9), .95, depth=.03) for i in range(8)]
    area((.6, -3.4, 6), (0, 0, 3), 330, 1.4, (.8, .88, 1)); area((0, -3.2, 1.2), (0, 0, 1.2), 120, 1.2, (1, .85, .65)); box(dsteel_m(), (0, 0, 26), (3, 3, .3))
    # macro: eight braided ropes
    Y = 60.; br = []; st = mat("strand", (.55, .53, .50), .35, 1.)
    def braid(x, y, z0, z1, R0=.085, rs=.052, n=6, tw=5.2):
        e = empty((x, y, 0))
        for k in range(n):
            tube(st, [(R0 * math.cos(tw * z + k * 2 * pi / n), R0 * math.sin(tw * z + k * 2 * pi / n), z) for z in [z0 + (z1 - z0) * i / 70 for i in range(71)]], rs, e, res=3)
        cyl(st, (0, 0, (z0 + z1) / 2), .05, z1 - z0, parent=e); return e
    for i in range(4): braid([-.62, .62, -.24, .30][i], Y + [.25, .15, .75, .85][i], -2, 2)
    t1, t2 = braid(0, Y - .1, -2, .02), braid(0, Y - .1, -.02, 2); fr = []
    for s, e in ((1, t1), (-1, t2)):
        for k in range(18):
            a = k * 2.4; fr.append((tube(st, [(0, 0, 0)] * 6, .007, e, res=1), s, a, random.Random(k).uniform(.12, .34)))
    box(conc_m(), (0, Y + 3, 0), (8, .2, 8), bev=0); area((-1.6, Y - 2.2, 1.4), (0, Y, 0), 95, .8, (1, .78, .5)); area((1.8, Y - 1, -.8), (0, Y, 0), 70, .6, (.4, .6, 1)); sp = Sparks(50, seed=2, life=.9)
    a, c0 = 2.35, 6.75
    def u(t):
        if t < c0:
            n = 0 if t < a else min(8, 1 + int((t - a) / .42))
            for i in range(8):
                G[i].hide_render = i >= n; R[i].hide_render = i < n; N[i].hide_render = i + 1 != n
                if i + 1 == n: k = 1 + .35 * math.exp(-((t - a) - i * .42) * 9); N[i].scale = (k,) * 3
            h.pose((0, -.1, 0), .1, look=(0, -.25 * ss(t, .5, 1.2)), rh=mv((.25, -.05, .82), (.30, -.42, 1.55), ss(t, .1, .5) * (1 - ss(t, 1.8, 2.3))), rhd=(0, -.15, 1)); h.face(smile=.4, open=.25 * abs(math.sin(t * 8)) * (t < 2), brow=.5, blink=blink(t))
            k = ss(t, 1.0, 2.8); cam(mv((.15, -4.0, 1.35), (.35, -4.6, 2.6 + .12 * t), k), mv((0, 0, 1.45), (0, 0, 4.1), k), 50)
        else:
            q = t - c0; snap = .75; w = max(0, q - snap); g = .22 * (1 - math.exp(-w * 5))
            t1.location.z = -g * 1.2; t2.location.z = g * 1.6; t2.location.x = .10 * g * math.sin(w * 12); t1.rotation_euler = (0, .10 * g, 0)
            for o, s, an, L in fr:
                k = ss(w, 0, .3); tube_set(o, [(math.cos(an) * (.05 + L * k * (j / 5) ** 1.6), math.sin(an) * (.05 + L * k * (j / 5) ** 1.6), s * (.0 + .30 * k * (j / 5) * (1 - .4 * j / 5 * L * 3))) for j in range(6)])
            sp.at(w, (0, Y - .15, 0), (0, -.4, .1), 1.6, on=w > 0, once=True); cam(V((-.25 + .1 * q, Y - 2.15, .12)) + shake(w, .05 * math.exp(-w * 4) * (w > 0), 14), (0, Y, 0), 44)
    return u


def jaws(e, s=1.):
    """safety gear around the guide rail (rail along Z at x=0)"""
    y = plast("cary", (.80, .42, .03)); t = mat("jaw", (.70, .30, .06), .35, .9); k = dsteel_m(); J = []
    box(y, (.42, .14, 0), (.32, .50, .62), parent=e, bev=.03)
    for sd in (-1, 1):
        j = empty(parent=e); box(t, (0, sd * .17, 0), (.34, .16, .46), parent=j, bev=.03)
        for i in range(6): box(k, (0, sd * .085, -.19 + i * .076), (.30, .03, .036), parent=j, bev=.008)
        cyl(steel_m(), (-.10, sd * .27, 0), .05, .1, (pi / 2, 0, 0), j); cyl(steel_m(), (.08, sd * .27, .12), .035, .1, (pi / 2, 0, 0), j); J.append((j, sd))
    return J

def s03(T):
    reset((.02, .025, .035)); shaft(-30, 26); C = car(); h = hero(); h.root.parent = C; k = area((.4, -4, 3), (0, 0, 1.5), 0, 1.4, (.85, .9, 1)); st = steel_m()
    sp = [Sparks(60, seed=i, life=.6) for i in (1, 2)]; bk = [box(glow("brk", (1, .22, .03), 5), (x * 1.07, 0, -.15), (.14, .26, .42), parent=C) for x in (-1, 1)]
    X = 80.; web = box(st, (X, 0, 0), (.62, .10, 14), bev=0); box(dsteel_m(), (X - .36, 0, 0), (.12, .55, 14), bev=0); box(mat("shaftc", (.2, .2, .21)), (X, 2.4, 0), (8, .2, 14), bev=0)
    marks = [box(rust_m(), (X, -.052, -6 + i * .5), (.60, .006, .05), bev=0) for i in range(26)]
    g = empty((X, 0, 0)); J = jaws(g); area((X - 1.8, -2.6, 1.6), (X, 0, 0), 150, .9, (1, .78, .5)); area((X + 1.8, -2, -1), (X, 0, 0), 90, .8, (.4, .6, 1)); s2 = Sparks(130, seed=5, life=.6, size=.010); hot = point((X, -.4, .1), 0, (1, .5, .15), .1)
    c1, grip, c2 = 3.3, 4.55, 6.9
    def u(t):
        if t < c1 or t >= c2:
            fin = t >= c2; z = 0 if fin else 14 - 2.2 * t - 1.6 * t * t; C.location = (0, 0, z); q = t - c2
            for b in bk: b.hide_render = not fin
            if fin: h.pose((0, -.1, 0), .1, lh=(-.3, -.35, 1.15), rh=(.10, -.22, 1.35), look=(0, -.05)); h.face(smile=mix(-.2, .8, ss(q, .5, 1.2)), open=.4 * (1 - ss(q, .3, 1)), brow=.7, blink=blink(t))
            else: h.pose((0, -.1, .2 + .05 * math.sin(t * 6)), .1, lh=(-.55, -.15, 1.6), rh=(.55, -.15, 1.65), lf=(-.2, -.1, .1), rf=(.2, .1, 0)); h.face(smile=-.7, open=.9, brow=1, wide=1.5, angry=-.6)
            for i, s in enumerate(sp): s.at(t, ((-1.07, 1.07)[i], -.1, -.15 + z), (0, -.2, 1.0), 2.4, on=fin and q < 1.2)
            k.location = (.4, -4, z + 3); k.data.energy = 300; aim(k, k.location, (0, 0, z + 1.4))
            cam(V((.3, -5.3 + (.25 * q if fin else 0), z + 1.9)) + shake(t, .06 if not fin else .10 * math.exp(-q * 3), 10), (0, 0, z + 1.35), 50)
        else:
            q = t - c1; v = 5.0 * (1 - ss(t, grip, grip + 1.15)); trav = 5.0 * q if t < grip else 5.0 * (grip - c1) + 5.0 * (t - grip) * (1 - .5 * cl((t - grip) / 1.15)) if t < grip + 1.15 else 5.0 * (grip - c1) + 5.0 * .575
            for i, m in enumerate(marks): m.location.z = ((-6 + i * .5 + trav + 6.5) % 13) - 6.5
            c = ss(t, grip - .22, grip); j = .004 * math.sin(t * 90) * (v > .1)
            for o, sd in J: o.location = (0, sd * (.16 * (1 - c) - .035 * c), j)
            on = c > .9 and v > .15; s2.at(t, (X - .05, -.12, .15), (-.1, -.55, .75), 3.2, on=on); hot.data.energy = 60 * on * (.7 + .3 * math.sin(t * 50))
            cam(V((X - .95 + .1 * q, -2.0 + .1 * q, .55)) + shake(t, .035 if v > .1 else .0, 15), (X + .05, 0, 0), 44)
    return u


def s04(T):
    reset((.02, .025, .035)); shaft(-14, 6); st = steel_m(); br = mat("brass", (.80, .52, .18), .25, 1.); G = empty((0, 0, 3)); red = plast("gov", (.62, .06, .04), .35)
    cyl(st, (0, 0, .2), .05, 1.5, parent=G); lathe(red, [(0, -.55), (.42, -.55), (.44, -.50), (.44, -.42), (.36, -.38), (.12, -.34), (.09, -.2), (0, -.2)], parent=G, key="gbase")
    sl = lathe(br, [(.07, -.06), (.15, -.06), (.15, .06), (.07, .06)], parent=G, key="sleeve"); lathe(br, [(.05, .82), (.13, .82), (.13, .92), (0, .96)], parent=G, key="gtop"); arms = []
    for k in range(2):
        arms.append((ball(br, s=.15, parent=G), cyl(st, r=.022, h=1, parent=G), cyl(st, r=.018, h=1, parent=G)))
    box(dsteel_m(), (0, .3, 2.2), (3.2, 1.2, .16)); sh = cyl(red, (.18, -.35, 2.05), .13, .07, (pi / 2, 0, 0))
    rp = mat("rope", (.85, .45, .08), .5, .2, emit=.25); rope(rp, .30, -.35, -9, 2.35, .022); knots = [ball(rp, s=.045) for _ in range(26)]
    e = empty((.30, -.35, -8.6)); box(steel_m(), (0, .06, 0), (.16, .06, 12)); J = jaws(e); J2 = [o for o, _ in J]; e.scale = (.8,) * 3
    rail = box(st, (.30, -.35, -8), (.30, .06, 9), bev=0); lever = box(plast("cary", (.80, .42, .03)), (.62, -.6, -8.0), (.75, .08, .10))
    area((-2, -3.4, 4.6), (0, 0, 3), 260, 1.2, (1, .8, .55)); area((2.4, -2.4, 2.2), (0, 0, 3), 140, 1, (.45, .62, 1)); area((-1.4, -3.4, -7), (.3, 0, -8.6), 260, 1, (1, .8, .55)); area((2.4, -2.6, -9), (.3, 0, -8.6), 120, 1, (.45, .62, 1))
    for z in (0, -3.5): area((1.5, -3, z), (.3, 0, z), 90, 1, (.9, .85, .8))
    sp = Sparks(90, seed=5, life=.6); lamp = ball(glow("ok", (.1, 1, .25), 7), (.95, -.55, -7.75), .07); lamp.scale = (.001,) * 3
    pull = 4.7; grip = 6.75
    def seg(o, a, b): d = V(b) - V(a); o.location = (V(a) + V(b)) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.scale = (1, 1, d.length)
    def u(t):
        sp_ = ss(t, .9, 4.4); ang = 2.2 * t + 5.5 * max(0, t - .9) ** 1.7 * .75 if t < pull else 2.2 * pull + 4.125 * (pull - .9) ** 1.7 + 14 * (t - pull)
        op = .30 + .75 * sp_
        for k, (b, u1, u2) in enumerate(arms):
            a = ang + k * pi; d = V((math.cos(a), math.sin(a), 0)); p = d * (.62 * math.sin(op)) + V((0, 0, .87 - .62 * math.cos(op))); b.location = p; seg(u1, (0, 0, .87), p); z = .87 - 1.24 * math.cos(op) * .8; seg(u2, p, (0, 0, z))
        sl.location.z = z
        dn = .55 * ss(t, pull, pull + .5) * 1.0; mvz = 1.1 * t if t < pull else 1.1 * pull + 3 * dn
        for i, o in enumerate(knots): o.location = (.30, -.35, 2.3 - ((i * .45 + mvz) % 11.4))
        c = ss(t, grip - .25, grip)
        for o, sd in J: o.location = (0, sd * (.16 * (1 - c) - .04 * c), 0)
        lever.rotation_euler = (0, -.45 * ss(t, grip - .5, grip), 0); lamp.scale = (.09 * ss(t, grip, grip + .2) + .001,) * 3
        sp.at(t, (.3, -.5, -8.5), (0, -.6, .7), 2.6, on=grip < t < grip + .9)
        k = ss(t, pull - .1, grip - .15); z = mix(3.25, -8.45, k)
        cam(V((-.35 - .75 * k, -3.1 + .85 * k, z + .35)) + shake(t, .02 + .05 * (t > grip) * math.exp(-(t - grip) * 3), 10), (mix(.02, .32, k), -.1, z), 46)
    return u


def s05(T):
    reset((.02, .025, .035)); shaft(-1, 24); C = car(); st = steel_m(); red = plast("spr", (.75, .07, .04), .3); box(mat("pit", (.30, .29, .28), .85, noise_amt=.4, bump_amt=.4, bump_scale=6), (0, 0, -.1), (3.8, 3.8, .2), bev=0)
    S = []
    for x in (-.5, .5):
        cyl(dsteel_m(), (x, 0, .07), .36, .14); s = tube(red, [(0, 0, 0)] * 181, .042, res=3); s.location = (x, 0, .14); p = cyl(dsteel_m(), (x, 0, 1.3), .33, .08); S.append((s, p))
    for i in range(7): box(mat("haz%d" % (i % 2), [(.85, .6, .02), (.02, .02, .02)][i % 2], .6), (-1.5 + i * .5, 1.63, .35), (.5, .03, .30), bev=0)
    text(glow("pt", (1, .5, .1), 1.6), "BUFFER", (0, 1.48, 2.75), .5, depth=.01)
    area((-1.4, -3.4, 2.6), (0, 0, .9), 300, 1.2, (1, .8, .55)); area((1.5, -3, 1.2), (0, 0, .8), 150, 1, (.45, .62, 1)); d = Dust(12, (.5, .48, .45), .4, 3); H = 1.35; hit = 3.75
    def u(t):
        if t < hit: z = 1.72 + 6.6 * (1 - (max(0, t - 1.2) / (hit - 1.2)) ** 1.25); L = H
        else: q = t - hit; z = 1.72 - .62 * (1 - math.exp(-q * 5) * math.cos(q * 9)) * (1) ; z = 1.72 - .62 + .62 * math.exp(-q * 2.2) * math.cos(q * 8.5); L = min(H, z - .37)
        C.location = (0, 0, z)
        for s, p in S:
            tube_set(s, [(.24 * math.cos(i * pi / 15), .24 * math.sin(i * pi / 15), L * i / 180) for i in range(181)]); p.location.z = .14 + L + .02
        q = t - hit; d.at(q, (0, 0, .1), (2.2, 2, .4), .5, 2, fade=2.2)
        cam(V((-.75 + .12 * t, -4.3 + .1 * t, .75)) + shake(t, .09 * math.exp(-max(0, q) * 3) * (q > 0), 12), (0, 0, 1.45 + .5 * (t < 0)), 56)
    return u


def s06(T):
    reset((.03, .04, .06)); e = cabin(ceil=False); h = hero(); box(mat("cabf"), (0, -1.6, -.0485), (3, 1.9, .1), bev=0); area((0, -.1, 3.6), (0, 0, 0), 110, 1.4, (1, .92, .82)); area((-1.2, -3.4, 2.4), (0, 0, 1), 120, 1.4, (.7, .82, 1))
    R, Gm = glow("X", (1, .03, .02), 1.6), glow("T", (.03, .8, .10), 1.5); X = empty((0, -.55, 1.35))
    for a in (-1, 1): box(R, (0, 0, 0), (1.25, .06, .16), (0, a * pi / 4, 0), X)
    K = empty((.50, -.45, .55)); K.rotation_euler = (-pi / 2 + pi / 2, 0, 0); box(Gm, (-.10, -.05, 0), (.10, .26, .05), (0, 0, .75), K); box(Gm, (.09, .04, 0), (.10, .48, .05), (0, 0, -.65), K)
    ar = []
    am = glow("arr", (1, .45, .03), 1.8)
    for i in range(7):
        o = empty(); cyl(am, (0, 0, -.10), .018, .20, parent=o); cyl(am, (0, 0, .04), .05, .10, parent=o, r2=0, seg=16); ar.append(o)
    cut = 4.3
    def u(t):
        sh = shake(t, .018, 9); show(X, 2.95 < t < cut); show(K, t > 6.0)
        if t < cut:
            j = [bump(t, 1.35, .7), bump(t, 2.2, .75)]; k = j[0] + j[1]; cr = bump(t, 1.05, .35) + bump(t, 1.95, .3)
            h.pose((0, .1, .42 * k), 0, hip=.84 - .16 * cr, lean=.2 * cr, lh=mv((-.27, -.1, .85), (-.5, -.1, 1.75), k), rh=mv((.27, -.1, .85), (.5, -.1, 1.75), k), lf=(-.13, .1 * k, .10 * k), rf=(.13, -.05 * k, .05 * k), look=(.22 * math.sin(t * 14) * ss(t, 3, 3.2) * (1 - ss(t, 3.7, 3.9)), 0))
            h.face(smile=mix(.1, -.8, ss(t, 2.9, 3.1)), open=.5 * k, brow=.6, angry=-.4, wide=.8, blink=blink(t)); s = 1 + .4 * math.exp(-max(0, t - 2.95) * 10); X.scale = (s,) * 3
            for o in ar: show(o, False)
            cam(V((0, -3.2, 1.5)) + sh, (0, 0, 1.28), 50)
        else:
            q = t - cut; h.pose((0, -1.18, .13), rot=(-pi / 2, 0, 0), lh=(-.42, -.02, .72), rh=(.42, -.02, .72), lf=(-.16, 0, .02), rf=(.16, 0, .02), look=(0, .05)); h.face(smile=.45, brow=.3, blink=blink(t, 2))
            for i, o in enumerate(ar):
                show(o, q > .9 + i * .10); y = -1.02 + i * .245; x = [-.26, .26][i % 2] if i < 4 else [-.46, .46][i % 2]
                p = .06 * math.sin(t * 7); o.location = (x * 1.25, y, .10); o.rotation_euler = (0, -math.copysign(pi / 2, x), 0); o.location.x = math.copysign(.56 + p, x) if i != 6 else 0
                if i == 6: o.location = (0, .80, .1); o.rotation_euler = (pi / 2, 0, 0); show(o, False)
            K.location = (.46, .36, .30); s = 1 + .4 * math.exp(-max(0, t - 6.0) * 10); K.scale = (s,) * 3; K.rotation_euler = (0, 0, 0)
            cam(V((0, -.42 + .001, 3.6 - .06 * q)) + sh * .6, (0, -.40, 0), 46)
    return u


def s07(T):
    reset((.05, .06, .08)); e = cabin(); h = hero(); clights(1.75); D = floors(e, [str(i) for i in range(1, 13)], (.15, 1, .35))
    m = Person(shirt=(.55, .12, .20), pants=(.12, .1, .16), skin=0); 
    def u(t):
        k = min(11, int(t / .72))
        for i, o in enumerate(D): o.hide_render = i != k
        n = ss(t, 5.0, 5.6)
        h.pose((-.36, .10, 0), .12, hip=.84 + .004 * math.sin(t * 2), look=(.35 * n * math.cos(t), -.03), lh=(-.27, -.05, .82), rh=(.24, -.20, .98)); h.face(smile=.85, brow=.25, open=.12 * n, blink=blink(t, 1))
        m.pose((.40, .22, 0), -.15, hip=.80, look=(-.30 * n, 0), lh=(-.08, -.34, 1.12), rh=(.10, -.34, 1.14)); m.face(smile=.6, blink=blink(t, 4), eye=(0, -.4 * (1 - n)))
        cam((.05, -3.35 + .05 * t, 1.55), (0, .1, 1.45), 47)
    return u


def s08(T):
    h, a, b, D, red = drop(T); j = 1.25
    def u(t):
        q = max(0, t - j); hit = math.exp(-q * 4) * (q > 0); fl = 1 - .7 * hit * (math.sin(q * 60) > 0); a.data.energy = 48 * fl; b.data.energy = 90
        for i, o in enumerate(D): o.hide_render = i != 0
        k = ss(t, 2.2, 5.0) * (1 - ss(t, 6.2, T - .1))
        h.pose((0, .15, 0), 0, hip=.84 - .05 * hit, side=.06 * hit * math.sin(q * 20), lh=mv((-.25, -.05, .82), (-.5, -.1, 1.1), min(1, hit * 1.5)), rh=mv(mv((.25, -.05, .82), (.5, -.1, 1.1), min(1, hit * 1.5)), (.24, -.40, 1.50), ss(t, 3.0, 3.5) * (1 - ss(t, 6.0, 6.5))), rhd=(0, -.2, 1) if 3.1 < t < 6.2 else None)
        h.face(smile=mix(.35, -.3, min(1, hit * 2)) + .4 * k, open=.6 * min(1, hit * 1.5) + .3 * abs(math.sin(t * 8)) * (3.2 < t < 6), brow=.8 * min(1, hit * 2) + .5 * k, blink=blink(t) if q > .5 or q == 0 else 0, wide=hit)
        cam(V((.10 * (1 - k), -3.05 + 1.15 * k, 1.55 + .08 * k)) + shake(t, .10 * hit, 10), (0, .1, 1.45 + .20 * k), 48 - 6 * k)
    return u

SHOTS = {"01": s01, "02": s02, "03": s03, "04": s04, "05": s05, "06": s06, "07": s07, "08": s08}
