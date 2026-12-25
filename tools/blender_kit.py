"""Small 3D-animation kit on Blender's Python module (pip install bpy). Free, offline, no credits.

A story file (projects/NN/scene.py) defines SHOTS = {"01": setup, ...}. Each setup(T) builds
one shot of T seconds and returns update(t), which poses everything and calls cam(...).
tools/render_story.py renders them with Cycles.
Units are metres, Z is up, people face -Y.
"""
import math, random
import bpy, bmesh
from mathutils import Vector as V, Matrix, Euler, noise

pi = math.pi
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


# ------------------------------------------------------------ easing
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(t, a, b):
    x = cl((t - a) / (b - a)) if b != a else float(t >= a)
    return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def mv(a, b, k): return V(a).lerp(V(b), k)
def bump(t, a, d): return math.sin(pi * cl((t - a) / d))          # 0-1-0
def shake(t, amp, f=9., seed=0.):
    return V([amp * noise.noise((t * f, seed + i * 7.3, 0)) for i in range(3)])


# ------------------------------------------------------------ scene
def reset(world=(.02, .03, .05), top=None, strength=1.):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear(); _mesh.clear()
    sc = bpy.context.scene
    w = bpy.data.worlds.new("w"); sc.world = w
    try: w.use_nodes = True
    except Exception: pass
    nt = w.node_tree; bg = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground")
    bg.inputs[1].default_value = strength
    if top is None:
        bg.inputs[0].default_value = (*world, 1)
    else:                                                          # horizon -> zenith gradient
        tc = nt.nodes.new("ShaderNodeTexCoord"); sx = nt.nodes.new("ShaderNodeSeparateXYZ")
        r = nt.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].color = (*world, 1); r.color_ramp.elements[0].position = .0
        r.color_ramp.elements[1].color = (*top, 1); r.color_ramp.elements[1].position = .55
        nt.links.new(tc.outputs["Generated"], sx.inputs[0]); nt.links.new(sx.outputs[2], r.inputs[0])
        nt.links.new(r.outputs[0], bg.inputs[0])
    c = bpy.data.cameras.new("cam"); o = bpy.data.objects.new("cam", c)
    sc.collection.objects.link(o); sc.camera = o; c.sensor_fit = "VERTICAL"; c.clip_start = .01
    c.clip_end = 2000
    return sc


def cam(loc, look, fov=45, roll=0., focus=None, fstop=2.8):
    o = bpy.context.scene.camera
    loc, look = V(loc), V(look)
    q = (look - loc).to_track_quat("-Z", "Y")
    o.matrix_world = Matrix.Translation(loc) @ q.to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, "Z")
    o.data.angle = math.radians(fov)
    o.data.dof.use_dof = focus is not None
    if focus is not None:
        o.data.dof.focus_distance = (V(focus) - loc).length if not isinstance(focus, (int, float)) else focus
        o.data.dof.aperture_fstop = fstop


# ------------------------------------------------------------ materials
_mats, _mesh = {}, {}

def mat(name, col=(.5, .5, .5), rough=.6, metal=0., emit=0., noise_amt=0., noise_scale=6., bump_amt=0.,
        bump_scale=30., alpha=1., sss=0., col2=None, soft=False, coat=0.):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); _mats[name] = m
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N.get("Principled BSDF")
    I = b.inputs
    I["Base Color"].default_value = (*col, 1); I["Roughness"].default_value = rough
    I["Metallic"].default_value = metal; I["Alpha"].default_value = alpha
    if coat: I["Coat Weight"].default_value = coat
    if sss:
        I["Subsurface Weight"].default_value = sss; I["Subsurface Radius"].default_value = (.03, .012, .006)
    if emit:
        I["Emission Color"].default_value = (*col, 1); I["Emission Strength"].default_value = emit
    if noise_amt or bump_amt:
        tc = N.new("ShaderNodeTexCoord")
    if noise_amt:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = noise_scale
        n.inputs["Detail"].default_value = 2
        r = N.new("ShaderNodeValToRGB"); c2 = col2 or tuple(x * (1 - noise_amt) for x in col)
        r.color_ramp.elements[0].color = (*c2, 1); r.color_ramp.elements[0].position = .35
        r.color_ramp.elements[1].color = (*col, 1); r.color_ramp.elements[1].position = .65
        L.new(tc.outputs["Object"], n.inputs["Vector"]); L.new(n.outputs[0], r.inputs[0])
        L.new(r.outputs[0], I["Base Color"])
    if bump_amt:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = bump_scale
        n.inputs["Detail"].default_value = 2
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump_amt
        bp.inputs["Distance"].default_value = .05
        L.new(tc.outputs["Object"], n.inputs["Vector"]); L.new(n.outputs[0], bp.inputs["Height"])
        L.new(bp.outputs[0], I["Normal"])
    if soft:                                                       # smoke-like soft edge
        lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .35
        mt = N.new("ShaderNodeMath"); mt.operation = "SUBTRACT"; mt.inputs[0].default_value = 1; mt.use_clamp = True
        pw = N.new("ShaderNodeMath"); pw.operation = "MULTIPLY"; pw.inputs[1].default_value = alpha
        ex = N.new("ShaderNodeMath"); ex.operation = "POWER"; ex.inputs[1].default_value = 2.2
        tc2 = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 3
        mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = .32; mr.inputs[2].default_value = .62
        m2 = N.new("ShaderNodeMath"); m2.operation = "MULTIPLY"
        lw.inputs[0].default_value = .5
        L.new(lw.outputs["Facing"], mt.inputs[1]); L.new(mt.outputs[0], ex.inputs[0]); L.new(ex.outputs[0], pw.inputs[0])
        L.new(tc2.outputs["Object"], nz.inputs["Vector"]); L.new(nz.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], m2.inputs[0])
        L.new(pw.outputs[0], m2.inputs[1]); L.new(m2.outputs[0], I["Alpha"])
    return m


def rock_m(): return mat("rock", (.36, .29, .23), .95, noise_amt=.6, noise_scale=2.5, bump_amt=.9, bump_scale=7)
def conc_m(): return mat("conc", (.42, .41, .39), .85, noise_amt=.35, noise_scale=1.5, bump_amt=.35, bump_scale=14)
def steel_m(): return mat("steel", (.62, .64, .67), .32, 1., bump_amt=.05, bump_scale=60)
def dsteel_m(): return mat("dsteel", (.2, .21, .23), .45, .9, noise_amt=.3)
def rust_m(): return mat("rust", (.42, .22, .12), .7, .6, noise_amt=.55, noise_scale=5, bump_amt=.3)
def glow(name, col=(1, 1, 1), e=1.): return mat("glow_" + name, col, emit=e)
def plast(name, col, r=.4): return mat("pl_" + name, col, r, coat=.2)
def cloth(name, col): return mat("cl_" + name, col, .9, noise_amt=.18, noise_scale=9, bump_amt=.15, bump_scale=120)


# ------------------------------------------------------------ objects
def link(o, m=None, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if m is not None and o.data is not None:
        if o.data.users > 1 and o.data.materials and o.data.materials[0] != m:
            o.data = o.data.copy(); o.data.materials.clear()
        if not o.data.materials: o.data.materials.append(m)
    if parent is not None: o.parent = parent
    return o


def mesh(key, fn, smooth=True):
    if key not in _mesh:
        me = bpy.data.meshes.new(str(key)); bm = bmesh.new(); fn(bm)
        bm.normal_update(); bm.to_mesh(me); bm.free()
        if smooth:
            for p in me.polygons: p.use_smooth = True
        _mesh[key] = me
    return _mesh[key]


def _inst(me, m, loc, rot, scale, parent):
    o = bpy.data.objects.new(me.name, me.copy() if m is not None else me)
    o.location = loc; o.rotation_euler = rot; o.scale = scale if hasattr(scale, "__len__") else (scale,) * 3
    return link(o, m, parent)


def ball(m, loc=(0, 0, 0), s=1., rot=(0, 0, 0), parent=None):
    return _inst(mesh("ball", lambda b: bmesh.ops.create_uvsphere(b, u_segments=28, v_segments=18, radius=1)), m, loc, rot, s, parent)


def box(m, loc=(0, 0, 0), size=(1, 1, 1), rot=(0, 0, 0), parent=None, bev=.02):
    size = tuple(size); key = ("box", size, bev)
    def f(b):
        bmesh.ops.create_cube(b, size=1)
        bmesh.ops.scale(b, vec=size, verts=b.verts)
        if bev: bmesh.ops.bevel(b, geom=b.edges[:], offset=min(bev, min(size) * .45), segments=2, affect="EDGES", profile=.6)
    return _inst(mesh(key, f, False), m, loc, rot, 1, parent)


def cyl(m, loc=(0, 0, 0), r=1., h=1., rot=(0, 0, 0), parent=None, r2=None, seg=32):
    key = ("cyl", r, h, r2, seg)
    o = _inst(mesh(key, lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)), m, loc, rot, 1, parent)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o


def tube(m, pts, r=.03, parent=None, res=4, closed=False):
    """round tube through points (also returned as a curve object that can be re-posed)"""
    c = bpy.data.curves.new("tube", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = res
    c.use_fill_caps = True
    s = c.splines.new("POLY"); s.points.add(len(pts) - 1); s.use_cyclic_u = closed; s.use_smooth = True
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    return link(bpy.data.objects.new("tube", c), m, parent)


def tube_set(o, pts):
    for p, q in zip(o.data.splines[0].points, pts): p.co = (*q, 1)
    o.data.update_tag()


def pipe(m, a, b, r=.4, wall=.02, parent=None, seg=40):
    """open hollow pipe from a to b"""
    a, b = V(a), V(b); h = (b - a).length
    def f(bm):
        rings = []
        for rr, z in ((r, 0), (r, h), (r - wall, h), (r - wall, 0)):
            rings.append([bm.verts.new((rr * math.cos(2 * pi * i / seg), rr * math.sin(2 * pi * i / seg), z)) for i in range(seg)])
        for k in range(4):
            A, B = rings[k], rings[(k + 1) % 4]
            for i in range(seg): bm.faces.new((A[i], A[(i + 1) % seg], B[(i + 1) % seg], B[i]))
    me = mesh(("pipe", r, wall, round(h, 4), seg), f)
    o = _inst(me, m, a, (0, 0, 0), 1, parent)
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    return o


def lathe(m, prof, loc=(0, 0, 0), rot=(0, 0, 0), scale=1., parent=None, seg=32, key=None):
    def f(bm):
        R = [[bm.verts.new((r * math.cos(2 * pi * i / seg), r * math.sin(2 * pi * i / seg), z)) for i in range(seg)] for r, z in prof]
        for A, B in zip(R, R[1:]):
            for i in range(seg): bm.faces.new((A[i], A[(i + 1) % seg], B[(i + 1) % seg], B[i]))
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    o = _inst(mesh(("lathe", key or str(prof), seg), f), m, loc, rot, scale, parent)
    if key and key not in ("hood",):
        md = o.modifiers.new("s", "SUBSURF"); md.levels = md.render_levels = 1
    return o


def rock(m, loc=(0, 0, 0), s=1., seed=0, parent=None, rot=None):
    k = seed % 7; rnd = random.Random(k)
    def f(b):
        bmesh.ops.create_icosphere(b, subdivisions=2, radius=1)
        off = V((k * 9.1, 0, 0))
        for v in b.verts: v.co *= .75 + .55 * noise.noise(v.co * 1.1 + off) + .12 * rnd.random()
    r = random.Random(seed)
    return _inst(mesh(("rock", k), f, False), m, loc, rot or (r.random() * 6, r.random() * 6, r.random() * 6), s, parent)


def grid(m, w, d, nx, ny, zf, loc=(0, 0, 0), parent=None):
    me = bpy.data.meshes.new("grid"); bm = bmesh.new()
    vs = [[None] * (ny + 1) for _ in range(nx + 1)]
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = (i / nx - .5) * w, (j / ny - .5) * d
            z = zf(x, y)
            vs[i][j] = None if z is None else bm.verts.new((x, y, z))
    for i in range(nx):
        for j in range(ny):
            q = (vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1])
            if None not in q: bm.faces.new(q)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new("grid", me); o.location = loc
    return link(o, m, parent)


def text(m, s, loc=(0, 0, 0), size=.2, rot=(pi / 2, 0, 0), parent=None, depth=.008):
    c = bpy.data.curves.new("txt", "FONT"); c.body = s; c.size = size; c.extrude = depth
    c.align_x = "CENTER"; c.align_y = "CENTER"
    key = "__font"
    if key not in _mesh: _mesh[key] = bpy.data.fonts.load(FONT)
    c.font = _mesh[key]
    o = bpy.data.objects.new("txt", c); o.location = loc; o.rotation_euler = rot
    return link(o, m, parent)


def empty(loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("e", None); o.location = loc; o.rotation_euler = rot
    return link(o, None, parent)


def show(o, on):
    for x in [o] + list(o.children_recursive): x.hide_render = not on


# ------------------------------------------------------------ lights
def area(loc, look, power, size=1., col=(1, 1, 1), parent=None):
    d = bpy.data.lights.new("a", "AREA"); d.energy = power; d.size = size; d.color = col
    o = bpy.data.objects.new("a", d); link(o, None, parent); o.location = loc
    o.rotation_euler = (V(look) - V(loc)).to_track_quat("-Z", "Y").to_euler(); return o
def point(loc, power, col=(1, 1, 1), r=.1, parent=None):
    d = bpy.data.lights.new("p", "POINT"); d.energy = power; d.color = col; d.shadow_soft_size = r
    o = bpy.data.objects.new("p", d); o.location = loc; return link(o, None, parent)
def spot(loc, look, power, angle=40, col=(1, 1, 1), r=.05, parent=None):
    d = bpy.data.lights.new("s", "SPOT"); d.energy = power; d.color = col; d.shadow_soft_size = r
    d.spot_size = math.radians(angle); d.spot_blend = .5
    o = bpy.data.objects.new("s", d); link(o, None, parent); aim(o, loc, look); return o
def aim(o, loc, look):
    o.location = loc; o.rotation_euler = (V(look) - V(loc)).to_track_quat("-Z", "Y").to_euler()
def sun(rot, power, col=(1, .95, .85), angle=3):
    d = bpy.data.lights.new("s", "SUN"); d.energy = power; d.color = col; d.angle = math.radians(angle)
    o = bpy.data.objects.new("s", d); o.rotation_euler = rot; return link(o)


# ------------------------------------------------------------ people
def _seg(o, a, b):
    d = b - a
    q = d.to_track_quat("Z", "Y") if d.length > 1e-6 else Euler((0, 0, 0)).to_quaternion()
    o.matrix_basis = Matrix.Translation(a) @ q.to_matrix().to_4x4()

def _ik(a, t, l1, l2, pole):
    d = t - a; L = cl(d.length, .05, (l1 + l2) * .998); u = d.normalized() if d.length > 1e-6 else V((0, 0, -1))
    x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(0, l1 * l1 - x * x))
    p = pole - u * pole.dot(u); p = p.normalized() if p.length > 1e-5 else V((0, 0, 1))
    return a + u * x + p * h, a + u * L

def _caps(r1, r2, L):
    pr = [(0, -r1)] + [(r1 * math.cos(a), r1 * math.sin(a)) for a in (-1.1, -.6, 0)] + \
         [(r2 * math.cos(a), L + r2 * math.sin(a)) for a in (0, .6, 1.1)] + [(0, L + r2)]
    return pr

SKINS = [(.42, .22, .13), (.50, .28, .17), (.34, .17, .10), (.46, .25, .15)]

class Person:
    UA, FA, TH, SH = .27, .25, .41, .42
    def __init__(s, shirt=(.1, .25, .55), pants=(.07, .08, .11), skin=0, hair=True, helmet=None, vest=None,
                 moustache=False, hood=False, lamp=False, beard=False, gloves=None, belly=1., mask=False, dirty=False, name="p"):
        s.root = empty()
        P = s.root
        sk = SKINS[skin % 4]; sk = tuple(c * (.75 if dirty else 1) for c in sk)
        S = mat(f"skin{skin % 4}{dirty}", sk, .5, sss=.12, noise_amt=.35 if dirty else 0, noise_scale=7)
        SH = cloth("sh%.2f%.2f%.2f" % shirt, shirt); PA = cloth("pa%.2f%.2f%.2f" % pants, pants)
        HA = mat("hair", (.012, .009, .008), .45); SHOE = plast("shoe", (.03, .025, .02), .6)
        GL = cloth("gl%.2f" % gloves[0], gloves) if gloves else S
        s.torso = lathe(SH, [(0, -.07), (.13, -.06), (.158, 0), (.150, .1), (.168, .24), (.192, .36), (.185, .44), (.13, .51), (.065, .55), (0, .56)],
                        parent=P, key="torso")
        s.tscale = (1.12, .76 * belly, 1)
        s.belt = lathe(plast("belt", (.02, .015, .01)), [(.163, -.02), (.168, -.01), (.168, .02), (.163, .03)], parent=P, key="belt")
        s.vest = None
        if vest:
            s.vest = lathe(cloth("v%.2f%.2f%.2f" % vest, vest), [(.164, .02), (.172, .04), (.166, .1), (.183, .24), (.206, .36), (.198, .44), (.142, .515)], parent=P, key="vest")
            s.bands = [lathe(mat("refl", (.8, .8, .6), .25, emit=.25), [(r, z), (r + .004, z + .005), (r + .004, z + .04), (r, z + .045)], parent=P, key=f"band{z}")
                       for r, z in ((.170, .10), (.188, .25))]
        s.neck = cyl(S, r=.055, h=.14, parent=P)
        H = s.head = empty(parent=P)
        lathe(S, [(0, -.165), (.05, -.16), (.092, -.135), (.122, -.085), (.142, -.02), (.152, .05), (.146, .12), (.115, .175), (.06, .205), (0, .212)], parent=H, scale=(1, 1.04, 1), key="head")
        for x in (-1, 1):
            ball(S, (x * .150, .012, .0), (.018, .032, .042), parent=H)
        ball(S, (0, -.158, -.012), (.022, .026, .03), parent=H)
        W = mat("eyew", (.85, .85, .83), .15, coat=.6); IR = mat("iris", (.045, .02, .01), .1, coat=1.); LID = S
        s.eyes, s.brows, s.lids = [], [], []
        for x in (-1, 1):
            e = empty((x * .058, -.122, .035), parent=H); s.eyes.append(e)
            ball(W, s=(.034, .030, .036), parent=e); ball(IR, (0, -.020, 0), (.019, .013, .021), parent=e)
            ball(glow("cat", (1, 1, 1), 1.5), (.006, -.0325, .008), .0035, parent=e)
            l = ball(LID, (x * .058, -.119, .052), (.039, .034, .024), parent=H); s.lids.append(l)
            s.brows.append(ball(HA, (x * .06, -.146, .098), (.036, .012, .0085), parent=H))
        s.lip = tube(mat("lip", tuple(c * .55 for c in sk), .5), [(0, 0, 0)] * 9, .0055, parent=H, res=2)
        def strip(m):
            me = bpy.data.meshes.new("strip"); me.from_pydata([(0, 0, 0)] * 18, [], [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(8)])
            return link(bpy.data.objects.new("strip", me), m, H)
        s.mouth = strip(mat("mouth", (.05, .008, .008), .4)); s.teeth = strip(mat("teeth", (.8, .78, .72), .3))
        if moustache:
            for x in (-1, 1): ball(HA, (x * .028, -.150, -.050), (.036, .014, .012), (0, x * .25, 0), parent=H)
        if beard:
            lathe(HA, [(0, -.178), (.055, -.172), (.1, -.142), (.129, -.088), (.146, -.03)], parent=H, scale=(1, 1.0, 1), loc=(0, .006, 0), key="beard")
        if hood: pass
        elif hair and not helmet:
            lathe(HA, [(.158, -.01), (.166, .06), (.162, .13), (.128, .195), (.07, .228), (0, .238)], (0, .022, .008), (-.32, 0, 0), parent=H, key="hair")
            for i in range(5): ball(HA, (-.09 + i * .045, -.09 + abs(i - 2) * .012, .175), (.045, .06, .035), (0, .2 * (i - 2), 0), parent=H)
        elif hair:
            lathe(HA, [(.150, -.03), (.158, .02), (.158, .08)], (0, .015, 0), parent=H, key="hairs")
        if helmet:
            hm = plast("helm%.2f%.2f" % helmet[:2], helmet, .3)
            lathe(hm, [(.178, .085), (.180, .10), (.176, .15), (.145, .215), (.085, .255), (0, .268)], (0, .005, .038), parent=H, key="helm")
            lathe(hm, [(.176, .085), (.215, .080), (.218, .088), (.178, .1)], (0, -.012, .038), parent=H, key="brim", scale=(1, 1.12, 1))
            box(hm, (0, 0, .297), (.035, .24, .02), parent=H)
        s.lampo = None
        if lamp:
            cyl(plast("lampb", (.05, .05, .05)), (0, -.185, .188), .032, .04, (pi / 2, 0, 0), H)
            cyl(glow("lamp", (1, .93, .75), 14), (0, -.207, .188), .026, .006, (pi / 2, 0, 0), H)
            s.lampo = spot((0, -.22, .188), (0, -3, -.3), 60, 50, (1, .9, .7), parent=H)
        if hood:
            hd = cloth("hood", (.022, .024, .03))
            o = lathe(hd, [(.10, -.21), (.165, -.16), (.19, -.05), (.197, .05), (.185, .14), (.14, .215), (.07, .25), (0, .262)], (0, .035, .0), parent=H, key="hood")
            bm = bmesh.new(); bm.from_mesh(o.data)          # open the front
            bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().y < -.095 and f.calc_center_median().z < .165], context="FACES")
            bm.to_mesh(o.data); bm.free()
            so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = .018
        if mask:
            lathe(cloth("mask", (.03, .03, .035)), [(0, -.178), (.055, -.172), (.1, -.142), (.129, -.088), (.150, -.03), (.158, .005)], parent=H, scale=(1, 1.08, 1), key="mask")
            ball(cloth("mask", (0, 0, 0)), (0, -.158, -.012), (.035, .036, .04), parent=H)
        s.ua = [lathe(SH, _caps(.062, .052, s.UA), parent=P, key="ua") for _ in (0, 1)]
        s.fa = [lathe(SH, _caps(.052, .040, s.FA - .03), parent=P, key="fa") for _ in (0, 1)]
        s.th = [lathe(PA, _caps(.092, .068, s.TH), parent=P, key="th") for _ in (0, 1)]
        s.sh = [lathe(PA, _caps(.068, .052, s.SH - .04), parent=P, key="shn") for _ in (0, 1)]
        s.hand = []
        for sd in (-1, 1):
            h = empty(parent=P); s.hand.append(h)
            ball(GL, (0, 0, .045), (.040, .024, .048), parent=h)
            for i in range(4):
                lathe(GL, _caps(.0115, .0095, .052), (-.027 + i * .018, 0, .080), (.10, 0, 0), parent=h, key="fing")
            lathe(GL, _caps(.013, .010, .042), (-sd * .036, 0, .035), (0, -sd * .75, 0), parent=h, key="thumb")
        s.foot = []
        for _ in (0, 1):
            f = empty(parent=P); s.foot.append(f)
            ball(SHOE, (0, -.055, .035), (.052, .125, .046), parent=f); box(SHOE, (0, -.055, .010), (.098, .235, .022), parent=f, bev=.01)
        s.pose(loc=(0, 0, -500)); s.face()
        if mask: s.lip.hide_render = True; s.lip.scale = (0, 0, 0); s.mouth.scale = s.teeth.scale = (0, 0, 0)

    def pose(s, loc=None, rz=None, rot=None, hip=.84, lean=0., side=0., twist=0., lh=(-.27, -.06, .82), rh=(.27, -.06, .82),
             lf=(-.11, 0, 0), rf=(.11, 0, 0), look=(0, 0), tilt=0., hipy=0., lpole=(-.5, .8, -.4), rpole=(.5, .8, -.4), knee=(0, -1, .1),
             lhd=None, rhd=None):
        """lh/rh/lf/rf are hand and foot targets in the person's own space; look=(yaw,pitch) radians, +pitch = down"""
        if loc is not None: s.root.location = loc
        if rot is not None: s.root.rotation_euler = rot
        elif rz is not None: s.root.rotation_euler = (0, 0, rz)
        h = V((0, hipy, hip)); M = Matrix.Translation(h) @ Euler((lean, side, twist)).to_matrix().to_4x4()
        sc = Matrix.Diagonal((*s.tscale, 1))
        for o in [s.torso, s.belt] + ([s.vest] + s.bands if s.vest else []): o.matrix_basis = M @ sc
        s.neck.matrix_basis = M @ Matrix.Translation((0, 0, .58))
        HM = Matrix.Translation(M @ V((0, -.005, .78))) @ Euler((look[1] + lean * .35, tilt + side * .3, look[0] + twist * .5)).to_matrix().to_4x4()
        s.head.matrix_basis = HM
        for i, (sd, tgt, pole, hd) in enumerate(((-1, lh, lpole, lhd), (1, rh, rpole, rhd))):
            a = M @ V((sd * .205, 0, .435)); e, w = _ik(a, V(tgt), s.UA, s.FA, V(pole))
            _seg(s.ua[i], a, e); _seg(s.fa[i], e, w)
            d = V(hd) if hd else (w - e)
            q = d.to_track_quat("Z", "Y"); s.hand[i].matrix_basis = Matrix.Translation(w - d.normalized() * .02) @ q.to_matrix().to_4x4()
        for i, (sd, tgt) in enumerate(((-1, lf), (1, rf))):
            a = M.to_translation() + V((sd * .095, 0, -.01)); t = V(tgt)
            e, w = _ik(a, t + V((0, .02, .07)), s.TH, s.SH, V(knee))
            _seg(s.th[i], a, e); _seg(s.sh[i], e, w)
            s.foot[i].location = w - V((0, .02, .07))

    def face(s, smile=.2, open=0., brow=0., angry=0., blink=0., eye=(0, 0), wide=0.):
        """smile -1..1, open 0..1, brow raise -1..1, angry -1(sad)..1, eye=(x,z) gaze"""
        for i, x in enumerate((-1, 1)):
            s.eyes[i].rotation_euler = (eye[1] * .5, 0, eye[0] * .5)
            s.eyes[i].scale = (1 + .1 * wide,) * 3
            s.lids[i].location.z = .058 + .012 * wide - .030 * blink - .004 * max(0, -brow)
            s.lids[i].scale = (.039, .035, .024 + .022 * blink)
            b = s.brows[i]; b.location.z = .096 + .014 * brow; b.rotation_euler = (0, x * (.01 - .42 * angry), x * -.22)
        # mouth: lip line and an opening that follow the head surface, corners go up with smile
        w = .046 + .016 * max(0, smile) - .012 * open * (smile < .3)
        def surf(x, z): return -.02 - math.sqrt(max(0., .128 ** 2 - (x * .95) ** 2)) + .55 * max(0, -.085 - z)
        line = []
        for k in range(9):
            u = k / 4 - 1; z = -.084 + .030 * smile * (u * u - .35); line.append((u * w, z))
        lo = [(x, z - .040 * open * (1 - (x / w) ** 2)) for x, z in line]
        tube_set(s.lip, [(x, surf(x, z) - .001, z) for x, z in lo])
        on = open > .06
        for o, k0, k1, d in ((s.mouth, 0., 1., .0015), (s.teeth, .04, .42, .0035)):
            o.hide_render = not (on and (o is s.mouth or smile > .1))
            for i, (x, z) in enumerate(line):
                z2 = lo[i][1]
                for j, f in enumerate((k0, k1)):
                    zz = z + (z2 - z) * f; o.data.vertices[i * 2 + j].co = (x * (.88 if o is s.teeth else 1), surf(x, zz) - d, zz)
            o.data.update()

    def talk(s, t, **k):
        a = abs(math.sin(t * 9) * math.sin(t * 5.3 + 1)); s.face(open=.55 * a, blink=blink(t, id(s) % 7), **k)


def blink(t, seed=0):
    x = (t + seed * .77) % 3.1
    return bump(x, 2.8, .18) if x > 2.8 else 0.


# ------------------------------------------------------------ effects
class Dust:
    """soft puffs bursting from a point"""
    def __init__(s, n, col=(.55, .46, .36), alpha=.55, seed=1, name="dust"):
        r = random.Random(seed); m = mat(name, col, 1., alpha=alpha, soft=True)
        s.p = [(ball(m, s=.001), V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.5, 1))), r.uniform(.6, 1.4), r.uniform(0, .35), r.random() * 6) for _ in range(n)]
    def at(s, t, origin, spread=(3, 3, 2), size=1.5, speed=1.6, fade=None, drift=(0, 0, 0)):
        for o, d, k, dl, a in s.p:
            u = t - dl
            if u <= 0: o.hide_render = True; continue
            o.hide_render = False; e = 1 - math.exp(-speed * u)
            f = 1. if fade is None else 1 - ss(u, fade * .4, fade)
            if f <= .01: o.hide_render = True; continue
            o.location = V(origin) + V((d.x * spread[0], d.y * spread[1], d.z * spread[2])) * e + V(drift) * u
            z = size * k * (.25 + .75 * e) * f; o.scale = (z, z, z * .85); o.rotation_euler = (a, a * u * .1, 0)


class Sparks:
    def __init__(s, n, col=(1, .5, .12), e=30, seed=3, size=.012, life=.55):
        r = random.Random(seed); m = glow(f"spark{col}", col, e); s.life = life
        s.p = [(cyl(m, r=size, h=1, r2=size * .2, seg=6), V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(.3, .8))).normalized() * r.uniform(.5, 1.6), r.random()) for _ in range(n)]
    def at(s, t, origin, dirv=(0, 0, 0), speed=3., on=True, g=6., once=False):
        for o, d, ph in s.p:
            u = (t - ph * .1) if once else ((t / s.life + ph) % 1) * s.life
            if not on or u < 0 or u > s.life: o.hide_render = True; continue
            o.hide_render = False; v0 = (d + V(dirv)) * speed
            o.location = V(origin) + v0 * u + V((0, 0, -.5 * g * u * u)); v = v0 + V((0, 0, -g * u))
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
            k = 1 - u / s.life; o.scale = (k, k, max(.01, v.length * .035))


def helix(m, r=.35, core=.07, L=3., turns=6, parent=None, seg=28):
    """auger screw along +Y"""
    e = empty(parent=parent)
    cyl(m, (0, L / 2, 0), core, L, (pi / 2, 0, 0), e)
    def f(bm):
        n = turns * seg; pr = None
        for i in range(n + 1):
            a = 2 * pi * i / seg; y = L * i / n; c, sn = math.cos(a), math.sin(a)
            q = [bm.verts.new((rr * c, y + dy, rr * sn)) for rr, dy in ((core * .9, -.02), (r, -.006), (r, .006), (core * .9, .02))]
            if pr:
                for k in range(3): bm.faces.new((pr[k], pr[k + 1], q[k + 1], q[k]))
            pr = q
    _inst(mesh(("helix", r, core, L, turns), f), m, (0, 0, 0), (0, 0, 0), 1, e)
    return e


# ------------------------------------------------------------ shared sets
def arch(m, R=4., wall=1., x0=0., x1=1., axis="Y", n=26, nl=14, rough=.0, a0=0., a1=pi, seed=0):
    """arched tunnel lining running along an axis"""
    prof = [(R, 0.)] + [(R * math.cos(a0 + (a1 - a0) * i / n), wall + R * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)] + ([(-R, 0.)] if a1 > 3.1 else [])
    me = bpy.data.meshes.new("arch"); bm = bmesh.new(); rows = []
    for j in range(nl + 1):
        l = x0 + (x1 - x0) * j / nl; row = []
        for c, z in prof:
            d = 1 + rough * noise.noise((c * .8, l * .8, z * .8 + seed))
            q = (c * d, l, z * d) if axis == "Y" else (l, c * d, z * d)
            row.append(bm.verts.new(q))
        rows.append(row)
    for A, B in zip(rows, rows[1:]):
        for i in range(len(prof) - 1): bm.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return link(bpy.data.objects.new("arch", me), m)


def ribs(m, R, wall, ys, r=.07, a1=pi):
    for y in ys:
        tube(m, [(R, y, 0)] + [(R * math.cos(a1 * i / 24), y, wall + R * math.sin(a1 * i / 24)) for i in range(25)] + ([(-R, y, 0)] if a1 > 3.1 else []), r, res=2)


def pile(R, wall, y, depth, n, seed=1, s=(.35, 1.0), axis="Y", front=True, x=(-1, 1)):
    """rubble filling an arched tunnel, with a slope toward -Y"""
    r = random.Random(seed); m = rock_m(); out = []
    if axis == "Y": box(m, (0, y + depth + .3, wall + R / 2), (2.3 * R, .4, R + wall + 2), bev=0)
    for i in range(n):
        u, v = r.uniform(*x), r.random() ** .8; h = (wall + R * math.sqrt(max(0, 1 - u * u * .95))) * v
        d = depth * (v * .75 + r.random() * .25)
        p = (u * R * .96, y + d, h) if axis == "Y" else (y + depth * r.random(), u * R, h)
        out.append(rock(m, p, r.uniform(*s), seed * 100 + i))
    return out
