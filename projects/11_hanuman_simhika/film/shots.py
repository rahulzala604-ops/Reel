"""All shots. python shots.py <shot> <start> <end> [step] [w h samples]  -> build/frames/<shot>/%04d.png"""
import sys, os; from kit import *; import kit
FPS = 24
LEN = dict(s1=5, s2=3.5, s3=5, s4=5, s5=5, s6=4.5, s7=4, s8=4, s9=3.5, s10=5.5)
ez = lambda a, b, t: float(ss(a, b, t))
STORM = dict(bottom=(.16, .045, .13), mid=(.045, .018, .11), top=(.006, .006, .03), cloud=(.075, .028, .095), dark=(.004, .004, .014))
DAWN = dict(bottom=(.95, .24, .035), mid=(.55, .12, .07), top=(.05, .055, .24), cloud=(.95, .30, .08), dark=(.2, .05, .10))

def haze(m, col, near, far, top=1):
    N, L = m.node_tree.nodes, m.node_tree.links; o = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; src = o.inputs[0].links[0].from_socket
    c = N.new('ShaderNodeCameraData'); r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = near; r.inputs[2].default_value = far; r.inputs[4].default_value = top
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); x = N.new('ShaderNodeMixShader')
    L.new(c.outputs['View Distance'], r.inputs[0]); L.new(r.outputs[0], x.inputs[0]); L.new(src, x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])

def ocean(col, hz, near=60, far=260, **k):
    o, m = sea(col, **k); haze(o.data.materials[0], hz, near, far)
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, -1.2)); bpy.context.object.data.materials.append(o.data.materials[0]); o0 = o.location.copy()
    def go(t, scroll=0): m.time = 2 + t * .9; o.location.y = o0.y + scroll % k.get('size', 60)
    return go
GOLD = (1, .5, .12)
def gm(es=9, c=(1, .30, .035)): return mat('spark', c, emit=c, es=es * .2)
def flicker(t, times): return sum(max(0, 1 - abs(t - a) * 7) + .6 * max(0, 1 - abs(t - a - .22) * 9) for a in times)

def s1(cam):
    mp, bg = sky(**STORM, cover=.55); sea_ = ocean((.006, .014, .04), (.08, .028, .085), wave=2.2)
    h = Hanuman('fly', 1.5, head_pitch=-1.0); h.root.location = (0, 0, 7); h.gada.rotation_euler = (2.7, 0, .15)
    light('AREA', (3, -5, 9), (0, 0, 7), (1, .8, .6), 260, 3); light('AREA', (-3, 4, 9), (0, 0, 7), GOLD, 500, 2); light('POINT', (0, -.5, 5.2), (0, 0, 0), GOLD, 160, .5)
    lt = light('SUN', (0, 60, 50), (0, 0, 0), (.6, .65, 1), .5, .1); sp = Sparks(170, gm(), .022); r = np.random.default_rng(1); q = r.uniform(-1, 1, (170, 3)); v = r.uniform(.5, 1, 170)
    def f(t):
        u = ez(-.4, 3.3, t); sea_(t, t * 26); mp.inputs['Location'].default_value = (0, t * .03, 0); lt.data.energy = .5 + 9 * flicker(t, (1.0, 3.6)); bg.inputs[1].default_value = 1 + 1.6 * flicker(t, (1.0, 3.6))
        h.root.rotation_euler = (1.3 + .05 * math.sin(t * 2), .12 * math.sin(t * 1.4), .1 * math.sin(t)); h.root.location.z = 7 + .15 * math.sin(t * 2.2); h.tick(t)
        p = q * (.9, 0, .8) + (0, 0, 7); p[:, 1] = -1 + ((q[:, 1] * 7 + v * t * 11) % 12); p[:, 0] *= 1 + p[:, 1] * .12; sp.put(p, 1)
        pos = Vector((mix(3, 2.5, u), mix(-34, -5.4, u), mix(1.6, 6.5, u))); look(cam, pos, (0, 0, mix(10, 7.0, u)), mix(24, 40, u), .06 * math.sin(t))
    return f

def s2(cam):
    mp, bg = sky(**STORM, cover=.55); h = Hanuman('fly', .55, head_pitch=-1.15); h.root.location = (0, 0, 0); h.root.rotation_euler = (1.25, 0, 0)
    bpy.context.view_layer.update(); c = h.h.matrix_world @ Vector((0, -.5, 0)); h.gada.hide_render = True
    light('AREA', c + Vector((.9, -2, .9)), c, (1, .84, .68), 38, 1.2); rl = light('AREA', c + Vector((-1.6, .8, .6)), c, GOLD, 90, 1); light('AREA', c + Vector((1.6, .9, .3)), c, (.35, .3, 1), 80, 1)
    red = light('AREA', c + Vector((0, -1, -2)), c, (.1, 1, .7), 0, 1.5); sp = Sparks(70, gm(), .006); r = np.random.default_rng(1); q = r.uniform(-1, 1, (70, 3))
    def f(t):
        k = ez(1.7, 2.3, t); h.tick(t * 1.2); mp.inputs['Location'].default_value = (0, t * .05, 0); bl = max(0, 1 - abs(t - .95) * 9)
        h.expr(.15 + .75 * k + 0, (0, .16 * k)); red.data.energy = 26 * k
        for l, up, kk in h.lids:
            if up == 1: l.rotation_euler[0] += .75 * bl
        h.h.rotation_euler = (.03 * math.sin(t * 1.5) + .06 * k, .02 * math.sin(t), .05 * math.sin(t * .9))
        p = q * (.7, .6, .8) + np.array(c); p[:, 1] += .1; p[:, 0] = c.x + ((q[:, 0] + 1 + t * .9 * (1.2 + q[:, 2] * .3)) % 2 - 1) * .8; sp.put(p)
        z = ez(0, 3.5, t); look(cam, c + Vector((mix(.55, .16, z), mix(-2.1, -1.45, z), mix(-.05, .02, z))), c + Vector((0, 0, .05)), 62)
    return f

def s3(cam):
    sky(**STORM); sea_ = ocean((.012, .20, .23), (.004, .05, .07), 17, 48, wave=.55, rough=.3, size=40, rep=4, loc=(0, 0, -1.1))
    h = Hanuman('fly', 1.6, head_pitch=-1.0); h.gada.rotation_euler = (2.7, 0, .15)
    d = np.load(f'{MESH}/claw.npz'); cm = mat('claw', vcol=True, rough=.3, coat=.6, bump=.7, bscale=8, rim=(.05, .6, .5), rs=.7); cl = obj('claw', d['v'], d['f'], cm, d['c']); V = d['v'].copy(); cl.scale = (3.1,) * 3
    light('SUN', (9, 12, 9), (0, 0, 0), (.7, .9, 1), 3.2, .03); light('POINT', (0, 0, 9), (0, 0, 0), GOLD, 260, .5); light('AREA', (-9, 9, 6), (-1.7, 2, 1), (.1, 1, .75), 1800, 4)
    # dark painted shadow just above the water keeps the story readable on glossy waves
    sm = mat('shadow', (.0, .003, .004), 1); sh = []
    for n in ('body_fly', 'dhoti_fly', 'head'):
        o = load(n, sm); sh.append(o)
    foam = Sparks(420, mat('foam', (.7, .9, .9), .4, emit=(.5, .8, .8), es=.4), .085, 3); r = np.random.default_rng(5); an = r.uniform(0, 6.28, 420); sp_ = r.uniform(.5, 1.3, 420)
    def f(t):
        g = ez(2.2, 2.75, t); tt = min(t, 2.5) + .12 * max(0, t - 2.5); sea_(t, tt * 9); jerk = math.exp(-max(0, t - 2.6) * 3) * (t > 2.6)
        y = -.9 * jerk * math.sin((t - 2.6) * 16); h.root.location = (.0, y, 7.2 - .7 * ez(3, 5, t)); wig = ez(2.6, 2.9, t)
        h.root.rotation_euler = (1.35 + .1 * jerk + .16 * wig * math.sin(t * 9), .16 * wig * math.sin(t * 11), .12 * wig * math.sin(t * 7)); h.tick(t)
        M = Matrix.Translation((-1.75, y + .9, .25)) @ Matrix.Diagonal((1.9, 1.9, .02, 1)) @ Matrix.Rotation(h.root.rotation_euler.x, 4, 'X')
        for o in sh[:2]: o.matrix_world = M
        sh[2].matrix_world = M @ Matrix.Translation((0, -.05, .95)) @ Matrix.Scale(.215, 4)
        up = ez(1.5, 2.3, t); a = .25 + 1.15 * g; W = V.copy(); z = np.clip(V[:, 2] - .3, 0, 1.6); th = a * z * .8; y0, z0 = V[:, 1], V[:, 2] - .3
        W[:, 1] = np.where(z > 0, y0 * np.cos(th) - z0 * np.sin(th), V[:, 1]); W[:, 2] = np.where(z > 0, .3 + y0 * np.sin(th) + z0 * np.cos(th), V[:, 2]); setv(cl, W)
        cl.location = (-1.75, 3.6 - .3 * g, mix(-6.5, .9 - .5 * g, up)); cl.rotation_euler = (.35 + .35 * g, 0, .06 * math.sin(t * 6) * g)
        b = max(0, t - 1.7); R = 1.2 + b * 4.5 * sp_; P = np.c_[-1.75 + R * np.cos(an) * .8, 3.3 + R * np.sin(an) * .8, 5.5 * b * sp_ - 6 * b * b]; P[b == 0] if 0 else None
        if b <= 0: P[:, 2] = -5
        foam.put(P, 1); k = .12 * jerk; q = ez(0, 5, t); look(cam, (mix(4.0, 2.6, q) + k * math.sin(t * 60), mix(-7, -6.5, q), mix(16.5, 13.5, q) + k * math.cos(t * 53)), (-.9, 1.7, 1.6), 36)
    return f

def s4(cam):
    mp, bg = sky(**STORM, cover=.6); sea_ = ocean((.006, .02, .04), (.075, .026, .08), 70, 260, wave=2.4); d = Simhika(rs=.55, eye=1.6); d.root.scale = (9,) * 3
    h = Hanuman('fly', 2.2, head_pitch=-.3); h.gada.rotation_euler = (2.7, 0, .15)
    light('AREA', (18, 0, 34), (0, 24, 6), (.6, .7, 1), 26000, 14); light('AREA', (-20, 44, 18), (0, 28, 6), (.1, 1, .75), 42000, 12); light('POINT', (0, 14, 5), (0, 0, 0), GOLD, 1500, 1)
    lt = light('SUN', (-30, -40, 60), (0, 24, 0), (.65, .75, 1), .1, .1); w = mat('foam', (.6, .8, .85), .3, emit=(.3, .6, .6), es=.35); fo = Sparks(900, w, .17, 3); r = np.random.default_rng(5); q = r.uniform(0, 1, (900, 4))
    def f(t):
        u = ez(.3, 3.4, t); sea_(t, 0); fl = flicker(t, (.5, 2.4, 3.9)); lt.data.energy = .1 + 7 * fl; bg.inputs[1].default_value = 1 + 1.8 * fl; o = ez(2.7, 4.2, t); mp.inputs['Location'].default_value = (t * .02, 0, 0)
        d.root.location = (0, 28, mix(-20, 9.6, u)); d.root.rotation_euler = (mix(.5, .08, u) - .12 * o, .03 * math.sin(t * 2), .05 * math.sin(t * 1.3)); d.open(.1 + .85 * o + .03 * math.sin(t * 25) * o); d.tick(t * 1.6)
        a = q[:, 0] * 6.283; fall = (q[:, 1] + t * .75) % 1; top = d.root.location.z + 8 * q[:, 2]; R = 9.5 + 2.5 * q[:, 3]; P = np.c_[R * np.cos(a), 28 + R * .9 * np.sin(a), np.maximum(top * (1 - fall ** 2), -2)]; P[top < 0, 2] = -5; fo.put(P, 1)
        h.root.location = (-.2 + .1 * math.sin(t * 2), 0, 4.7 + .2 * math.sin(t * 2.4)); h.root.rotation_euler = (.35, .05 * math.sin(t * 2), math.pi + .25); h.tick(t)
        k = .1 * ez(.3, 1, t) * (1 + o) * (1 - ez(4.5, 5, t)); look(cam, (1.6 + k * math.sin(t * 43), mix(-7.5, -9, u), 5.2 + k * math.cos(t * 37)), (0, 26, mix(6, 8.8, u)), 24)
    return f

def s5(cam):
    mp, bg = sky(**STORM, cover=.6, sun=(0, .95, .35), suncol=(.34, .11, .035), sunp=0); sea_ = ocean((.006, .02, .04), (.12, .045, .10), 60, 230, wave=2.4)
    h = Hanuman('stand', 1.5, gada='R', wind=(.55, .7, .1)); h.expr(.75, (0, -.3)); d = Simhika(rs=.8, eye=1.6); d.root.scale = (4.2,) * 3; d.root.rotation_euler = (-.35, 0, math.pi)
    light('AREA', (22, -16, 26), (0, 14, 16), (1, .8, .6), 21000, 12); light('AREA', (-24, 40, 30), (0, 14, 16), GOLD, 90000, 12); light('AREA', (26, 34, 16), (0, 14, 16), (.35, .35, 1), 40000, 12)
    lt = light('SUN', (30, -30, 60), (0, 14, 0), (.7, .78, 1), .1, .1); sp = Sparks(420, gm(7), .12); q = np.random.default_rng(1).uniform(0, 1, (420, 3))
    def f(t):
        u = ez(.2, 3.6, t); k = mix(2.2, 12.5, u); sea_(t, 0); fl = flicker(t, (.9, 3.7)); lt.data.energy = .1 + 6 * fl; bg.inputs[1].default_value = 1 + 1.5 * fl; mp.inputs['Location'].default_value = (t * .03, 0, 0)
        h.root.scale = (k,) * 3; h.root.location = (0, 16, mix(4, 9.5, u)); h.root.rotation_euler = (.0, 0, .12 * math.sin(t * .6)); h.gada.rotation_euler = (.15, -.35 + .06 * math.sin(t), 0); h.tick(t * .75); h.h.rotation_euler = (.22 * u, 0, 0)
        d.root.location = (3.6, -7, mix(-1.2, -2.2, u)); d.tick(t); d.open(.4)
        a = q[:, 0] * 6.283 + t * .8; z = (q[:, 1] + t * .25) % 1; R = (.5 + .35 * q[:, 2]) * k; sp.put(np.c_[R * np.cos(a), 16 + R * np.sin(a), z * k * 2.0], 1)
        look(cam, (mix(-1.5, -4, u), mix(-19, -23, u), 2.6), (0, 16, mix(5, 13.5, u)), 23, .02 * math.sin(t))
    return f

def s6(cam):
    mp, bg = sky(**STORM, cover=.6); sea_ = ocean((.006, .02, .04), (.075, .026, .08), 70, 260, wave=2); d = Simhika(rs=.6, eye=1.6); d.root.scale = (9,) * 3; d.root.location = (0, 8, 8)
    h = Hanuman('fly', 2.6, head_pitch=-1.0); h.gada.rotation_euler = (2.7, 0, .15)
    light('AREA', (14, -18, 22), (0, 0, 5), (.6, .7, 1), 16000, 10); light('AREA', (-16, 18, 20), (0, 0, 6), (.1, 1, .75), 36000, 12); pl = light('POINT', (0, 0, 0), (0, 0, 0), GOLD, 500, .3)
    sp = Sparks(240, gm(), .028); r = np.random.default_rng(1); q = r.normal(0, 1, (240, 3)); v = r.uniform(0, 1, 240)
    def f(t):
        u = ez(.2, 3.2, t); y = mix(-24, 5, u ** 1.15); z = mix(9.5, 5.6, ez(0, 2.6, t)); k = mix(1.3, .5, u); sea_(t, 0); d.tick(t * 1.5); c = ez(3.25, 3.75, t)
        d.open(1.05 * ez(-.5, .8, t) * (1 - .93 * c) + .02 * math.sin(t * 25)); d.root.rotation_euler = (-.12 + .1 * c, .02 * math.sin(t * 2), 0)
        h.root.scale = (k,) * 3; h.root.location = (.5 * math.sin(t * 1.6) * (1 - u), y, z); h.root.rotation_euler = (1.45, .3 * math.sin(t * 3), math.pi); h.tick(t * 1.3); pl.location = (h.root.location.x, y - .4 * k, z + .9 * k)
        age = v * 1.1; ub = ss(.2, 3.2, t - age); P = np.c_[.5 * np.sin((t - age) * 1.6) * (1 - ub), mix(-24, 5, ub ** 1.15) - 1.2 * k, mix(9.5, 5.6, ss(0, 2.6, t - age))] + q * (.06 + .22 * age[:, None]); P[P[:, 1] > y] = (0, 0, -9); sp.put(P, .4 + .6 * (1 - u))
        w = ez(0, 3.4, t); s = .09 * c * (1 - ez(3.8, 4.4, t)); look(cam, (1.3 * (1 - w) + s * math.sin(t * 50), mix(-31, -10.5, w), mix(10.2, 6.4, w) + s * math.cos(t * 47)), (0, mix(4, 6, w), mix(8, 6.6, w)), 26)
    return f

def s7(cam):
    mp, bg = sky(**STORM, cover=.6); sea_ = ocean((.006, .02, .04), (.075, .026, .08), 70, 260, wave=2); d = Simhika(rs=.5, eye=1.6); d.root.scale = (9,) * 3
    m = d.skin; N, L = m.node_tree.nodes, m.node_tree.links; o = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; src = o.inputs[0].links[0].from_socket
    co = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3; mx = N.new('ShaderNodeVectorMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = (.35,) * 3
    L.new(co.outputs['Object'], no.inputs['Vector']); L.new(no.outputs['Color'], mx.inputs[0]); L.new(co.outputs['Object'], mx.inputs[2]); vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 2.6; L.new(mx.outputs[0], vo.inputs['Vector'])
    ma = N.new('ShaderNodeMapRange'); ma.inputs[3].default_value = 1; ma.inputs[4].default_value = 0; L.new(vo.outputs[0], ma.inputs[0]); ln = N.new('ShaderNodeVectorMath'); ln.operation = 'DISTANCE'; ln.inputs[1].default_value = (0, -.9, -.2); L.new(co.outputs['Object'], ln.inputs[0])
    gt = N.new('ShaderNodeMapRange'); gt.inputs[3].default_value = 1; gt.inputs[4].default_value = 0; L.new(ln.outputs['Value'], gt.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(ma.outputs[0], mu.inputs[0]); L.new(gt.outputs[0], mu.inputs[1])
    em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .27, .03, 1); x = N.new('ShaderNodeMixShader'); L.new(mu.outputs[0], x.inputs[0]); L.new(src, x.inputs[1]); L.new(em.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])
    light('AREA', (14, -18, 22), (0, 0, 5), (.6, .7, 1), 12000, 10); light('AREA', (-16, 18, 20), (0, 0, 6), (.1, 1, .75), 36000, 12); pl = light('POINT', (0, -6, 4.5), (0, 0, 0), GOLD, 0, 1)
    sp = Sparks(700, gm(10), .11); r = np.random.default_rng(1); q = r.normal(0, 1, (700, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; v = r.uniform(0, 1, 700); st = r.uniform(1.2, 3.6, 700)
    def f(t):
        g = ez(.5, 3.5, t); sea_(t, 0); d.tick(t * 2.4); sh = g * .05; d.root.location = (sh * 3 * math.sin(t * 41), 8 + sh * 2 * math.cos(t * 37), 8); d.root.rotation_euler = (-.05 - .3 * ez(1.6, 3.6, t) + sh * math.sin(t * 31), .1 * math.sin(t * 5) * g, .12 * math.sin(t * 3.7) * g)
        ma.inputs[1].default_value = 0; ma.inputs[2].default_value = .02 + .07 * g ** 2 + .3 * ez(3.3, 4, t); gt.inputs[1].default_value = 2.9 * g; gt.inputs[2].default_value = 2.9 * g + .25; em.inputs[1].default_value = 2.2 + 5 * g ** 2 + 30 * ez(3.4, 4, t)
        d.open(.05 + .9 * ez(1.9, 3.2, t)); pl.data.energy = 5000 * g ** 2; a = np.maximum(t - st, 0); P = np.array([0, 5, 7.5]) + q * (7.5 + a[:, None] * 13); P[:, 2] -= 3 * a ** 2; P[t < st] = (0, 0, -40); sp.put(P, 1)
        z = ez(0, 4, t); look(cam, (mix(4, 1.5, z), mix(-22, -25, z), 6.5), (0, 8, 8.2), 25)
    return f

def s8(cam):
    mp, bg = sky((.8, .3, .12), (.35, .13, .22), (.05, .04, .16), (.5, .2, .17), (.09, .04, .11), cover=.5, strength=.55); sea_ = ocean((.01, .035, .06), (.16, .055, .06), 50, 220, wave=2)
    h = Hanuman('fly', .8, head_pitch=-.25); h.expr(.3); h.gada.rotation_euler = (2.7, 0, .15); light('AREA', (3, -6, 9), (0, 0, 7), (1, .85, .7), 420, 3); a1 = light('AREA', (-3, 4, 7), (0, 0, 6), GOLD, 900, 2); pl = light('POINT', (0, 0, 1), (0, 0, 0), GOLD, 1100, .6)
    n = 1500; r = np.random.default_rng(2); an = r.uniform(0, 6.283, n); vz = r.uniform(4, 17, n); vr = r.uniform(.2, 3.2, n) * (1.2 - vz / 20); t0 = r.uniform(0, .9, n) ** 1.5; w = Sparks(900, mat('drop', (.8, .7, .55), .05, emit=(1, .45, .12), es=.5), .03, 1); g = Sparks(600, gm(9), .022, 2)
    def f(t):
        s = min(t, .9) + .45 * max(0, t - .9); up = 1 - math.exp(-s * 2.3); z = mix(-3, 8.2, up) + .25 * t; sea_(t * .6, 0); h.root.location = (0, 0, z); h.root.rotation_euler = (.12, 0, mix(1.5, .25, ez(0, 2.4, t))); h.tick(s * 1.6)
        a = np.maximum(s * 1.25 - t0, 0); P = np.c_[(.25 + vr * a) * np.cos(an), (.25 + vr * a) * np.sin(an), vz * a * 1.15 - 4.6 * a * a - .6]; P[a == 0] = (0, 0, -9); w.put(P[:900]); g.put(P[900:] * (1.15, 1.15, 1.1)); pl.location.z = z - 1.5
        for l in (a1,): l.location.z = z + 1
        look(cam, (1.4, -8.5, mix(2.2, 6.6, ez(0, 2.5, t))), (0, 0, mix(2.2, 8.3, ez(0, 1.3, t)) + .12 * t), 46)
    return f

def lanka(at, k):
    g = mat('lgold', (1, .55, .14), .3, .8, emit=(1, .42, .1), es=.35); rk = mat('rock', (.10, .05, .06), .9, bump=.8, bscale=2); haze(g, (.9, .3, .07), 60, 420, .35); haze(rk, (.6, .16, .06), 40, 330, .55); r = np.random.default_rng(8); root = bpy.data.objects.new('lanka', None); S_ = bpy.context.scene; S_.collection.objects.link(root)
    tower = [(1, 0), (1, 3), (1.15, 3.05), (1.15, 3.3), (.8, 3.35), (.8, 5), (.95, 5.05), (.95, 5.25), (.75, 5.3), (.95, 5.8), (.85, 6.4), (.45, 6.95), (.12, 7.3), (.1, 7.7), (.16, 7.8), (.01, 8.6)]
    for i in range(46):
        x = r.normal(0, 9); s = r.uniform(.5, .95) * (1.7 * math.exp(-(x / 7) ** 2) + .45); V, F = lathe(tower, 20); o = obj('t', V * (s, s, s * 1.25), F, g, parent=root); o.location = (x, r.uniform(-4, 5), 2.1 * math.exp(-(x / 10) ** 2) - .4)
    ico(1, (0, 0, -3), rk, root, (24, 11, 5.2), 5); root.location = at; root.scale = (k,) * 3

def s9(cam):
    sky(**DAWN, cover=.42, scale=2.6); sea_ = ocean((.03, .06, .11), (.8, .22, .06), 40, 200, wave=1.2)
    h = Hanuman('namaste', .75, gada=None, wind=(.35, .75, .1)); h.root.location = (0, 0, 8); light('AREA', (2.5, -5, 9.6), (0, 0, 8.3), (1, .74, .5), 330, 3); light('AREA', (-3, 3, 10), (0, 0, 8), (1, .5, .16), 520, 2); light('AREA', (3, 3, 8), (0, 0, 8), (.6, .5, 1), 150, 2)
    sp = Sparks(110, gm(6), .014); q = np.random.default_rng(1).uniform(-1, 1, (110, 3))
    def f(t):
        sea_(t, t * 5); k = ez(.9, 1.9, t); h.expr(.1 + .2 * k); h.tick(t * .7)
        for l, up, kk in h.lids:
            if up == 1: l.rotation_euler[0] += .62 * k
        h.h.rotation_euler = (.2 * k, 0, 0); h.root.rotation_euler = (.12, .03 * math.sin(t), .1); h.root.location.z = 8 + .07 * math.sin(t * 1.8)
        p = q * (1.3, 1, 1.6) + (0, .2, 8.4); p[:, 2] = 7 + ((q[:, 2] + 1) * 1.5 + t * .3) % 3; sp.put(p); z = ez(0, 3.5, t); look(cam, (mix(.9, .3, z), mix(-3.0, -4.1, z), mix(8.6, 8.35, z)), (0, 0, mix(8.72, 8.45, z)), 48)
    return f

def s10(cam):
    sky(**DAWN, cover=.4, scale=2.6, sun=(.0, 1, .085), suncol=(.9, .32, .06), sunp=.9); sea_ = ocean((.03, .06, .11), (.85, .24, .06), 60, 420, wave=1.3); lanka((0, 170, 0), 2.1)
    h = Hanuman('namaste', 1.6, gada=None); light('SUN', (0, 100, 14), (0, 0, 0), (1, .6, .25), 5, .05); light('AREA', (4, -8, 14), (0, 0, 9), (1, .7, .6), 350, 4)
    sp = Sparks(200, gm(8), .02); r = np.random.default_rng(1); q = r.normal(0, 1, (200, 3)); v = r.uniform(0, 1, 200)
    def f(t):
        sea_(t, -t * 9); y = mix(-1.5, 13, ez(-1.5, 6.5, t)); h.root.location = (.7 - .5 * ez(0, 5, t), y, 9 + .15 * math.sin(t * 1.7)); h.root.rotation_euler = (.55, .06 * math.sin(t * 1.3), math.pi + .12); h.tick(t)
        a = v * 2; p = np.c_[h.root.location.x + 0 * a, y - 1.2 - a * 3, 8.7 - .3 * a] + q * (.08 + .16 * a[:, None]); sp.put(p); z = ez(0, 5.5, t); look(cam, (mix(-1.0, -.4, z), -9.5, mix(8.6, 10.2, z)), (0, 60, mix(12, 14.5, z)), 34)
    return f

if __name__ == '__main__':
    a = sys.argv; n, f0, f1 = a[1], int(a[2]), int(a[3]); st = int(a[4]) if len(a) > 4 else 1; w, h, sm = map(int, a[5:8]) if len(a) > 7 else (540, 960, 7); d = a[8] if len(a) > 8 else 'frames'
    out = f'{HERE}/../build/{d}/{n}'; os.makedirs(out, exist_ok=True); sc, cam = reset(w, h, sm); fn = globals()[n](cam)
    for i in range(f0, min(f1, int(LEN[n] * FPS)), st):
        p = f'{out}/{i:04d}.png'
        if os.path.exists(p): continue
        fn(i / FPS); fn(i / FPS); sc.cycles.seed = i; sc.render.filepath = p[:-4] + '.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p[:-4] + '.tmp.png', p); print('FR', n, i, flush=True)
