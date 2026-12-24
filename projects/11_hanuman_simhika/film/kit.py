"""Blender building blocks: materials, Hanuman ji, Simhika, sky, sea, particles."""
import bpy, os, math, warnings
import numpy as np
from mathutils import Vector, Matrix, Euler
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); MESH = os.path.join(HERE, '..', 'build', 'mesh')
S = None
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mix = lambda a, b, t: a + (b - a) * t

def reset(w=540, h=960, samples=8):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
    S.render.engine = 'CYCLES'; c = S.cycles
    c.samples = samples; c.use_denoising = True; c.denoising_quality = 'FAST'; c.max_bounces = 4
    c.diffuse_bounces = 1; c.glossy_bounces = 2; c.sample_clamp_indirect = 4; c.use_adaptive_sampling = True
    S.render.use_persistent_data = True; S.render.threads_mode = 'FIXED' if os.environ.get('NT') else 'AUTO'; S.render.threads = int(os.environ.get('NT', 4)); S.render.resolution_x = w; S.render.resolution_y = h
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - High Contrast'
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); S.collection.objects.link(cam); S.camera = cam
    cam.data.clip_end = 5000
    return S, cam

def look(cam, pos, at, lens=35, roll=0):
    cam.location = pos; q = (Vector(at) - Vector(pos)).to_track_quat('-Z', 'Y')
    cam.rotation_euler = (q.to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler(); cam.data.lens = lens

def mat(name, col=None, rough=.5, metal=0, emit=None, es=0, rim=None, rs=0, sss=0, bump=0, bscale=30, coat=0, vcol=False, mottled=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    b = [n for n in N if n.type == 'BSDF_PRINCIPLED'][0]; I = b.inputs
    I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    if col: I['Base Color'].default_value = (*col, 1)
    if vcol:
        a = N.new('ShaderNodeAttribute'); a.attribute_name = 'col'; L.new(a.outputs['Color'], I['Base Color'])
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.08, .03, .015); I['Subsurface Scale'].default_value = .5
    if coat: I['Coat Weight'].default_value = coat
    if bump:
        t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bscale; t.inputs['Detail'].default_value = 5
        c = N.new('ShaderNodeTexCoord'); L.new(c.outputs['Object'], t.inputs['Vector'])
        u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .02
        L.new(t.outputs[0], u.inputs['Height']); L.new(u.outputs[0], I['Normal'])
    if emit: I['Emission Color'].default_value = (*emit, 1); I['Emission Strength'].default_value = es
    if rim:
        f = N.new('ShaderNodeLayerWeight'); f.inputs['Blend'].default_value = .35
        p = N.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 2.2; L.new(f.outputs['Facing'], p.inputs[0])
        k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.name = 'rim'; k.inputs[1].default_value = rs; L.new(p.outputs[0], k.inputs[0])
        I['Emission Color'].default_value = (*rim, 1); L.new(k.outputs[0], I['Emission Strength'])
    return m

def obj(name, v, f, m=None, col=None, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); f = np.asarray(f)
    me.from_pydata(np.asarray(v).tolist() if len(v) < 5 else np.asarray(v), [], f.tolist())
    if smooth: me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    if col is not None:
        a = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[col, np.ones(len(col))].astype('f4').ravel())
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    if m: me.materials.append(m)
    if parent: o.parent = parent
    return o

def load(name, m, parent=None):
    d = np.load(f'{MESH}/{name}.npz'); return obj(name, d['v'], d['f'], m, d['c'], parent)

def setv(o, v):
    o.data.vertices.foreach_set('co', np.asarray(v, 'f4').ravel()); o.data.update()

def tubes(P, R, sides=7):
    """P (n,k,3) centre lines, R (n,k) radii -> verts, faces."""
    P = np.asarray(P, float); n, k, _ = P.shape; T = np.gradient(P, axis=1); T /= np.linalg.norm(T, axis=-1, keepdims=True) + 1e-9
    U = np.cross(T, np.array([.31, .17, .93])); U /= np.linalg.norm(U, axis=-1, keepdims=True) + 1e-9; W = np.cross(T, U)
    a = np.linspace(0, 2 * np.pi, sides, endpoint=False)
    V = P[:, :, None] + (np.cos(a)[:, None] * U[:, :, None] + np.sin(a)[:, None] * W[:, :, None]) * np.asarray(R)[:, :, None, None]
    i = np.arange(n * k * sides).reshape(n, k, sides); j = np.roll(i, -1, 2)
    F = np.stack([i[:, :-1], j[:, :-1], j[:, 1:], i[:, 1:]], -1).reshape(-1, 4)
    return V.reshape(-1, 3), F

def lathe(prof, seg=48, mod=None):
    a = np.linspace(0, 2 * np.pi, seg, endpoint=False); pr = np.array(prof, float)
    r = pr[:, 0][:, None] * np.ones(seg); z = pr[:, 1][:, None] * np.ones(seg)
    if mod: r, z = mod(a, r, z)
    V = np.stack([r * np.cos(a), r * np.sin(a), z], -1).reshape(-1, 3)
    i = np.arange(len(pr) * seg).reshape(len(pr), seg); j = np.roll(i, -1, 1)
    return V, np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)

def ico(r, loc, m, parent=None, scale=(1, 1, 1), sub=3):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc); o = bpy.context.object
    o.scale = scale; o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool)); o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def ring(R, r, loc, m, parent, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=40, minor_segments=10, location=loc, rotation=rot); o = bpy.context.object
    o.scale = scale; o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool)); o.data.materials.append(m); o.parent = parent; return o

class Hanuman:
    def __init__(s, pose, glow=1.2, gada='L', head_pitch=0, wind=(0, .9, .1)):
        rng = np.random.default_rng(4); GL = (1, .5, .12); s.pose = pose; s.wind = np.array(wind, float)
        s.root = bpy.data.objects.new('hanuman', None); S.collection.objects.link(s.root)
        s.neck = bpy.data.objects.new('neck', None); S.collection.objects.link(s.neck); s.neck.parent = s.root
        s.neck.location = (0, -.01, .75); s.neck.rotation_euler = (head_pitch, 0, 0)
        s.h = bpy.data.objects.new('hd', None); S.collection.objects.link(s.h); s.h.parent = s.neck; s.h.location = (0, -.04, .2); s.h.scale = (.215,) * 3
        fur = mat('fur', rough=.62, vcol=True, sss=.12, bump=.35, bscale=60, rim=GL, rs=glow)
        skin = mat('skin', rough=.45, vcol=True, sss=.25, bump=.06, bscale=9, rim=GL, rs=glow * .7)
        gold = mat('gold', (1, .56, .12), .22, 1, emit=(1, .45, .08), es=.12)
        cloth = mat('cloth', vcol=True, rough=.6, rim=(1, .45, .1), rs=glow, sss=.1)
        s.cloth2 = mat('scarf', (.75, .05, .02), .55, rim=(1, .4, .1), rs=glow * .8)
        hair = mat('hair', (.05, .018, .008), .38, rim=GL, rs=glow * .9)
        ruff = mat('ruff', (.50, .22, .06), .6, rim=GL, rs=glow)
        s.mats = dict(fur=fur, skin=skin, cloth=cloth, hair=hair, ruff=ruff, scarf=s.cloth2); s.glow0 = glow
        load('body_' + pose, fur, s.root); load('dhoti_' + pose, cloth, s.root); load('head', skin, s.h)
        # eyes
        white = mat('white', (.62, .56, .48), .15, coat=1); iris = mat('iris', (.55, .2, .02), .2, emit=(1, .42, .05), es=.5, coat=1); pup = mat('pup', (.004, .003, .002), .08, coat=1)
        glint = mat('glint', (1, 1, 1), emit=(1, .95, .85), es=5); line = mat('liner', (.02, .008, .005), .5)
        s.eyes, s.lids = [], []
        for k in (-1, 1):
            e = bpy.data.objects.new('eye', None); S.collection.objects.link(e); e.parent = s.h; e.location = (k * .33, -.68, .05)
            ico(.215, (0, 0, 0), white, e, sub=4); ico(.15, (0, -.085, 0), iris, e, sub=4); ico(.085, (0, -.158, 0), pup, e, sub=4); ico(.017, (-.045, -.232, .05), glint, e, sub=2)
            s.eyes.append(e)
            a = np.linspace(0, np.pi, 9); prof = [(.236 * np.sin(t), .236 * np.cos(t)) for t in np.linspace(.001, np.pi / 2, 10)] + [(.222 * np.sin(t), .222 * np.cos(t)) for t in np.linspace(np.pi / 2, .3, 5)]
            V, F = lathe(prof, 32); C = np.tile((.62, .28, .13), (len(V), 1))
            for up in (1, -1):
                l = obj('lid', V * (1, 1, up), F, skin, C, s.h); l.location = e.location
                if up == 1:
                    t = np.linspace(np.pi * 1.0, np.pi * 2, 24); q = obj('lash', *tubes([np.c_[.238 * np.cos(t), .238 * np.sin(t), np.zeros(24)]], [.004 + .014 * np.sin(np.linspace(0, np.pi, 24))]), line); q.parent = l
                s.lids.append((l, up, k))
        # brows, tilak
        t = np.linspace(0, 1, 9)
        B = [np.c_[k * (.12 + .52 * t), -.99 + .5 * t ** 2.2 + .02, .30 + .13 * np.sin(t * 2.4) - .05 * t] for k in (-1, 1)]
        s.brow = obj('brow', *tubes(B, [.05 * np.sin(np.pi * (.15 + .8 * t)) ** .8] * 2), hair, parent=s.h)
        til = mat('tilak', (1, .22, .02), .6, emit=(1, .2, .02), es=.5)
        T = [np.c_[x + c * np.array([0, .03, .05, .05, .05]), [-.93, -.93, -.90, -.85, -.77], np.linspace(.36, .74, 5)] for x, c in ((0, -1.6), (0, 1.6))]
        obj('tilak', *tubes(T, [[.02] * 5] * 2), til, parent=s.h); ico(.04, (0, -.925, .47), mat('bindi', (.8, .02, .01), emit=(.8, .02, .01), es=.5), s.h, (1, .5, 1.5))
        # crown
        def pts(a, r, z):
            u = ss(.55, 1.0, z); peak = np.abs(np.cos(a * 4)) ** 1.5; front = .5 + .5 * np.cos(a + np.pi / 2)
            return r, z + u * (peak * .22 + front ** 6 * .5)
        cr = obj('crown', *lathe([(.80, .50), (.86, .52), (.86, .64), (.82, .66), (.83, .84), (.87, 1.0), (.84, 1.0), (.79, .84), (.78, .5)], 96, pts), gold, parent=s.h); cr.location = (0, .1, 0)
        dome = obj('dome', *lathe([(.78, .66), (.74, .95), (.55, 1.25), (.3, 1.42), (.16, 1.5), (.2, 1.58), (.12, 1.7), (.02, 1.88)], 48), gold, parent=s.h); dome.location = (0, .1, 0)
        ruby = mat('ruby', (.7, .01, .02), .08, coat=1, emit=(1, .02, .03), es=.6)
        for i in range(9):
            a = -np.pi / 2 + (i - 4) * .36; ico(.05 if i != 4 else .09, (.865 * np.cos(a), .1 + .865 * np.sin(a), .58 if i != 4 else .84), ruby, s.h, sub=2)
        for k in (-1, 1): ring(.13, .03, (k * .98, .04, -.42), gold, s.h, (0, np.pi / 2, 0)); ico(.06, (k * .98, .04, -.6), gold, s.h)
        # hair locks (animated) and face ruff
        n = 170; a = rng.uniform(-.2, np.pi + .2, n); z = rng.uniform(-.7, .5, n)
        s.hr = np.c_[.82 * np.cos(a), .12 + .84 * np.sin(a), z]; s.hs = rng.uniform(0, 6, n); s.hl = rng.uniform(1.0, 1.9, n)
        s.hairo = obj('hair', *tubes(s.hairp(0), s.hrad()), hair, parent=s.h)
        P, R = [], []; u = np.linspace(0, 1, 6)
        for lay in range(3):
            for i in range(46):
                a = np.pi * (-.13 + 1.26 * i / 45) + rng.normal(0, .03); c, d = np.cos(a), -np.sin(a)
                b = np.array([(.74 + .05 * lay) * c, -.42 + .16 * lay, -.05 + (.72 + .04 * lay) * d]); L = rng.uniform(.2, .34) + .05 * lay
                v = np.array([.75 * c, .55 + .2 * lay, .65 * d - .18]); P.append(b + L * (v * u[:, None] + np.array([0, 0, -.35]) * u[:, None] ** 2)); R.append(.05 * (1 - u ** 1.4) + .002)
        obj('ruff', *tubes(P, R, 6), ruff, parent=s.h)
        # ornaments
        ring(.15, .016, (0, -.015, .665), gold, s.root, (.35, 0, 0), (1, .95, 1)); pearl = mat('pearl', (.9, .3, .03), .5)
        t = np.linspace(0, 2 * np.pi, 44, endpoint=False)
        for q in t:
            y = np.sin(q); ico(.017, (.15 * np.cos(q), -.045 - .115 * (.5 - .5 * y) ** .5 * 1.0 if y < .6 else .05, .50 + .19 * y), pearl, s.root, sub=1)
        ico(.034, (0, -.17, .315), gold, s.root, (1, .5, 1))
        ring(.165, .02, (0, .01, .095), gold, s.root, scale=(1, .8, 1.3)); ico(.04, (0, -.135, .095), ruby, s.root, (1, .5, 1))
        from sculpt import POSES
        arms, legs = POSES[pose]
        for k, (el, wr, *_ ) in arms.items():
            sh = Vector((-.255 if k == 'R' else .255, .01, .565)); el, wr = Vector(el), Vector(wr)
            for p, q, t, r in ((sh, el, .6, .092), (el, wr, .88, .052)):
                o = ring(r, .013, p.lerp(q, t), gold, s.root); o.rotation_euler = (q - p).to_track_quat('Z', 'X').to_euler(); o.scale = (1, 1, 2)
        for k, (kn, an) in legs.items():
            kn, an = Vector(kn), Vector(an); o = ring(.052, .012, kn.lerp(an, .93), gold, s.root); o.rotation_euler = (an - kn).to_track_quat('Z', 'X').to_euler()
        # gada
        s.gada = bpy.data.objects.new('gada', None); S.collection.objects.link(s.gada); s.gada.parent = s.root
        gp = [(.001, -.42), (.035, -.4), (.02, -.36), (.018, .3), (.045, .33), (.03, .36), (.09, .4), (.145, .48), (.155, .56), (.135, .65), (.07, .72), (.03, .74), (.04, .77), (.001, .84)]
        o = obj('gada', *lathe(gp, 64, lambda a, r, z: (r * (1 + .07 * np.abs(np.cos(a * 5)) * (z > .38)), z)), gold, parent=s.gada)
        if gada:
            el, wr, hd, _ = arms[gada]; s.gada.location = Vector(wr) + Vector(hd).normalized() * .09 + Vector((0, -.02, 0))
        else: o.hide_render = True
        # tail and scarf (animated)
        s.tail = obj('tail', *tubes(s.tailp(0), s.tr()), fur, np.tile((.42, .17, .045), (40 * 9, 1)), s.root) if 0 else None
        V, F = tubes(s.tailp(0), s.tr(), 9); s.tail = obj('tail', V, F, fur, np.tile((.42, .17, .045), (len(V), 1)), s.root)
        V, F = s.scarfp(0); s.scarf = obj('scarf', V, F, s.cloth2, parent=s.root); so = s.scarf.modifiers.new('s', 'SOLIDIFY'); so.thickness = .006
        s.expr(0)
    def hrad(s): u = np.linspace(0, 1, 9); return [0.13 * (np.sin(np.pi * (.25 + .75 * u))) + .003] * len(s.hr)
    def hairp(s, t):
        u = np.linspace(0, 1, 9)[None, :, None]; b = s.hr[:, None]; ph = s.hs[:, None, None]; L = s.hl[:, None, None]
        out = b * np.array([1, 1, .3]) * .35; w = s.wind
        wave = np.concatenate([np.sin(u * 5 + ph - t * 7), 0 * u + 0 * ph, np.cos(u * 4.5 + ph * 1.7 - t * 6)], -1) * .13 * u
        return b + L * (out * u + w * u ** 1.3 + np.array([0, 0, -.8]) * u ** 1.4) + wave * L
    def tr(s): u = np.linspace(0, 1, 40); return [np.where(u > .86, .05 + .022 * np.sin((u - .86) / .14 * np.pi), .032 + .012 * (1 - u)) * np.clip((1 - u) * 40, .1, 1)]
    def tailp(s, t):
        u = np.linspace(0, 1, 40); q = t * 3
        if s.pose == 'fly': x, y, z = .28 * np.sin(u * 5 - q) * u, .1 + .55 * np.sin(u * 2.2), -.02 - 1.05 * u + .22 * u * np.sin(u * 6 - q)
        elif s.pose == 'stand': x, y, z = .55 * np.sin(u * 3.6) + .08 * np.sin(u * 5 - q) * u, .1 + .35 * np.sin(u * 2.4), -.05 - .25 * np.sin(u * 2.6) + 1.5 * u ** 2 + .05 * np.sin(u * 6 - q) * u
        else: x, y, z = .4 * np.sin(u * 4.4) + .08 * np.sin(u * 5 - q) * u, .1 + .5 * np.sin(u * 2.4), -.05 - .3 * np.sin(u * 2.8) + 1.0 * u ** 2
        return [np.c_[x, y, z]]
    def scarfp(s, t):
        n, m = 50, 7; V = []
        for k in (-1, 1):
            u = np.linspace(0, 1, n)[:, None]; v = np.linspace(-1, 1, m)[None]
            w = s.wind / np.linalg.norm(s.wind); L = 1.25
            fly = s.pose == 'fly'; d = np.array([0, .45, -.9]) if fly else np.array([k * .25, .75, -.35 if s.pose == 'stand' else -.6])
            c = np.array([k * .12, .11, .62]) + d * L * u[..., None] * 1.0
            wob = np.stack([k * .1 * u + .13 * u * np.sin(u * 7 - t * 8 + k) + v * .055, .10 * u * np.sin(u * 9 - t * 9 + v * .8 + k), .07 * u * np.cos(u * 8 - t * 8 + v) + 0 * v], -1)
            V.append((c + wob).reshape(-1, 3))
        i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
        return np.concatenate(V), np.concatenate([F, F + n * m])
    def expr(s, squint, look=(0, 0)):
        for l, up, k in s.lids:
            a = (.36 - .3 * squint) if up == 1 else (.5 - .2 * squint)
            l.rotation_euler = (-a * up * -1 if 0 else (a if up == -1 else -a) * -1 * -1, 0, 0); l.rotation_euler[0] = -a if up == 1 else a
            l.rotation_euler[1] = k * .16 * up
        for e in s.eyes: e.rotation_euler = (look[1], 0, look[0])
        s.brow.location = (0, -.01 * squint, -.07 * squint)
    def glow(s, g):
        for k, m in s.mats.items(): m.node_tree.nodes['rim'].inputs[1].default_value = g * (.7 if k == 'skin' else 1)
    def tick(s, t):
        setv(s.hairo, tubes(s.hairp(t), s.hrad())[0]); setv(s.tail, tubes(s.tailp(t), s.tr(), 9)[0]); setv(s.scarf, s.scarfp(t)[0])

class Simhika:
    def __init__(s, rim=(.05, .5, .42), rs=.5, eye=14):
        s.root = bpy.data.objects.new('simhika', None); S.collection.objects.link(s.root)
        s.skin = mat('dskin', rough=.33, vcol=True, bump=.8, bscale=7, coat=.6, rim=rim, rs=rs); tooth = mat('tooth', vcol=True, rough=.3, coat=.5)
        load('demon_top', s.skin, s.root); load('teeth_top', tooth, s.root)
        s.jaw = bpy.data.objects.new('jaw', None); S.collection.objects.link(s.jaw); s.jaw.parent = s.root; s.jaw.location = (0, .55, -.25)
        for n in ('demon_jaw', 'teeth_jaw'): load(n, tooth if n[0] == 't' else s.skin, s.jaw).location = (0, -.55, .25)
        em = mat('deye', (.1, 0, 0), .2, emit=(1, .035, .01), es=eye); sl = mat('dslit', (0, 0, 0), .2); s.em = em
        for k in (-1, 1):
            e = ico(.15, (k * .42, -.80, .36), em, s.root, (1.25, 1, .62)); ico(.05, (k * .415, -.945, .36), sl, s.root, (.4, .5, 1.5))
        rng = np.random.default_rng(2); n = 90; a = rng.uniform(-.35, np.pi + .35, n)
        s.b = np.c_[.9 * np.cos(a), .25 + .85 * np.sin(a), rng.uniform(.1, 1.0, n)]; s.b[:, :2] *= np.sqrt(np.clip(1.12 - ((s.b[:, 2:] - .3) / .85) ** 2, .1, 1)); s.ph = rng.uniform(0, 6, n); s.L = rng.uniform(1.3, 2.6, n)
        u = np.linspace(0, 1, 14); s.r = [.06 * (1 - u) + .008] * n
        s.kelp = obj('kelp', *tubes(s.kp(0), s.r, 6), mat('kelp', (.01, .05, .035), .25, coat=.8, rim=rim, rs=rs), parent=s.root); s.open(0)
    def kp(s, t):
        u = np.linspace(0, 1, 14)[None, :, None]; b = s.b[:, None]; ph = s.ph[:, None, None]; L = s.L[:, None, None]
        return b + L * (np.array([.45, .35, 0]) * b * u + np.array([0, .1, -1.05]) * u ** 1.4 + np.array([0, 0, .25]) * u) + np.concatenate([np.sin(u * 6 + ph - t * 2), np.cos(u * 5 + ph * 2 - t * 2), 0 * u + 0 * ph], -1) * .12 * u
    def open(s, a): s.jaw.rotation_euler = (a * .85, 0, 0)
    def tick(s, t): setv(s.kelp, tubes(s.kp(t), s.r, 6)[0])

def light(kind, loc, at, col, power, size=1):
    d = bpy.data.lights.new('l', kind); d.color = col; d.energy = power
    if kind == 'AREA': d.size = size
    if kind == 'SUN': d.angle = size
    if kind in ('POINT', 'SPOT'): d.shadow_soft_size = size
    o = bpy.data.objects.new('l', d); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

def sky(bottom, mid, top, cloud, dark, scale=2.2, sun=None, suncol=(1, .6, .2), sunp=8, cover=.5, strength=1):
    """Painted sky: vertical gradient, noise clouds and an optional sun. Returns the cloud-offset node."""
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links
    g = N.new('ShaderNodeTexCoord'); x = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Generated'], x.inputs[0])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (*bottom, 1); e[1].position = .75; e[1].color = (*top, 1); q = e.new(.18); q.color = (*mid, 1)
    L.new(x.outputs['Z'], r.inputs[0])
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.6); L.new(g.outputs['Generated'], mp.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .6; L.new(mp.outputs[0], n.inputs['Vector'])
    c = N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].position = 1 - cover - .12; c.color_ramp.elements[1].position = 1 - cover + .16; L.new(n.outputs[0], c.inputs[0])
    n2 = N.new('ShaderNodeValToRGB'); n2.color_ramp.elements[0].color = (*cloud, 1); n2.color_ramp.elements[1].color = (*dark, 1); n2.color_ramp.elements[0].position = .45; n2.color_ramp.elements[1].position = .72; L.new(n.outputs[0], n2.inputs[0])
    m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; L.new(c.outputs[0], m.inputs[0]); L.new(r.outputs[0], m.inputs[6]); L.new(n2.outputs[0], m.inputs[7]); out = m.outputs[2]
    if sun:
        d = N.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = Vector(sun).normalized(); nm = N.new('ShaderNodeVectorMath'); nm.operation = 'NORMALIZE'; L.new(g.outputs['Generated'], nm.inputs[0]); L.new(nm.outputs[0], d.inputs[0])
        s1 = N.new('ShaderNodeValToRGB'); E = s1.color_ramp.elements; E[0].position = .5; E[0].color = (0, 0, 0, 1); E[1].position = 1; E[1].color = (*[v * .9 for v in suncol], 1); z = E.new(.92); z.color = (*[v * .38 for v in suncol], 1); L.new(d.outputs['Value'], s1.inputs[0])
        s2 = N.new('ShaderNodeMapRange'); s2.inputs[1].default_value = .9975; s2.inputs[2].default_value = .9985; s2.inputs[4].default_value = sunp; L.new(d.outputs['Value'], s2.inputs[0])
        a = N.new('ShaderNodeVectorMath'); a.operation = 'ADD'; L.new(out, a.inputs[0]); L.new(s1.outputs[0], a.inputs[1])
        b = N.new('ShaderNodeVectorMath'); b.operation = 'ADD'; L.new(a.outputs[0], b.inputs[0]); L.new(s2.outputs[0], b.inputs[1]); out = b.outputs[0]
    bg = N['Background']; L.new(out, bg.inputs[0]); bg.inputs[1].default_value = strength
    return mp, bg

def sea(col=(.008, .02, .05), size=60, rep=5, wave=1.6, res=9, loc=(0, 0, 0), foam=None, chop=1.1, rough=.1):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; m = o.modifiers.new('o', 'OCEAN'); m.geometry_mode = 'GENERATE'
    m.repeat_x = m.repeat_y = rep; m.spatial_size = size; m.resolution = m.viewport_resolution = res; m.wave_scale = wave; m.choppiness = chop; m.wind_velocity = 14; m.wave_scale_min = .1
    o.location = (loc[0] - size * (rep - 1) / 2, loc[1] - size * (rep - 1) / 2, loc[2])
    o.data.materials.append(mat('sea', col, rough, bump=.25, bscale=1.2)); return o, m

class Sparks:
    def __init__(s, n, m, r=.02, seed=0):
        s.r = np.random.default_rng(seed); s.n = n; s.size = r * s.r.uniform(.35, 1.3, n) ** 1.5
        q = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); fc = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
        s.q = q; F = (fc[None] + np.arange(n)[:, None, None] * 6).reshape(-1, 3); s.o = obj('sparks', np.zeros((n * 6, 3)) + np.arange(n * 6)[:, None] * 1e-3, F, m)
    def put(s, p, k=1):
        k = np.minimum(k, np.linalg.norm(p - np.array(S.camera.location), axis=1) * .003 / s.size)   # never a big flake at the lens
        setv(s.o, (p[:, None] + s.q[None] * (s.size * k)[:, None, None]).reshape(-1, 3))
