"""Story 1 - Uttarkashi: 41 mazdoor, 17 din. 3D recreation (stylised, no real person's likeness)."""
from blender_kit import *

ORANGE, YEL, WHITE = (.85, .22, .02), (.85, .55, .02), (.75, .75, .75)
BLUE, NAVY, KHAKI, GREY = (.06, .17, .42), (.03, .05, .13), (.33, .25, .13), (.2, .2, .2)

def worker(i, lamp=False, **k):
    sh = [BLUE, (.35, .10, .07), KHAKI, (.08, .24, .18), (.28, .28, .30), (.1, .2, .5)][i % 6]
    return Person(shirt=sh, pants=[(.06, .07, .1), (.12, .1, .08)][i % 2], skin=i, helmet=[ORANGE, YEL, ORANGE, WHITE][i % 4], moustache=i % 3 == 0,
                  beard=i % 3 == 1, vest=ORANGE if i % 4 == 1 else None, lamp=lamp, dirty=True, belly=[1, 1.15, .95][i % 3], **k)
def rescuer(i, lamp=True):
    return Person(shirt=(.8, .2, .02), pants=(.75, .19, .02) if i % 2 == 0 else NAVY, skin=i + 1, helmet=[(.75, .06, .04), YEL, WHITE][i % 3],
                  vest=(.45, .75, .05) if i % 2 else None, moustache=i % 2 == 0, lamp=lamp)
def sit(p, loc, rz, k=0, **kw):
    a = dict(hip=.17, lean=.12, lf=(-.14, -.50, 0), rf=(.16, -.56, 0), knee=(0, -.4, 1), lh=(-.18, -.42, .50), rh=(.18, -.44, .50)); a.update(kw)
    p.pose(loc, rz, **a)


# ---------------------------------------------------------------- outside: mountain and portal
def portal(night=False, seed=4):
    g = mat("grass", (.075, .13, .035), .95, noise_amt=.6, noise_scale=.5, col2=(.13, .095, .05), bump_amt=.7, bump_scale=2.5)
    def h(x, y):
        if y < .8: return None if abs(x) < 60 and y > .8 else 0. + .06 * noise.noise((x, y, 0))
        if abs(x) < 4.6 and y < 3.2: return None
        k = ss(y, .8, 3.2); side = ss(abs(x), 4, 16)
        return 6.6 * k * (1 + side * .5) + max(0, y - 3) * (.75 + .25 * side) + 3.2 * noise.noise((x * .09, y * .09, seed)) * k * ss(y, 2, 9) + .7 * noise.noise((x * .4, y * .4, 2)) * k
    grid(g, 90, 80, 110, 98, lambda x, y: h(x, y + 39.2), (0, 39.2, 0))
    box(mat("road", (.22, .19, .15), .95, noise_amt=.35, noise_scale=1.2, bump_amt=.5, bump_scale=8), (0, -29.2, -.05), (90, 60, .1), bev=0)
    r = random.Random(3); lf = mat("leaf", (.035, .10, .03), .9, noise_amt=.5, noise_scale=3); tr = mat("trunk", (.1, .06, .03), .9)
    for i in range(150):
        x, y = r.uniform(-30, 30), 4 + 36 * r.random() ** 1.3
        z = h(x, y); s = r.uniform(.8, 1.7)
        if z is None or (abs(x) < 5 and y < 5): continue
        cyl(tr, (x, y, z + .3 * s), .09 * s, 1.0 * s, seg=6)
        for j in range(3): cyl(lf, (x, y, z + (1.0 + j * .75) * s), (.95 - j * .24) * s, 1.25 * s, r2=.02, seg=9)
    far = mat("far", (.20, .27, .36), 1); snow = mat("snow", (.62, .66, .74), 1)
    grid(far, 400, 100, 90, 24, lambda x, y: 62 * (1 - abs(y) / 50) * (.75 + .55 * noise.noise((x * .017, 4, 0))) + 9 * noise.noise((x * .07, y * .07, 1)), (0, 170, 0))
    grid(snow, 400, 60, 100, 18, lambda x, y: 98 * (1 - abs(y) / 30) * (.70 + .5 * noise.noise((x * .014, 9, 0))) + 9 * noise.noise((x * .09, y * .09, 5)), (0, 260, 0))
    # concrete head wall with arched mouth
    R, w = 3.4, 1.1; me = bpy.data.meshes.new("hw"); bm = bmesh.new(); n = 30
    A = [(R, 0)] + [(R * math.cos(pi * i / n), w + R * math.sin(pi * i / n)) for i in range(n + 1)] + [(-R, 0)]
    def out(x, z):
        if z < .01: return (math.copysign(7.5, x), 0)
        k = min(7.5 / max(abs(x), 1e-3), (6.6 - w) / max(z - w, 1e-3)); return (x * k, w + (z - w) * k)
    a = [bm.verts.new((x, 0, z)) for x, z in A]; b = [bm.verts.new((*[(q := out(x, z))[0], 0], q[1])) for x, z in A]
    for i in range(len(a) - 1): bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new("hw", me), conc_m()); md = o.modifiers.new("s", "SOLIDIFY"); md.thickness = .9; md.offset = 0
    box(conc_m(), (0, 0, 6.8), (15.6, 1.3, .45))
    ribs(mat("ring", (.7, .55, .12), .6), R + .08, w, [-.5], .12)
    arch(conc_m(), R, w, 0, 16, rough=.02); box(mat("dark", (.01, .01, .012), 1), (0, 16, 3), (9, .1, 7), bev=0); box(conc_m(), (0, 8, -.06), (9, 17, .1), bev=0)
    text(mat("sign", (.85, .83, .75), .5), "SILKYARA TUNNEL", (0, -.48, 5.85), .82, depth=.03)
    for x in (-5.4, 5.4):
        for k in range(4): lathe(plast("cone", (.9, .2, .03)), [(.2, 0), (.03, .6), (0, .62)], (x * (.8 + k * .13), -4 - k * 2.6, 0))
    for y in (2, 6, 10): ball(glow("bulb", (1, .75, .4), 25), (0, y, 4.1), .1)

def cam0(): return V((1.6, -23, 4.2)), V((0, 0, 7.2))

def s01(T):
    reset((.95, .62, .42), (.20, .36, .66), .75); portal(); sun((math.radians(52), 0, math.radians(-38)), 4.2, (1, .78, .55))
    r = random.Random(2); rk = [(rock(rock_m(), s=r.uniform(.35, 1.15), seed=i), r.uniform(-3.2, 3.2), r.uniform(-3.4, 1.4), r.uniform(4.2, 7.2), r.uniform(0, .5), r.random()) for i in range(60)]
    d = Dust(42, (.62, .52, .40), 1., 5); ins = bpy.context.scene.collection.objects
    # inside part, far away from the portal
    O = V((0, -200, 0)); y0 = O.y
    arch(conc_m(), 4, 1, y0 - 8, y0 + 8, rough=.03); ribs(rust_m(), 3.9, 1, [y0 - 5, y0 - 3, y0 - 1, y0 + 1, y0 + 3]); box(conc_m(), (0, y0, -.05), (9, 20, .1), bev=0)
    pl = pile(4, 1, y0 + 1.5, 4.5, 130, 3); d2 = Dust(18, (.5, .42, .33), .5, 9, "dust2")
    W = [worker(i, lamp=True) for i in range(4)]
    L = area((0, y0 - 5, 4.6), (0, y0 + 1, 1), 420, 2, (1, .72, .42)); k = point((1.5, y0 + 1, 3.8), 160, (1, .5, .25), .3)
    cut, c0 = 4.75, .75
    for i, p in enumerate(W): p.pose((i - 1.5, y0, 0))
    def u(t):
        if t < cut:
            a, b = cam0(); e = ss(t, 0, 1.6); q = t - c0
            cam(mv(a, (.4, -12.5, 2.9), e) + shake(t, .28 * math.exp(-max(0, q) * 1.0) * (q > 0)) + V((0, -2.0, .4)) * ss(t, 1.4, 4.6), mv(b, (0, 0, 3.2), e), 52)
            for o, x, y, z, dl, h in rk:
                f = max(0, q - dl); z1 = max(.25 + h * 2.6 * (1 - min(1, abs(x) / 3.6)), z - 6.5 * f * f); o.hide_render = q < dl * .4
                fr = min(f, .85); o.location = (x, y - fr * 1.2, z1); o.rotation_euler = (fr * 5 * h + h, fr * 3, h * 5)
            d.at(q - .15, (0, -.6, 2.2), (6.5, 7.5, 4.4), 2.5, 1.0, drift=(.2, -.7, .35))
        else:
            v = t - cut; fl = .35 + .65 * (noise.noise((t * 9, 0, 0)) > -.1) if v < 1.2 else 1
            L.data.energy = 420 * fl
            cam((.5 - .2 * v, y0 - 5.6 + v * .35, 1.75), (0, y0 + 2, 1.55), 50)
            for i, p in enumerate(W):
                x = (-1.45, -.45, .62, 1.6)[i]; back = ss(v, 0, 1.1)
                p.pose((x, y0 - .6 - back * (.5 + .2 * (i % 2)), 0), pi + (.9, .35, -.45, -.95)[i] * ss(v, .7 + .15 * i, 1.7 + .15 * i) * 2.3, lean=-.05,
                       lh=(-.33, -.30, 1.15 + .25 * (i % 2)), rh=(.33, -.28, 1.2), lf=(-.14, -.1, 0), rf=(.14, .12, 0), look=(0, -.1))
                p.face(smile=-.6, open=.45, brow=.8, angry=-.8, wide=1)
            d2.at(v + .5, (0, y0 + 1.2, 1.2), (3.6, 3, 2.2), 1.2, .8, fade=4.5)
    return u


# ---------------------------------------------------------------- cutaway
def s02(T):
    reset((.05, .08, .14), strength=.8)
    rm = mat("slab", (.27, .20, .15), .95, noise_amt=.55, noise_scale=.7, bump_amt=1., bump_scale=2.2, col2=(.12, .09, .075))
    R, w = 3.2, .8
    arch(conc_m(), R, w, -26, 26, "X", rough=.02, a0=0, a1=pi / 2, nl=30)
    box(rm, (0, 1.6, w + R + 5.0), (56, 3.4, 10), bev=0); box(rm, (0, 1.6, -5), (56, 3.4, 10), bev=0)
    box(conc_m(), (0, .02, w + R + .06), (56, .3, .16)); box(conc_m(), (0, .02, -.08), (56, .3, .16))
    for x in range(-25, 26, 2):
        tube(rust_m(), [(x, R, 0)] + [(x, R * math.cos(pi / 2 * i / 12) * .98, w + R * math.sin(pi / 2 * i / 12) * .98) for i in range(13)], .06, res=2)
    r = random.Random(5); m = rock_m()
    for i in range(270):
        rock(m, (r.uniform(-6, 6), r.uniform(.1, 2.8), r.uniform(0, 3.7)), r.uniform(.3, .85), i)
    red = glow("red", (1, .04, .02), 3)
    for x in (-6.4, 6.4): tube(red, [(x, -.1, -.05), (x, -.1, 4.15)], .05)
    tube(red, [(-6.4, -.1, 4.75), (6.4, -.1, 4.75)], .05)
    for s in (-1, 1): cyl(red, (s * 6.1, -.1, 4.75), .22, .5, (0, s * pi / 2, 0), r2=0, seg=12)
    text(glow("redt", (1, .10, .05), 2), "60 METER", (0, -.18, 5.6), .92, depth=.05)
    for x in (-4, 0, 4): point((x, -1.6, 2), 130, (1, .12, .05), .5)
    pipe(steel_m(), (-9, 1.2, .7), (8.2, 1.2, .7), .12, .02)
    A = [rescuer(i) for i in range(4)]; B = [worker(i) for i in range(6)]
    box(plast("mach", YEL), (-14.6, 1.3, .9), (1.6, 1.4, 1.3)); area((-11, -3, 3.4), (-11, 1, 1), 160, 1.5, (.55, .75, 1))
    area((11, -3, 3.4), (11, 1, 1), 230, 1.5, (1, .65, .3)); point((11, .8, 2.9), 90, (1, .6, .25), .2); area((0, -14, 12), (0, 0, 6), 900, 6, (.7, .8, 1))
    def u(t):
        x = mix(-11.0, 10.8, ss(t, .8, T - 1.6)); cam((x, -11.5 + 1.2 * math.sin(pi * cl(t / T)) * -1, 3.0), (x, 0, 2.9), 47)
        for i, p in enumerate(A):
            p.pose((-12.7 + i * 1.25, .9 + .5 * (i % 2), 0), pi / 2 - .5 + .3 * math.sin(i), lh=(-.25, -.35, 1.0), rh=(.25, -.38, 1.05 + .15 * math.sin(t * 2.5 + i)))
            p.talk(t + i, smile=-.1, brow=.3)
        for i, p in enumerate(B):
            q = (8.6 + i * .92, .85 + .55 * (i % 2), 0)
            if i % 3 == 1: sit(p, q, .25 - .1 * i)
            else: p.pose(q, -.25 + .12 * math.sin(i * 3 + t), lh=(-.2, -.2, 1.0))
            p.face(smile=-.25, brow=.5, angry=-.6, blink=blink(t, i))
    return u


# ---------------------------------------------------------------- inside with the thin pipe
def inside(y0=0., lite=1.):
    arch(conc_m(), 4, 1, y0 - 9, y0 + 8, rough=.03); ribs(rust_m(), 3.9, 1, [y0 + k for k in (-7, -5, -3, -1, 1)]); box(conc_m(), (0, y0 - 1, -.05), (9, 18, .1), bev=0)
    pile(4, 1, y0 + 1.0, 4.5, 130, 3)
    tube(plast("cable", (.02, .02, .02)), [(-3.1, y0 - 9 + i, 3.2 + .16 * math.sin(i * 1.6)) for i in range(11)], .03)
    for y in (-6, -2.5): ball(glow("bulb", (1, .75, .4), 25), (-2.9, y0 + y, 3.0), .08); point((-2.6, y0 + y, 2.9), 70 * lite, (1, .68, .35), .15)

def s03(T):
    reset((.02, .03, .05)); inside(lite=1.5); W = [worker(i, lamp=i == 2) for i in range(5)]
    P = pipe(mat("life", (.75, .78, .8), .25, 1., emit=.0), (.75, 3, .95), (.75, -.55, .95), .07, .012)
    area((3, -5, 3.6), (0, 0, .8), 300, 1.5, (.45, .62, 1)); g = point((.75, -.75, 1.1), 0, (1, .75, .4), .08)
    k2 = spot((-.8, -2.4, 2.2), (.7, -.5, .9), 420, 50, (1, .8, .55))
    dr = [ball(mat("water", (.7, .8, .9), .05, .3), s=(.014, .014, .03)) for _ in range(3)]
    def u(t):
        for i, p in enumerate(W):
            if i == 2: continue
            sit(p, [(-2.3, -.2, 0), (-1.25, .35, 0), 0, (2.2, -.1, 0), (2.7, -1.5, 0)][i], [.45, .15, 0, -.5, -.95][i], lean=.22, look=(.1 * math.sin(t * .8 + i), .28))
            p.face(smile=-.4, angry=-.7, brow=.4, blink=blink(t, i))
        w = W[2]; k = ss(t, 1.2, 2.6)
        w.pose((.42, -.80, 0), -pi / 2 - .12, hip=.42, lean=.05 + .18 * k, lf=(-.12, -.25, 0), rf=(.14, .25, 0), knee=(0, -1, .3), look=(1.05 * k, .1), tilt=-.12 * k,
               lh=(-.22, -.45, .92), rh=(.28, -.42, .95))
        w.face(smile=mix(-.3, .25, ss(t, 4, 5.4)), brow=.6, angry=-.5, blink=blink(t, 2), eye=(.4, 0))
        g.data.energy = 14 * ss(t, 2.6, 4)
        for i, o in enumerate(dr): f = (t * .8 + i * .37) % 1; o.location = (-.9 + i * .95, .1 - i * .4, 4.2 - 4.2 * f * f)
        if t < 2.9: cam((mix(-.9, -.3, t / 3), -5.8 + t * .35, 1.35), (.15, 0, 1.0), 46)
        else: v = t - 2.9; cam((-.35 + .05 * v, -2.55 + .16 * v, 1.28), (.45, -.65, 1.10), 30)
    return u


# ---------------------------------------------------------------- food + camera
def s04(T):
    reset((.03, .04, .06)); st = mat("pin", (.42, .43, .45), .5, .6, bump_amt=.12, bump_scale=30, noise_amt=.3)
    pipe(st, (0, -2, 0), (0, 16, 0), .5, .02); ribm = rust_m()
    for y in range(0, 16, 2): tube(ribm, [(.49 * math.cos(a * pi / 12), y, .49 * math.sin(a * pi / 12)) for a in range(24)], .014, closed=True)
    ends = [ball(glow("end", (1, .8, .5), 6), (0, 16.2, 0), .5)]; pl = [point((0, y, .3), 9, (1, .8, .55), .1) for y in (2, 6, 10, 14)]
    pk = []
    for i in range(4):
        e = empty(); box(mat("food%d" % (i % 2), [(.8, .55, .15), (.75, .75, .72)][i % 2], .45, bump_amt=.4, bump_scale=9), (0, 0, 0), (.30, .42, .17), parent=e, bev=.05)
        box(plast("tape", (.75, .1, .05)), (0, 0, 0), (.31, .06, .175), parent=e, bev=.01); pk.append(e)
    inside(-60); W = [worker(i) for i in range(7)]; area((.5, -66, 2.6), (0, -61, 1.2), 260, 1.2, (1, .82, .6))
    ring = lathe(mat("black", (0, 0, 0), 1), [(.235, 0), (.6, 0)], key="iris_ring")
    R = [rescuer(i, False) for i in range(5)]; Y2 = -120
    arch(conc_m(), 4, 1, Y2 - 6, Y2 + 6, rough=.02); ribs(rust_m(), 3.9, 1, [Y2 + k for k in (0, 2, 4)]); box(conc_m(), (0, Y2, -.05), (9, 14, .1), bev=0)
    area((-2, Y2 - 5, 3.5), (0, Y2, 1.2), 380, 1.5, (1, .78, .5)); area((3, Y2 + 2, 3.5), (0, Y2, 1.4), 220, 1, (.5, .7, 1))
    box(conc_m(), (0, Y2 + 6, 3), (10, .2, 7), bev=0)
    #scr = box(plast("scrb", (.02, .02, .025)), (0, Y2 - 1.35, .98), (.62, .06, .42)); box(glow("scr", (.35, .75, 1), 2.2), (0, Y2 - 1.31, .98), (.55, .02, .35), bev=0)
    a, b = 3.5, 6.6
    def u(t):
        ring.hide_render = not (a <= t < b)
        if t < a:
            y = -1.4 + t * 2.6; cam((0, y, .08), (0, y + 3, -.03), 78, roll=.12 * math.sin(t * 1.3))
            for i, e in enumerate(pk): e.location = (.05 * math.sin(i * 2), y + 1.25 + i * .95 + .12 * math.sin(t * 2 + i), -.38); e.rotation_euler = (.03 * math.sin(t * 14 + i), 0, .2 * math.sin(i * 3))
        elif t < b:
            v = t - a; c = V((0, -64.6 + .12 * v, 1.55)) + shake(t, .035, 2.5); cam(c, (0, -61, 1.35), 62, roll=.05 * math.sin(t * 1.7))
            ring.location = c + V((0, .42, 0)); ring.rotation_euler = (pi / 2, 0, 0)
            for i, p in enumerate(W):
                x = [-.75, 0, .72, -1.15, -.38, .4, 1.15][i]; y = -62.6 if i < 3 else -61.7; wv = i % 2 == 0
                h = (.42 + .10 * math.sin(t * 9 + i), -.12, 1.72)
                p.pose((x, y, 0), .12 * -x, rh=h if wv else (.25, -.3, 1.1), lh=(-.42 - .1 * math.sin(t * 8 + i), -.12, 1.7) if not wv else (-.25, -.2, .9), hip=.84 + .02 * math.sin(t * 6 + i), look=(0, -.05))
                p.face(smile=1, open=.35 + .3 * abs(math.sin(t * 5 + i)), brow=.6, blink=blink(t, i))
        else:
            v = t - b; cam((mix(-.6, .35, v / 2.4), Y2 - 4.4, 1.35), (0, Y2, 1.35), 43)
            for i, p in enumerate(R):
                x = [-.62, .62, 0, -1.35, 1.35][i]; j = abs(math.sin(t * 6 + i * .9)); 
                p.pose((x, Y2 + [0, 0, .6, .7, .7][i], .10 * j), -.25 * x, rh=(.42, -.12, 1.85), lh=(-.42, -.12, 1.85) if i != 1 else (-.6, .0, 1.35), look=(-.35 * x, -.1))
                p.face(smile=1, open=.8, brow=.8)
    return u


# ---------------------------------------------------------------- auger
def rig(y=0.):
    e = empty((0, y, 0)); ym = plast("rigy", (.8, .42, .02)); dk = dsteel_m()
    box(ym, (0, -2.6, 1.15), (1.7, 1.9, 1.3), parent=e, bev=.08); cyl(dk, (0, -1.4, 1.15), .52, .5, (pi / 2, 0, 0), e)
    for x in (-.75, .75): box(dk, (x, -1.0, .16), (.18, 7.5, .22), parent=e); cyl(steel_m(), (x, -.6, 1.15), .07, 2.6, (pi / 2, 0, 0), e)
    for i in range(6): box(plast("vent", (.03, .03, .03)), (-.5 + i * .2, -3.56, 1.3), (.09, .04, .7), parent=e)
    cyl(dk, (.55, -2.4, 2.1), .08, .7, parent=e); box(glow("beac", (1, .35, .02), 12), (-.5, -2.4, 1.92), (.16, .16, .2), parent=e)
    return e

def s05(T):
    reset((.03, .045, .08)); arch(conc_m(), 4, 1, -9, 6, rough=.03); ribs(rust_m(), 3.9, 1, [-7, -5, -3, -1, 1]); box(conc_m(), (0, -1, -.05), (9, 18, .1), bev=0)
    pile(4, 1, 1.2, 4.5, 150, 6); g = rig(-1.4); P = pipe(steel_m(), (0, 0, 0), (0, 5, 0), .46, .02); P2 = [tube(rust_m(), [(.465 * math.cos(a * pi / 12), 0, .465 * math.sin(a * pi / 12)) for a in range(24)], .018, closed=True) for _ in range(3)]
    H = helix(dsteel_m(), .40, .08, 5.4, 9); R = [rescuer(i) for i in range(3)]
    area((2.2, -6, 4), (0, -1, 1), 520, 1.6, (1, .72, .42)); area((3.4, -2, 3.6), (0, 0, 1), 260, 1, (.45, .65, 1)); sp = Sparks(46); d = Dust(16, alpha=.35)
    # section view of the cutter in rock
    X = 60.; rr = random.Random(8); rm = rock_m()
    for i in range(150):
        z, y = rr.uniform(-2.8, 2.8), rr.uniform(-3, 5)
        if abs(z) < .62 and y < 2.0: continue
        rock(rm, (X + rr.uniform(.3, 1.3), y, z), rr.uniform(.35, .8), i)
    box(rm, (X + 1.5, 1, 0), (.4, 10, 8), bev=0)
    loose = [(rock(rm, s=rr.uniform(.05, .16), seed=i), rr.random(), rr.uniform(-.4, .4)) for i in range(26)]
    Q = arch(steel_m(), .5, 0, -6, 0, a0=-pi / 2, a1=pi / 2, n=20, nl=4) ; Q.location = (X + .15, 0, 0)
    H2 = helix(dsteel_m(), .46, .09, 6, 10); hd = empty()
    cyl(steel_m(), (0, .15, 0), .30, .5, (-pi / 2, 0, 0), hd, r2=.05)
    for k in range(5): box(mat("tooth", (.75, .6, .3), .3, 1), (.34 * math.cos(k * 1.257), .12, .34 * math.sin(k * 1.257)), (.12, .34, .10), (0, -k * 1.257, 0), hd)
    area((X - 3.5, -2.5, 2.5), (X, 0, 0), 330, 1.2, (1, .74, .45)); area((X - 3, 3.5, -1), (X, .5, 0), 160, 1, (.45, .65, 1)); sp2 = Sparks(50, seed=6); cut = 3.1
    def u(t):
        if t < cut:
            y = -1.1 + .32 * t; P.location = (0, y, 1.15)
            for i, o in enumerate(P2): o.location = (0, y + .4 + i * 1.6, 1.15)
            H.location = (0, y - .5, 1.15); H.rotation_euler = (0, t * 7, 0); g.location = (0, y - .35 + .01 * math.sin(t * 60), 0)
            cam(V((3.3 - .15 * t, -4.3 + .25 * t, 1.0)) + shake(t, .02, 14), (-.5, -.35, 1.45), 56)
            for i, p in enumerate(R): p.pose([(-1.7, -.6, 0), (-2.4, .1, 0), (-2.1, -1.9, 0)][i], [.9, .7, 1.2][i], rh=(.25, -.4, 1.1 + .1 * math.sin(t * 4 + i)), lh=(-.2, -.35, 1.0)); p.face(smile=.2, brow=.3)
            sp.at(t, (0, 1.4, 1.2), (0, -1.1, .2), 3.4); d.at(t + .4, (0, 1.5, .8), (1.6, 1.2, 1), .7, .8)
        else:
            v = t - cut; y = -1.3 + .62 * v; a = t * 7.5
            H2.location = (X, y - 5.9, 0); H2.rotation_euler = (0, a, 0); hd.location = (X, y, 0); hd.rotation_euler = (0, a, 0); Q.location = (X + .15, y - .35, 0)
            cam(V((X - 3.7, -.7 + .5 * v, .55)) + shake(t, .03, 16), (X, y + .1, 0), 46)
            sp2.at(t, (X - .15, y + .35, 0), (-.5, -.4, .2), 3.0)
            for o, ph, z in loose: f = (v * 1.1 + ph) % 1; o.location = (X - .25 - .5 * f, y + .3 - 1.3 * f, z + .5 * f - 1.8 * f * f); o.rotation_euler = (f * 9, ph * 6, 0)
    return u


# ---------------------------------------------------------------- blade breaks
def s06(T):
    reset((.015, .02, .035)); X = 0; rm = rock_m(); rr = random.Random(12)
    for i in range(110): rock(rm, (rr.uniform(-1.6, 1.6), rr.uniform(.9, 2.2), rr.uniform(-1.8, 1.8)), rr.uniform(.3, .6), i)
    rb = rust_m()
    for i in range(7): tube(rb, [(-1.8, .52 + .05 * math.sin(i), -1.2 + i * .4), (0, .46, -1.18 + i * .4 + .05 * math.sin(i * 2)), (1.8, .55, -1.15 + i * .4)], .035)
    for i in range(6): tube(rb, [(-1.1 + i * .44, .60, -2), (-1.08 + i * .44, .56, 0), (-1.1 + i * .44, .62, 2)], .035)
    hd = empty(); st = steel_m(); cyl(dsteel_m(), (0, -.6, 0), .15, 1.3, (pi / 2, 0, 0), hd); cyl(st, (0, .05, 0), .22, .3, (-pi / 2, 0, 0), hd, r2=.08)
    bl = []
    for k in range(3):
        e = empty(parent=hd); a = k * 2.094; e.rotation_euler = (0, a, 0)
        b1 = box(st, (.27, 0, 0), (.36, .07, .20), (.35, 0, 0), e); b2 = empty((.45, 0, 0), parent=e); box(st, (.17, 0, 0), (.36, .07, .20), (.35, 0, 0), b2); box(mat("tooth", (.75, .6, .3), .3, 1), (.33, .05, 0), (.10, .14, .24), (.35, 0, 0), b2); bl.append(b2)
    sh = [(box(st, size=(rr.uniform(.03, .1), .02, rr.uniform(.03, .08)), bev=0), V((rr.gauss(0, 1), -abs(rr.gauss(.8, .5)), rr.gauss(.2, 1)))) for _ in range(16)]
    L = area((-1.8, -2.4, 1.6), (0, .3, 0), 190, .8, (1, .75, .5)); L2 = area((2, -1, -1), (0, .3, 0), 80, .8, (.4, .6, 1)); sp = Sparks(70, seed=4, size=.009); spb = Sparks(120, seed=9, life=1.6, size=.011)
    fl = point((0, -.1, 0), 0, (1, .6, .2), .1)
    Y2 = -60; arch(conc_m(), 4, 1, Y2 - 6, Y2 + 6, rough=.03); ribs(rust_m(), 3.9, 1, [Y2, Y2 + 2, Y2 + 4]); box(conc_m(), (0, Y2, -.05), (9, 14, .1), bev=0); pile(4, 1, Y2 + 2, 4, 90, 3)
    R = [rescuer(i, False) for i in range(3)]; area((-2.2, Y2 - 3, 3.2), (0, Y2, 1.3), 120, 1, (.5, .68, 1)); area((2.4, Y2 + 1.5, 2.8), (0, Y2, 1.4), 110, .6, (1, .6, .3))
    brk, cut = 2.75, 4.7
    def u(t):
        if t < cut:
            q = t - brk; ang = t * 6 if q < 0 else brk * 6 + .05 * math.sin(q * 30) * math.exp(-q * 4)
            hd.location = (0, .30 - .5 * (1 - ss(t, 0, 1.6)), 0); hd.rotation_euler = (0, ang, 0)
            w = max(0, q) * .55                                      # slow motion after the snap
            for k, b in enumerate(bl):
                b.location = V((.45, 0, 0)) + V((.9, -1.5 - .3 * k, .35 * (k - 1))) * w; b.rotation_euler = (w * 5, w * (6 - k * 3), w * 4)
            for o, d in sh: o.hide_render = q < 0; o.location = V((.1, .15, 0)) + d * w * 1.7; o.rotation_euler = (d.x * w * 8, d.y * w * 9, d.z * 5)
            sp.at(t, (.2, .42, .1), (0, -.9, .2), 2.4, on=.8 < t < brk); spb.at(max(0, q) * .6, (.1, .35, 0), (0, -.8, .2), 2.6, on=q > 0, g=2.5, once=True)
            fl.data.energy = 260 * math.exp(-max(0, q) * 5) * (q > 0) + (25 if .8 < t < brk else 0); L.data.energy = 190 * (1 - .55 * ss(q, .5, 1.8))
            cam(V((-.95 + .1 * t, -2.35 + .12 * t, .35)) + shake(t, .025 if q < 0 else .06 * math.exp(-q * 3), 15), (.05, .3, 0), 44)
        else:
            v = t - cut
            for i, p in enumerate(R):
                p.pose([(0, Y2, 0), (-.95, Y2 + .8, 0), (.95, Y2 + .7, 0)][i], [0, .5, -.5][i], lean=.10, look=(0, .34 + .12 * ss(v, 0, 1)), lh=(-.27, -.06, .82), rh=(.27, -.06, .82) )
                p.face(smile=-.9, angry=-1, brow=.3, blink=.45)
            cam((.12, Y2 - 2.5 + .22 * v, 1.42), (0, Y2, 1.45), 38)
    return u


# ---------------------------------------------------------------- rat-hole miners
def s07(T):
    reset((.02, .02, .03)); st = mat("pin", (.40, .36, .32), .55, .6, bump_amt=.15, bump_scale=30, noise_amt=.4)
    pipe(st, (0, -.3, 0), (0, 9, 0), .55, .02)
    for y in (1.5, 3.5, 5.5): tube(rust_m(), [(.54 * math.cos(a * pi / 12), y, .54 * math.sin(a * pi / 12)) for a in range(24)], .016, closed=True)
    M = Person(shirt=(.30, .27, .22), pants=(.1, .09, .08), skin=2, helmet=ORANGE, moustache=True, lamp=True, dirty=True)
    N = Person(shirt=(.45, .12, .05), pants=(.08, .08, .1), skin=0, helmet=YEL, beard=True, lamp=True, dirty=True)
    rr = random.Random(4); rm = rock_m()
    rocks = [rock(rm, (rr.uniform(-.42, .42), rr.uniform(-.65, -.25), rr.uniform(-.45, .45)), rr.uniform(.14, .3), i) for i in range(46)]
    bits = [(rock(rm, s=rr.uniform(.012, .035), seed=i), rr.random(), rr.uniform(-.3, .3)) for i in range(16)]; ball(rm, (0, 9.1, 0), .7)
    fl = [rock(rm, (rr.uniform(-.2, .2), rr.uniform(0, 3), -.47), rr.uniform(.03, .09), i) for i in range(34)]
    tool = empty(); cyl(mat("wood", (.3, .17, .07), .7), (0, 0, 0), .018, .34, parent=tool); lathe(steel_m(), [(.001, 0), (.05, .02), (.055, .1), (.02, .14)], (0, 0, .15), scale=(1, .35, 1), parent=tool)
    f0 = point((.05, .0, .18), 5, (1, .8, .55), .06); f1 = point((0, .25, .42), 7, (1, .72, .42), .08); f2 = point((0, 2.6, .42), 12, (1, .7, .4), .08); d = Dust(10, alpha=.22)
    cut = 3.6
    def u(t):
        dig = math.sin(t * 5.2); adv = .05 * t
        yb = 2.42 - adv                                                     # person space: +z is forward (-Y), -y is down
        M.pose((0, yb, -.20), rot=(pi / 2, 0, 0), hip=.80, lean=-.10, look=(.05 * math.sin(t * 2), -1.5), lf=(-.14, .02, .02), rf=(.14, .05, .05 + .05 * dig),
               lh=(-.24, -.20, 1.72 + .03 * dig), rh=(.17, -.02 + .05 * dig, 1.84 + .10 * dig), lpole=(-1, -.2, -.3), rpole=(1, -.1, -.3), lhd=(.2, 0, 1), rhd=(-.2, -.1, 1))
        M.face(smile=-.15, open=.22 + .15 * abs(dig), angry=.35, blink=blink(t, 1))
        N.pose((0, yb + 2.3, -.20), rot=(pi / 2, 0, 0), hip=.80, lean=-.1, look=(0, -1.5), lh=(-.24, -.2, 1.65 + .08 * math.sin(t * 3)), rh=(.24, -.2, 1.65 - .08 * math.sin(t * 3)), lpole=(-1, 0, 0), rpole=(1, 0, 0))
        N.face(smile=-.1, open=.2)
        hand = M.root.matrix_world @ V((.17, 0, 1.92)); tool.location = (.17, yb - 1.95 - .10 * dig, -.20 + .02 + .05 * dig); tool.rotation_euler = (pi / 2 + .25 * dig, 0, .15)
        for o, ph, x in bits: f = (t * 1.3 + ph) % 1; o.location = (x * (1 + f * .4), -.05 + .5 * f, -.12 + .2 * f - .55 * f * f); o.rotation_euler = (f * 8, ph * 7, 0)
        d.at((t % 2.4), (0, -.1, -.1), (.3, .5, .25), .22, 1.2, fade=2.2)
        if t < cut:                                                         # from the rock face, looking back at him
            for o in rocks: o.hide_render = True
            cam(V((-.16 + .03 * t, -.58, .13)) + shake(t, .008, 6), (.02, 1.2, -.08), 66)
        else:                                                               # over the shoulder
            for o in rocks: o.hide_render = False
            cam(V((-.33, 1.02 - .04 * t, .30)) + shake(t, .010, 6), (.16, -.3, -.14), 70); f1.location = (-.1, .35, .4); f1.data.energy = 16
    return u


# ---------------------------------------------------------------- breakthrough
def garland(H_or_p):
    o = [ball(mat("mari%d" % (i % 2), [(.95, .35, .01), (.95, .62, .03)][i % 2], .8, bump_amt=.6, bump_scale=70), parent=H_or_p.root) for i in range(22)]
    def at(hip=.84, lean=0.):
        for i, b in enumerate(o):
            a = 2 * pi * i / 22; b.location = (.135 * math.sin(a), -.155 - .02 * math.cos(a) if math.cos(a) < .3 else -.10 + .1 * math.cos(a), hip + .36 + .19 * math.cos(a)); b.scale = (.030,) * 3
    at(); return at

def s08(T):
    reset((.02, .03, .07)); inside(lite=1.2)
    pipe(steel_m(), (0, 4, .95), (0, -.7, .95), .50, .02); tube(rust_m(), [(.5 * math.cos(a * pi / 12), -.7, .95 + .5 * math.sin(a * pi / 12)) for a in range(24)], .025, closed=True)
    W = worker(0); g = garland(W); S = empty(); box(plast("str", (.8, .25, .03)), (0, 0, 0), (.56, 2.0, .05), parent=S)
    for x in (-.27, .27): cyl(steel_m(), (x, 0, 0), .02, 2.3, (pi / 2, 0, 0), S)
    R = [rescuer(i, False) for i in range(8)]; G = [worker(i + 1) for i in range(6)]; gg = [garland(p) for p in G[:6]]
    area((-2.6, -5, 3.4), (0, -1, 1), 330, 1.4, (1, .70, .38)); area((2.8, -4, 3.2), (0, -1, 1.2), 260, 1.2, (1, .76, .48)); rl = point((3.2, -6, 2.4), 60, (1, .1, .05), .2); bl = point((-3.2, -6, 2.4), 60, (.1, .25, 1), .2)
    r = random.Random(6); pet = [(ball(mat("pet%d" % (i % 3), [(.95, .35, .02), (.95, .65, .05), (.8, .05, .12)][i % 3], .7), s=(.022, .03, .006)), r.uniform(-2.2, 2.2), r.uniform(-3.6, .4), r.random(), r.random() * 6) for i in range(90)]
    a, b = 4.3, 6.1
    def u(t):
        fl = math.sin(t * 9); rl.data.energy = 90 * max(0, fl); bl.data.energy = 110 * max(0, -fl)
        for o, x, y, ph, k in pet: f = (t * .28 + ph) % 1; o.hide_render = t < 2.2; o.location = (x + .15 * math.sin(t * 2 + k), y, 3.9 - 3.9 * f); o.rotation_euler = (t * 3 + k, t * 2 + k, k)
        fin = t >= b
        if not fin:
            e = ss(t, .1, 3.0); y = mix(1.3, -2.0, e); z = .72 + .02 * math.sin(t * 7); S.location = (0, y, z)
            W.pose((0, y + .85, z + .12), rot=(-pi / 2, 0, pi), lh=(-.27, -.1, .85), rh=(.38, -.42 - .05 * math.sin(t * 8), 1.35) if t > 1.6 else (.27, -.1, .85), look=(0, .22)); g()
            W.face(smile=ss(t, 1, 2.2), open=.35 * ss(t, 2, 3), brow=.4, blink=blink(t, 3))
        for i, p in enumerate(R):
            sd = -1 if i % 2 else 1; q = i // 2; c = abs(math.sin(t * 8 + i)); x = sd * (.98 + .18 * (q % 2))
            if fin: p.pose((sd * (1.75 + .35 * q), -1.0 + .5 * q, 0), -sd * .4)
            else: p.pose((x, -2.9 + q * .85, 0), sd * (pi / 2 - .1) * -1 + (0 if sd > 0 else 0))
            p.root.rotation_euler[2] = -sd * (.5 if fin else 1.35)
            p.pose(lh=(-.03 - .12 * c, -.36, 1.30), rh=(.03 + .12 * c, -.36, 1.30), look=(0, .15 if not fin else 0), hip=.84 + .012 * c); p.face(smile=1, open=.5 + .3 * math.sin(t * 5 + i), brow=.6)
        for i, p in enumerate(G):
            show(p.root, fin)
        if fin:
            show(W.root, True); S.location = (0, 50, 0)
            for i, p in enumerate([W] + G):
                x = [0, -.62, .62, -1.2, 1.2, -.32, .32][i]; y = [-2.2, -2.1, -2.1, -1.6, -1.6, -1.2, -1.2][i]
                up = i in (0, 3, 4); j = abs(math.sin(t * 6 + i)); p.pose((x, y, .07 * j), -.2 * x, rh=(.38, -.1, 1.88) if up or i == 2 else (.52, .02, 1.36), lh=(-.38, -.1, 1.88) if up or i == 1 else (-.52, .02, 1.36))
                p.face(smile=1, open=.75, brow=.7, blink=0)
            v = t - b; cam((mix(-.35, .25, v / 2.4), -6.6 + .25 * v, 1.55), (0, -1.8, 1.32), 42)
        elif t < a: cam((mix(1.1, .5, t / a), mix(-5.7, -5.0, t / a), 1.95), (0, mix(-.4, -1.7, ss(t, .3, 3)), .95), 47)
        else: v = t - a; cam((.22, -1.72 - .05 * v, 1.95), (.02, -2.86, .86), 34)
    return u


def s09(T):
    reset((.95, .62, .42), (.20, .36, .66), .75); portal(); sun((math.radians(52), 0, math.radians(-38)), 4.2, (1, .78, .55)); area((-3, -14, 4), (0, -8, 1.3), 260, 2.5, (1, .85, .7))
    W = [worker(i) for i in range(9)]; [garland(p) for p in W[:5]]
    def u(t):
        for i, p in enumerate(W):
            row = i >= 5; x = (i - 2) * .66 if not row else (i - 6.5) * .70; y = -9.6 + .75 * row
            wv = i in (0, 2, 4) and t > .6
            p.pose((x, y, .05 * row), -.12 * x, rh=(.42 + .09 * math.sin(t * 8 + i), -.12, 1.74) if wv else (.45, .02, 1.34), lh=(-.45, .02, 1.34) if i % 2 else (-.27, -.06, .82), hip=.84 + .006 * math.sin(t * 3 + i))
            p.face(smile=.95, open=.35 if wv else .1, brow=.4, blink=blink(t, i))
        a, b = cam0(); k = ss(t, 3.0, T - .15)
        cam(mv((.5 - .12 * t, -13.6, 1.75), a, k), mv((0, -9.4, 1.35), b, k), mix(40, 52, k))
    return u

SHOTS = {"01": s01, "02": s02, "03": s03, "04": s04, "05": s05, "06": s06, "07": s07, "08": s08, "09": s09}
