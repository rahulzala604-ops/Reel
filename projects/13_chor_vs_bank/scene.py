"""Story 3 - Chor banam bank. Awareness only: shows how to spot and stop ATM fraud, never how a device is made.
No real bank name or logo; the thief's face stays covered."""
from blender_kit import *

BL, OR = (.25, .45, 1), (1, .62, .32)
def thief(): return Person(shirt=(.022, .024, .03), pants=(.03, .03, .04), skin=1, hood=True, mask=True, gloves=(.015, .015, .018), hair=False)
def cust(i=0): return Person(shirt=[(.62, .58, .46), (.10, .40, .34)][i], pants=[(.10, .13, .22), (.16, .12, .09)][i], skin=i, moustache=i == 1)

SLOT = V((.17, -.335, 1.20)); PAD = V((0, -.47, .945))                     # card slot and keypad centres

def digits(m, s, loc, size, rot=(pi / 2, 0, 0), parent=None): return text(m, s, loc, size, rot, parent, depth=.002)

def atm(screen="WELCOME", scol=(.03, .22, .75)):
    """cash machine at origin, front toward -Y"""
    e = empty(); b = mat("atmb", (.60, .62, .66), .38, .35); d = plast("atmd", (.045, .06, .10), .35); st = steel_m()
    box(b, (0, .05, .42), (.78, .70, .84), parent=e, bev=.03); box(d, (0, .08, 1.38), (.78, .64, 1.05), parent=e, bev=.03)
    box(b, (0, -.22, .87), (.78, .62, .08), parent=e, bev=.025)                                    # shelf
    box(mat("hdr", (.02, .16, .45), .3, coat=.4), (0, -.10, 1.98), (.84, .55, .24), parent=e, bev=.03); digits(glow("hdt", (.85, .93, 1), 2.2), "24x7  ATM", (0, -.383, 1.98), .135, parent=e)
    box(plast("bez", (.01, .01, .012), .2), (-.09, -.25, 1.42), (.48, .04, .40), parent=e); e_s = box(glow("scr%.2f%.2f" % scol[:2], scol, 1.5), (-.09, -.272, 1.42), (.42, .012, .33), parent=e, bev=0)
    t = digits(glow("sct", (.9, .97, 1), 2), screen, (-.09, -.283, 1.45), .058, parent=e)
    box(d, SLOT + V((0, .045, 0)), (.18, .08, .13), parent=e, bev=.015); box(mat("blk", (0, 0, 0), .9), SLOT + V((0, .004, 0)), (.105, .012, .010), parent=e, bev=0)
    led = box(glow("led", (.05, 1, .25), 3), SLOT + V((0, .003, .040)), (.10, .008, .008), parent=e, bev=0)
    box(d, (0, -.30, 1.045), (.46, .07, .08), parent=e, bev=.015); box(mat("blk"), (0, -.338, 1.045), (.36, .006, .022), parent=e, bev=0)
    keypad(e, PAD); area((0, -.62, 2.0), (0, -.45, .9), 7, .4, (.9, .95, 1), e)
    return e, t, e_s

def keypad(parent, at, col=(.40, .42, .45), fake=False):
    k = empty(at, parent=parent); box(mat("kpb%d" % fake, (.10, .11, .12) if not fake else (.13, .13, .14), .4, .7), (0, 0, -.018), (.26, .23, .035), parent=k, bev=.008)
    km = mat("key%d" % fake, col, .35, .8); tx = mat("keyt", (.95, .95, .95), .5, emit=.4)
    for r in range(4):
        for c in range(4):
            lab = ["123", "456", "789", "*0#"][r][c] if c < 3 else ""; m = km if c < 3 else plast("kc%d" % r, [(.75, .05, .04), (.85, .55, .02), (.05, .5, .12), (.3, .3, .32)][r])
            p = (-.082 + c * .054, .075 - r * .050, .008); box(m, p, (.044, .038, .02), parent=k, bev=.006)
            if lab: digits(tx, lab, (p[0], p[1], .0195), .026, (0, 0, 0), k)
    return k

def booth(lamp=1., glass=True):
    w = mat("bw", (.16, .19, .26), .55, bump_amt=.08, bump_scale=20); f = mat("bf", (.13, .14, .17), .22, noise_amt=.35, noise_scale=4, coat=.3)
    box(f, (0, -2.0, -.05), (3.2, 5.4, .1), bev=0); box(w, (0, .62, 1.4), (3.2, .1, 2.8), bev=0)
    for x in (-1, 1): box(w, (x * 1.6, -1.1, 1.4), (.1, 3.5, 2.8), bev=0); box(glow("neon", (.15, .40, 1), 3), (x * 1.54, -1.1, 2.55), (.02, 3.2, .035), bev=0)
    box(w, (0, -1.1, 2.82), (3.2, 3.5, .08), bev=0); box(glow("tl", (.9, .95, 1), 5), (0, -1.0, 2.76), (.9, .5, .02), bev=0)
    area((0, -1.0, 2.7), (0, -1.0, 0), 62 * lamp, .9, (.80, .90, 1)); area((-1.3, -2.6, 2.3), (0, -.5, 1.2), 55 * lamp, .7, OR); area((1.4, -2.2, 1.9), (0, -.6, 1.2), 34 * lamp, .5, BL)

def card(col=(.05, .16, .55)):
    c = empty(); box(mat("card", col, .3, coat=.5), (0, 0, 0), (.0856, .054, .0022), parent=c, bev=.001); g = mat("gold", (.95, .66, .22), .25, 1.)
    box(g, (-.024, .004, .0014), (.013, .011, .0006), parent=c, bev=0); 
    for i in (-1, 0, 1): box(mat("blk"), (-.024, .004 + i * .0032, .00175), (.013, .0006, .0002), parent=c, bev=0)
    digits(mat("emb", (.85, .87, .9), .3, .6), "1234  5678  XXXX", (.0, -.009, .0014), .0085, (0, 0, 0), c); digits(mat("emb"), "BANK CARD", (.018, .017, .0014), .0075, (0, 0, 0), c)
    return c

def phone(lines, bg=(.02, .03, .06), col=(1, 1, 1), parent=None):
    p = empty(parent=parent); box(plast("ph", (.01, .01, .012), .2), (0, 0, 0), (.080, .010, .165), parent=p, bev=.009); box(glow("phs%.2f%.2f%.2f" % bg, bg, 1.2), (0, -.0055, 0), (.072, .002, .150), parent=p, bev=0)
    for s, z, sz, c in lines: digits(glow("pt%.2f%.2f%.2f" % c, c, 1.7), s, (0, -.0075, z), sz, parent=p)
    return p


def s01(T):
    reset((.012, .018, .04)); A, t_, s_ = atm(); led = glow("rec", (1, .02, .01), 8)
    box(mat("bw", (.16, .19, .26)), (0, .62, 1.4), (4, .1, 3), bev=0); area((-.9, -1.3, 1.9), SLOT, 13, .4, BL); area((.9, -1.0, 1.5), SLOT, 7, .25, OR); key = area((.1, -1.1, 1.8), SLOT, 5, .3)
    D = empty(); d = mat("skim", (.052, .068, .11), .35, coat=.2); box(d, (0, 0, 0), (.192, .030, .142), parent=D, bev=.014); box(mat("blk"), (0, -.0155, 0), (.107, .004, .011), parent=D, bev=0)
    box(glow("led", (.05, 1, .25), 3), (0, -.0155, .040), (.10, .003, .008), parent=D, bev=0); L = ball(led, (.080, -.016, -.055), .0042, parent=D)
    p = thief(); fl = point(SLOT + V((.08, -.05, -.055)), 0, (1, .03, .02), .01)
    C = card(); cut = 3.3
    def u(t):
        k = ss(t, .15, 1.25); pr = bump(t, 1.2, .3); pos = mv(SLOT + V((.20, -.30, -.12)), SLOT + V((0, -.012, 0)), k); D.location = pos; D.rotation_euler = (.0, 0, -.5 * (1 - k))
        rt = ss(t, 1.75, 2.8); h = pos + V((.085, -.075, -.055)) + V((.30, -.34, -.30)) * rt + V((0, -.004 * pr, 0))
        p.pose((.40, -.80, 0), pi + .35); q = p.root.matrix_world.copy(); p.root.rotation_euler = (0, 0, pi + .35); M = Matrix.Translation((.40, -.80, 0)) @ Matrix.Rotation(pi + .35, 4, "Z")
        loc = M.inverted() @ h; hd = (M.inverted().to_3x3() @ V((-.75, .45, .45))); p.pose((.40, -.80, 0), pi + .35, lh=loc, lhd=hd, lpole=(-.6, .3, -1)); p.face(angry=.6)
        on = t > 1.6 and int(t * 3.2) % 2 == 0; L.hide_render = not on; fl.data.energy = .12 * on
        if t < cut: C.location = (0, 0, -50); cam(V((-.14 + .035 * t, -.90 + .03 * t, 1.28)) + shake(t, .004, 5) + V((0, .006 * pr, 0)), SLOT + V((.03, 0, -.01)), 42)
        else:
            v = t - cut; g = ss(v, .15, 1.0); C.location = SLOT + V((0, mix(-.20, -.045, g), 0)); C.rotation_euler = (0, 0, pi / 2); cam(V((-.16, -.76 + .02 * v, 1.33)), SLOT + V((0, -.03, -.005)), 27)
    return u


def s02(T):
    reset((.012, .018, .04)); C = card(); C.scale = (10,) * 3; C.rotation_euler = (pi / 2 - .25, 0, 0)
    area((-1.2, -2.2, 1.6), (0, 0, 0), 60, .8, (1, .85, .65)); area((1.4, -1.6, .8), (0, 0, .2), 40, .6, BL); box(mat("bk", (.02, .03, .06), .6), (0, 2.2, 0), (9, .1, 9), bev=0)
    gm = glow("code", (1, .55, .08), 2.2); r = random.Random(2); N = []
    for i in range(30):
        N.append((digits(gm, str(r.randint(0, 9)), (0, 0, 0), .11), r.random(), r.uniform(-1, 1)))
    Lk = empty((0, -.1, .92)); br = mat("brass", (.85, .55, .16), .28, 1.); box(br, (0, 0, 0), (.46, .20, .38), parent=Lk, bev=.05); cyl(mat("blk"), (0, -.101, .03), .042, .01, (pi / 2, 0, 0), Lk); box(mat("blk"), (0, -.101, -.05), (.03, .01, .12), parent=Lk, bev=0)
    sh = tube(steel_m(), [(.15 * math.cos(a * pi / 14), 0, .15 * math.sin(a * pi / 14) + .10) for a in range(15)] , .035, Lk); tube_leg = [tube(steel_m(), [(x, 0, -.05), (x, 0, .10)], .035, sh) for x in (-.15, .15)]
    codes = [digits(glow("cd", (.3, 1, .45), 1.8), s, (0, -.32, 1.42), .20) for s in ("7 3 9 1", "4 0 8 5", "2 6 1 7")]
    Y = -40; p = thief(); ph = phone([("ERROR", .022, .021, (1, .05, .03)), ("COPY FAIL", -.012, .0125, (1, .35, .25))], (.10, .004, .006)); X = empty(parent=ph)
    booth_ = box(mat("bk"), (0, Y + 2.2, 1.5), (9, .1, 9), bev=0); area((-1.4, Y - 1.4, 2.3), (0, Y, 1.4), 45, .7, BL); area((1.4, Y + .6, 2.2), (0, Y, 1.5), 50, .5, OR); rl = point((0, Y - .45, 1.45), 2.2, (1, .06, .04), .05)
    cut = 5.55
    def u(t):
        if t < cut:
            sh.location.z = .12 * (1 - ss(t, 3.6, 3.9)); n = int(max(0, t - 2.4) / .62) % 3
            for i, o in enumerate(codes): o.hide_render = not (i == n and t > 2.4)
            for o, ph_, x in N:
                f = (t * .75 + ph_) % 1; o.hide_render = t < 1.1 or f > .93; e = f * f; o.location = (mix(-.24 + x * .10, x * .06, e) + .16 * x * math.sin(pi * f), -.30 - .25 * math.sin(pi * f), mix(.04, .88, f)); s = 1 - .5 * f; o.scale = (s,) * 3; o.rotation_euler = (pi / 2, 0, .3 * math.sin(t * 3 + ph_ * 9))
            k = ss(t, .8, 2.3); Lk.scale = (max(.001, ss(t, 1.2, 1.7)),) * 3; cam(mv((-.45, -1.35, .25), (.10 * math.sin(t * .6), -2.9, .75), k), mv((-.2, 0, .03), (0, 0, .62), k), 42)
        else:
            v = t - cut; j = shake(v, .012, 9); p.pose((0, Y, 0), .1, rh=(.05, -.40, 1.36), lh=(-.22, -.25, 1.0), look=(0, .22), rhd=(-.1, -.2, 1)); p.face(brow=1, wide=1.6, angry=-.5); ph.location = V((-.02, Y - .47, 1.42)) + j; ph.rotation_euler = (-.12, 0, pi * 0 + .0)
            ph.scale = (1.7,) * 3; cam((mix(.30, .10, ss(v, 0, .5)), Y - 1.75 + .1 * v, 1.60), (0, Y - .2, 1.50), 33)
    return u


def hand_type(p, base, rz, right, left, rd, ld, **k):
    M = Matrix.Translation(base) @ Matrix.Rotation(rz, 4, "Z"); I = M.inverted(); R = I.to_3x3()
    p.pose(base, rz, rh=I @ V(right), lh=I @ V(left), rhd=R @ V(rd), lhd=R @ V(ld), **k)

def s03(T):
    reset((.012, .018, .04)); A, t_, s_ = atm("ENTER PIN"); booth(1.1); c = cust(0); B = V((.02, -1.02, 0)); cam_o = empty((-.16, -.262, 1.70)); box(plast("ph", (.01, .01, .012), .2), (0, 0, 0), (.07, .04, .035), parent=cam_o, bev=.008)
    cyl(mat("lens", (.01, .01, .03), .05, coat=1.), (0, -.022, 0), .010, .008, (pi / 2, 0, 0), cam_o); rl = ball(glow("rec", (1, .02, .01), 6), (.026, -.021, .008), .0035, parent=cam_o); keys = [(-.03, .02), (.03, .02), (-.03, -.03), (.02, -.08)]
    cut, cov = 2.5, 4.3
    def u(t):
        n = int(t * 2.2) % 4; q = (t * 2.2) % 1; dn = .018 * bump(q, .1, .5); tg = PAD + V((keys[n][0] + .03, keys[n][1] - .115, .085 - dn)); k = ss(t, cov - .35, cov + .15)
        lf = mv((-.40, -.95, .95), PAD + V((-.055, -.045, .16)), k)
        hand_type(c, B, pi, lf, tg, mv((0, .8, -.3), (.9, .32, -.12), k), (-.12, 1, -.55), look=(0, .55), lpole=(-.9, .5, -.6), rpole=(.9, .5, -.6)); c.face(smile=.1 + .6 * k, brow=.2, blink=blink(t))
        rl.hide_render = int(t * 3) % 2 == 0; cam_o.hide_render = False
        if t < cut: show(cam_o, True); rl.hide_render = int(t * 3) % 2 == 0; cam((.06 - .05 * t, -.80 + .03 * t, 1.58 + .01 * t), (-.13, -.25, 1.70), 30)
        else: show(cam_o, False); cam(V((-.02, -.30, 1.66)) + shake(t, .003, 3), PAD + V((.0, -.09, 0)), 40)
    return u


def s04(T):
    reset((.012, .018, .04)); A, t_, s_ = atm("ENTER PIN"); booth(1.1); F = keypad(None, PAD + V((0, 0, .045)), (.46, .48, .50), True); box(mat("pcb", (.03, .28, .10), .5), (0, 0, -.037), (.22, .19, .004), parent=F, bev=0)
    c = cust(1); B = V((.05, -1.05, 0)); warn = area((.5, -1.2, 1.6), PAD, 9, .3, OR); ex = glow("ok", (.05, 1, .25), 0); kl = area((-.3, -.9, 1.5), PAD, 0, .3, (.4, 1, .6))
    peel, up_ = 3.6, 5.2
    def u(t):
        w = .010 * math.sin(t * 16) * (bump(t, 2.7, .8)); k = ss(t, peel, peel + 1.1); l = ss(t, up_ - .3, up_ + .8)
        F.location = PAD + V((0, 0, .045)) + V((.02 * k, -.05 * k - .10 * l, .13 * k + .20 * l)) + V((w, 0, abs(w) * .6)); F.rotation_euler = (.85 * k + .45 * l, w * 3, .06 * k)
        g = F.location + V((-.150, -.12, -.02)) + V((0, -.02 * k, -.06 * k)); app = ss(t, 1.7, 2.6); rh = mv((-.42, -1.0, 1.0), g, app)
        hand_type(c, B, pi, rh, mv((.36, -.95, .95), (.27, -.72, 1.0), app), (.55, .75, .15), (-.2, .8, .1), look=(0, .5 - .2 * l), lpole=(-.9, .5, -.6), rpole=(.9, .5, -.6)); c.face(smile=mix(0, -.1, k), brow=.9 * k, wide=1.3 * k, open=.35 * k); kl.data.energy = 9 * ss(t, peel + .8, peel + 1.6)
        z = ss(t, peel + .7, T - .5); cam(mv((-.52, -1.02, 1.42), (-.62, -1.12, 1.55), z) + shake(t, .003, 4), mv(PAD, PAD + V((0, -.02, .09)), z), mix(30, 37, z))
    return u


def s05(T):
    reset((.012, .018, .04)); A, t_, s_ = atm("INSERT CARD"); s2 = digits(glow("sct"), "SCAN QR", (-.09, -.283, 1.555), .045, parent=A); booth(1.3); C = card((.55, .07, .10)); th = thief(); c = cust(1); v0 = cust(0)
    r = random.Random(5); q = empty((-.09, -.285, 1.40), parent=A); wq = glow("qw", (1, 1, 1), 1.2); bk = mat("blk"); box(wq, (0, 0, 0), (.24, .004, .24), parent=q, bev=0); n = 21; cs = .21 / n
    me = bpy.data.meshes.new("qr"); bm = bmesh.new()
    for i in range(n):
        for j in range(n):
            cor = [(i, j), (n - 1 - i, j), (i, n - 1 - j)]; f = None
            for a, b in cor:
                if a < 7 and b < 7: f = a in (0, 6) or b in (0, 6) or (2 <= a <= 4 and 2 <= b <= 4)
                elif a < 8 and b < 8 and f is None: f = False
            if f if f is not None else r.random() < .48:
                x, z = (i - n / 2) * cs, (n / 2 - j - 1) * cs; bm.faces.new([bm.verts.new((x, -.003, z)), bm.verts.new((x + cs, -.003, z)), bm.verts.new((x + cs, -.003, z + cs)), bm.verts.new((x, -.003, z + cs))])
    bm.to_mesh(me); bm.free(); link(bpy.data.objects.new("qr", me), bk, q)
    ph = phone([("SCAN", .045, .016, (.3, 1, .5)), ("OK", -.02, .035, (.3, 1, .5))], (.01, .08, .04)); notes = [box(mat("note%d" % (i % 2), [(.45, .30, .55), (.50, .36, .60)][i % 2], .7), (0, 0, 0), (.15, .066, .0016), bev=0) for i in range(5)]
    cut = 3.2; tug = area((.5, -1.1, 1.5), SLOT, 8, .3, OR)
    def u(t):
        if t < cut:
            show(q, False); s2.hide_render = True; t_.hide_render = False; w = .003 * math.sin(t * 30) * bump(t, 1.0, 1.6); C.location = SLOT + V((w * 2, -.018 + w, 0)); C.rotation_euler = (0, 0, pi / 2)
            for x in notes: x.location.z = -50
            show(ph, False); k = ss(t, .5, 1.0); g = SLOT + V((.055, -.13, -.02)) + V((w * 2, w - .01, 0)); hand_type(v0, V((.12, -1.08, 0)), pi, (-.35, -.95, .95), mv((.45, -.95, .95), g, k), (0, .8, -.2), (-.35, .9, .1), look=(0, .3), rpole=(.9, .5, -.7)); v0.face(smile=-.6, brow=.6, open=.3, angry=-.5)
            cam(V((-.20 + .02 * t, -.88, 1.36)) + shake(t, .003, 4), SLOT + V((.0, -.02, -.01)), 30)
        else:
            v = t - cut; v0.root.location = (0, 0, -500); C.location = (0, 0, -50); show(q, v < 2.3); s2.hide_render = v >= 2.3; t_.hide_render = True; show(ph, True); B = V((.38, -.98, 0)); rz = pi - .75
            ca = ss(v, 2.2, 2.9); tk = ss(v, 3.3, 4.0)
            P = V((.10, -.70, 1.36)); hand_type(c, B, rz, mv((.05, -.85, 1.0), (.04, -.47, 1.0), ss(v, 2.6, 3.2) * (1 - tk)) + V((0, -.12, .25)) * tk, P + V((.05, -.06, -.07)), (-.1, .9, .1), (-.2, .3, .9), look=(-.55 + 1.1 * tk, .05), lpole=(-.8, .3, -.8), rpole=(.5, .6, -.8)); c.face(smile=mix(.4, 1, ca), open=.6 * ca, brow=.4, blink=blink(t))
            ph.location = P; ph.rotation_euler = (-.1, 0, pi - .35); ph.scale = (1.25,) * 3
            for i, x in enumerate(notes): b = V((0, -.335 - .10 * ca, 1.045 + i * .002)); h = c.hand[0].matrix_basis.translation; x.location = b if tk <= 0 else (c.root.matrix_world @ h) + V((0, 0, .06 + i * .012)); x.rotation_euler = (0, 0, 0) if tk <= 0 else (1.2, 0, .3 * (i - 2) * .5); x.hide_render = v < 2.1
            th.pose((-.60, -1.15, 0), pi * .80 - .3 * ss(v, 2.8, 3.4), rh=mix(0, 1, 0) or V((.25, -.30, mix(1.0, 1.75, ss(v, 3.0, 3.5)))), lh=V((-.25, -.30, mix(1.0, 1.75, ss(v, 3.0, 3.5)))), look=(-.35, .1)); th.face(brow=1, wide=1.4, angry=-.8)
            cam((mix(-.30, -.12, v / 5), -4.75 + .10 * v, 1.65), (-.06, -.7, 1.28), 41)
    return u


def s06(T):
    reset((.012, .018, .04)); A, t_, s_ = atm(); booth(1.35); c = cust(0); th = thief()
    ph = phone([("ALERT", .050, .019, (1, .16, .05)), ("BANK KABHI", .018, .0115, (1, 1, 1)), ("OTP / PIN", -.008, .0145, (1, .75, .1)), ("NAHI MANGTA", -.034, .0108, (1, 1, 1))], (.02, .05, .16))
    a, b = 3.0, 8.3
    def MI(B, dx): return (Matrix.Translation(B + V((dx, 0, 0))) @ Matrix.Rotation(-.25, 4, 'Z')).inverted()
    def u(t):
        B = V((.32, -1.35, 0)); near = ss(t, .5, 1.8); away = ss(t, b + .1, T - .3); x = mix(-1.25, -.42, near) - .85 * away; y = -1.55 - .35 * away; st = math.sin(t * 7) * (.12 if (.5 < t < 1.8 or t > b) else 0)
        th.pose((x, y, 0), .55 - .8 * away, rh=mv((.25, -.1, .85), (.42, -.20, 1.28), near * (1 - away)), lh=mv((-.25, -.1, .85), (-.35, -.38, 1.10), near * (1 - away)), rhd=(.6, -.3, .3) if near > .6 and away < .3 else None, lf=(-.11, -st, 0), rf=(.11, st, 0), look=(.35 * near * (1 - away), .1 * away)); th.face(brow=.5 - .3 * away, angry=-.3, smile=.5)
        P = V((.22, -1.78, 1.33)); st2 = .10 * ss(t, 7.2, 8.2)
        c.pose((B.x + st2, B.y, 0), -.25, lh=MI(B, st2) @ (P + V((st2 - .015, .055, -.10))), rh=(.24, -.12, .86) if t < 7.6 else mv((.24, -.12, .86), (.02, -.50, 1.40), ss(t, 7.6, 8.2)), lhd=(.15, -.35, 1), rhd=(-.1, -.2, 1) if t > 7.6 else None, look=(mix(0, -.65, ss(t, .9, 1.5)) * (1 - ss(t, 2.3, 2.9)) - .7 * ss(t, 7.2, 7.8), .12 + .25 * ss(t, 2.4, 2.9) * (1 - ss(t, 7.2, 7.8))))
        c.face(smile=mix(.1, -.35, ss(t, 6.5, 7.6)), brow=.5, angry=mix(-.2, .8, ss(t, 6.8, 7.8)), blink=blink(t))
        if a <= t < 7.0:
            v = t - a; ph.location = (0, -1.30, 40.0); ph.rotation_euler = (.04 * math.sin(t * 2), .03 * math.sin(t * 1.3), .06 * math.sin(t * 1.7)); s = 1 + .05 * bump(t % 1.1, 0, .25); ph.scale = (s,) * 3; cam((.0, -1.30 - .335 + .008 * v, 40.004), (0, -1.3, 40.0), 32)
        else:
            ph.location = P + V((st2, 0, 0)); ph.rotation_euler = (-.35, 0, pi - .25); ph.scale = (1.15,) * 3; cam((-.05 + .04 * t, -4.55 + .06 * t, 1.60), (-.05, -1.2, 1.24), 39)
    pl = area((-.35, -1.75, 40.35), (0, -1.3, 40), 2.0, .25, (1, .85, .7)); box(mat("bk", (.02, .03, .07), .7), (0, -.6, 40), (3, .05, 3), bev=0)
    return u


def s07(T):
    reset((.012, .018, .04)); A, t_, s_ = atm(); booth(1.5); th = thief(); rd = glow("det", (1, .03, .02), 1.3); F = empty(); w = .014
    for sx in (-1, 1):
        box(rd, (sx * .42, 0, 0), (w, .01, 1.95), parent=F, bev=0); box(rd, (0, 0, sx * .975), (.85, .01, w), parent=F, bev=0)
    tg = box(rd, (-.13, 0, 1.06), (.58, .008, .14), parent=F, bev=0); digits(glow("dtt", (1, 1, 1), 1.6), "SUSPICIOUS", (-.13, -.012, 1.06), .085, parent=F)
    def u(t):
        k = ss(t, .1, 1.5); x = mix(-1.0, .10, k); y = mix(-2.5, -1.05, k); s = math.sin(t * 7) * .16 * (t < 1.5); fr = ss(t, 3.0, 3.35)
        th.pose((x, y, 0), mix(pi * .8, pi, k) + .9 * fr, lh=(-.18, -.42, 1.10 + .03 * math.sin(t * 6)), rh=(.18, -.44, 1.15), lf=(-.11, -s, 0), rf=(.11, s, 0), look=(.5 * math.sin(t * 2.2) * (1 - fr), .15 - .75 * fr), lean=.08); th.face(brow=fr, wide=1.5 * fr)
        C = V((1.32, -3.05, 2.62)); cam(C, (-.05, -.85, .95), 50); on = t > 1.7 and (t > 2.4 or int(t * 9) % 2 == 0); show(F, on)
        d = (C - V((x, y, .93))).normalized(); F.location = V((x, y, .93)) + d * .55; F.rotation_euler = (0, 0, math.atan2(C.y - y, C.x - x) + pi / 2); s = 1 + .5 * (1 - ss(t, 1.7, 2.1)); F.scale = (s * .92,) * 3
    return u


def s08(T):
    reset((.012, .018, .04)); ph = phone([("MY CARD", .058, .011, (1, 1, 1))], (.02, .05, .14)); C = card(); C.parent = ph; C.location = (0, -.0085, .024); C.rotation_euler = (pi / 2, 0, 0); C.scale = (.72,) * 3
    btn = box(glow("btr", (1, .04, .03), 1.4), (0, -.008, -.035), (.056, .004, .020), parent=ph, bev=.004); t1 = digits(glow("bt", (1, 1, 1), 1.8), "BLOCK CARD", (0, -.0112, -.035), .0078, parent=ph)
    ok = box(glow("btg", (.02, .55, .12), 1.4), (0, -.0082, -.035), (.060, .0045, .022), parent=ph, bev=.004); t2 = digits(glow("bt"), "BLOCKED", (0, -.0115, -.035), .0095, parent=ph)
    Lk = empty((0, -.012, .024), parent=ph); r = mat("lkr", (.85, .05, .04), .35, emit=.5); box(r, (0, 0, -.004), (.020, .004, .016), parent=Lk, bev=.002); tube(steel_m(), [(.006 * math.cos(a * pi / 10), 0, .006 * math.sin(a * pi / 10) + .004) for a in range(11)], .0014, Lk)
    c = cust(0); box(mat("bk", (.02, .03, .07), .7), (0, .7, 0), (4, .05, 4), bev=0)
    area((-.35, -.5, .4), (0, 0, 0), 2.6, .25, (1, .85, .7)); area((.4, -.3, -.1), (0, 0, 0), 1.2, .2, BL)
    Y = -40; th = thief(); box(mat("bk"), (0, Y + 1.6, 1.4), (6, .1, 6), bev=0); area((-1.2, Y - 1.3, 2.2), (0, Y, 1.5), 40, .6, BL); area((1.2, Y + .5, 2.2), (0, Y, 1.5), 45, .5, OR); rl = area((0, Y - 1.0, 1.0), (0, Y, 1.55), 7, .3, (1, .2, .15))
    tap, cut = 2.15, 3.75
    def u(t):
        k = ss(t, .5, tap) - ss(t, tap + .12, tap + .7); on = t >= tap; btn.hide_render = t1.hide_render = on; ok.hide_render = t2.hide_render = not on; show(Lk, on); s = 1 + 1.2 * math.exp(-max(0, t - tap) * 9); Lk.scale = (s,) * 3
        tip = V((.0, -.012, -.040)); h = mv((.16, -.20, -.20), tip + V((.062, -.052, -.108)), k); base = V((.50, -.62, -1.35)); hand_type(c, base, pi + .25, (-.4, -.7, -.5), h, (0, .5, -.5), (-.42, .34, .84), rpole=(.9, .6, -.5))
        if t < cut: cam(V((-.10 + .025 * t, -.36, .03)) + V((0, 0, .004 * bump(t, tap, .2))), (.004, 0, -.004), 32)
        else:
            v = t - cut; z = [0, .45, .8][min(2, int(v / .28))]; th.pose((0, Y, 0), 0, lh=(-.16, -.20, 1.62), rh=(.16, -.20, 1.62), lhd=(.1, 0, 1), rhd=(-.1, 0, 1)); th.face(brow=1, wide=2, angry=-.9); cam(V((0, Y - 2.5 + z, 1.6 + .02 * z)) + shake(v, .01, 8), (0, Y, 1.55 + .05 * z), 34)
    return u


def s09(T):
    reset((.03, .05, .12)); box(mat("bdf", (.06, .08, .14), .25, coat=.4), (0, 0, -.41), (12, 12, .1), bev=0); box(mat("bdb", (.03, .05, .11), .7), (0, 3.2, 2), (12, .1, 9), bev=0)
    fr = mat("frm", (.80, .55, .18), .28, 1.); box(plast("bd", (.012, .018, .035), .25), (0, .6, 2.55), (2.5, .16, 2.0), bev=.06)
    for z in (1.53, 3.57): box(fr, (0, .56, z), (2.62, .24, .09), bev=.03)
    for x in (-1, 1): box(fr, (x * 1.27, .56, 2.55), (.09, .24, 2.1), bev=.03)
    box(fr, (0, .50, 2.40), (.02, .03, 1.55), bev=0); wt = glow("wt", (1, 1, 1), 1.6); digits(glow("ch", (1, .12, .06), 1.8), "CHOR", (-.62, .50, 3.30), .27); digits(glow("bn", (.1, 1, .35), 1.6), "TUM", (.62, .50, 3.30), .27)
    Z = text(glow("ch"), "0", (-.62, .48, 2.40), 1.25, depth=.03); F = [text(glow("bn"), str(i), (.62, .48, 2.52), 1.05, depth=.03) for i in range(6)]; tk = []
    for i in range(5):
        e = empty((.22 + i * .20, .48, 1.80)); box(glow("bn"), (-.028, 0, -.012), (.022, .02, .07), (0, -.75, 0), e); box(glow("bn"), (.016, 0, .008), (.022, .02, .125), (0, .60, 0), e); tk.append(e)
    c = [cust(0), cust(1)]; th = thief(); area((-2.4, -3.4, 3.4), (0, 0, 1.2), 210, 1.4, (1, .85, .62)); area((2.4, -3, 3), (0, 0, 1.4), 120, 1.2, BL); r = random.Random(4)
    cf = [(box(mat("cf%d" % (i % 5), [(.95, .65, .08), (.1, .75, .35), (.15, .4, .95), (.9, .15, .25), (.9, .9, .9)][i % 5], .5), (0, 0, 0), (.045, .004, .07), bev=0), r.uniform(-1.6, 1.6), r.uniform(-1.6, .3), r.random(), r.random() * 6) for i in range(80)]
    def u(t):
        n = 0 if t < 2.6 else min(5, 1 + int((t - 2.6) / .30)); win = ss(t, 3.9, 4.2)
        for i, o in enumerate(F): o.hide_render = i != n; o.scale = (1 + .3 * math.exp(-max(0, t - 2.6 - (n - 1) * .3) * 9),) * 3
        for i, e in enumerate(tk): show(e, i < n)
        for o, x, y, ph, k in cf: f = max(0, t - 3.9 - ph * .7) * .55; o.hide_render = f <= 0; o.location = (x + .12 * math.sin(t * 3 + k), y, 4.0 - f * 2.4); o.rotation_euler = (t * 5 + k, t * 3 + k, k)
        for i, p in enumerate(c):
            j = abs(math.sin(t * 7 + i)) * win; p.pose((.16 + i * .52, -.35 - .1 * i, .07 * j - .36), -.12, rh=mv((.27, -.06, .82), (.36, -.08, 1.85), win), lh=mv((-.27, -.06, .82), (-.36, -.08, 1.82) if i == 0 else (-.27, -.1, .95), win)); p.face(smile=1, open=.65 * win, brow=.5, blink=blink(t, i))
        th.pose((-.66, -.35, -.36), .15, hip=.82, lean=.18, look=(0, .30 + .1 * math.sin(t * 2)), lh=(-.2, -.22, .80), rh=(.2, -.22, .80)); th.face(angry=-1, brow=.3, blink=.2)
        cam((.0, -5.6 + .16 * t, 1.9), (0, 0, 1.98), 42)
    return u


def s10(T):
    reset((.012, .018, .04)); A, t_, s_ = atm(); booth(1.5); th = thief()
    box(mat("st", (.05, .055, .07), .5, noise_amt=.4, noise_scale=2, coat=.4), (0, -7, -.06), (30, 22, .1), bev=0); wl = mat("bwl", (.09, .10, .14), .8, bump_amt=.3, bump_scale=5)
    for x in (-1, 1): box(wl, (x * 4.7, .4, 3), (6.0, .4, 6.4), bev=0)
    box(wl, (0, .1, 4.7), (3.4, 1.0, 3.8), bev=0); sg = box(mat("sgn", (.02, .16, .45), .3, coat=.4), (0, -2.9, 3.15), (3.3, .16, .62), bev=.04); digits(glow("hdt", (.85, .93, 1), 2.4), "ATM", (0, -3.0, 3.15), .50)
    for x in (-1, 1): box(mat("bw"), (x * 1.6, -2.85, 1.4), (.12, .1, 2.8), bev=0)
    c = cust(0); area((-3, -7, 4.5), (0, -5, .8), 120, 1.2, BL); area((3.4, -4.5, 3.4), (1.2, -5.4, 1.2), 70, .8, OR)
    def u(t):
        k = ss(t, .2, 5.2); g = 1 - ss(t, 6.4, T)
        w = min(t, 3.2); s = math.sin(t * 6.5) * .17 * (t < 3.2); c.pose((mix(.05, 2.6, ss(t, .9, 3.4)), mix(-1.2, -4.4, ss(t, .2, 2.6)), 0), .45, lf=(-.11, -s, 0), rf=(.11, s, 0), lh=(-.27, -.06 + s, .85), rh=(.27, -.06 - s, .85)); c.face(smile=.8, blink=blink(t))
        th.pose((-.42, -5.6, 0), pi * .82 - 1.7 * ss(t, 5.3, 6.1), rh=(.06, -.20, 1.42), lh=(.10, -.26, 1.12), rhd=(-.1, .1, 1), look=(-.3 * math.sin(t * 1.3), .05)); th.face(angry=.8, blink=blink(t, 2), eye=(.3 * math.sin(t * 2), 0))
        cam((mix(.0, .35, k), mix(-2.3, -9.6, k), mix(1.5, 1.75, k)), (0, 0, mix(1.35, 1.55, k)), 46)
    return u

SHOTS = {f"{i:02d}": f for i, f in enumerate((s01, s02, s03, s04, s05, s06, s07, s08, s09, s10), 1)}
