"""Free 3D pictures for fact shorts: small building blocks on top of Blender. CPU only, 0 credits.

Good for objects, machines, cutaways and arrows. Not for faces.

Set up once (about 1 GB). bpy needs the Python version of its Blender release; bpy 5.3 runs on Python 3.13:
  python3 -m venv ~/.blender-venv && ~/.blender-venv/bin/pip install bpy

A project has a scene.py with one function per picture, ending in kit.main({"01_name": shot_1, ...}, __file__).
See projects/11_matka_ka_raaz/scene.py. Then:
  ~/.blender-venv/bin/python projects/NN_name/scene.py --preview       270x480, six pictures in ~30 s
  ~/.blender-venv/bin/python projects/NN_name/scene.py                 1080x1920 into images/, six in ~10 min (4 cores)
  ~/.blender-venv/bin/python projects/NN_name/scene.py --only 02,06    just these

Moving pictures: a function per shot that builds the scene and returns update(t, duration), ending in
kit.animate({...}, __file__). See projects/14_magnetic_hill/anim.py. Shot lengths come from shots.json ("video" shots).
  anim.py --preview     4 frames per shot, one sheet, ~1 min
  anim.py               720x1280 clips into clips/, ~25 min for 27 s on 4 cores; frames already made are kept (--fresh redoes them)

Units: one unit is about the subject's radius. The camera looks along +Y, Z is up.
"""
import argparse
import json
import math
import random
import shutil
import subprocess
import sys
import time
from pathlib import Path

import bpy                                               # first: bmesh and mathutils only exist once bpy is loaded
import bmesh
from mathutils import Vector

FONTS = ("/usr/share/fonts/truetype/noto/NotoSans-Black.ttf", "/System/Library/Fonts/Supplemental/Arial Black.ttf",
         "C:/Windows/Fonts/ariblk.ttf")                  # the first one found; else Blender's own font
rad = math.radians


# ---------------------------------------------------------------- scene

def reset(width, height, samples):
    random.seed(7)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = width, height, 100
    c = sc.cycles
    c.device, c.samples, c.use_denoising, c.use_adaptive_sampling = "CPU", samples, True, True
    c.max_bounces = c.transmission_bounces = 8
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    sc.view_settings.view_transform, sc.view_settings.look = "Khronos PBR Neutral", "None"   # AgX looks washed out here


def link(obj):
    bpy.context.collection.objects.link(obj)
    return obj


def raise_all(dz):
    """Lift everything built so far (build the subject at the origin, then put it on a stand)."""
    for o in bpy.context.collection.objects:
        if o.type in ("MESH", "CURVE", "FONT") and o.name != "sweep":
            o.location.z += dz


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - Vector(obj.location)).to_track_quat("-Z", "Y").to_euler()


def camera(loc, look, lens=58, fstop=0):
    cam = bpy.data.cameras.new("cam")
    cam.lens, cam.sensor_fit, cam.sensor_height = lens, "VERTICAL", 36
    o = link(bpy.data.objects.new("cam", cam))
    o.location = loc
    aim(o, look)
    if fstop:                                            # blurred background for macro shots
        cam.dof.use_dof = True
        cam.dof.focus_distance = (Vector(look) - Vector(loc)).length
        cam.dof.aperture_fstop = fstop
    bpy.context.scene.camera = o


def light(loc, look, energy, size, color=(1, 1, 1)):
    d = bpy.data.lights.new("area", "AREA")
    d.energy, d.size, d.color = energy, size, color
    o = link(bpy.data.objects.new("area", d))
    o.location = loc
    aim(o, look)


def sun(angles, energy=5.5, color=(1, .86, .66), softness=2):
    d = bpy.data.lights.new("sun", "SUN")
    d.energy, d.angle, d.color = energy, rad(softness), color
    link(bpy.data.objects.new("sun", d)).rotation_euler = [rad(a) for a in angles]


def sky(top, bottom, strength=.5):
    """Plain two-colour ambient light, dark to light from the bottom to the top of the frame."""
    w = bpy.data.worlds.new("sky")
    bpy.context.scene.world = w
    w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    tc, sep, ramp = (n.new(f"ShaderNode{t}") for t in ("TexCoord", "SeparateXYZ", "ValToRGB"))
    ramp.color_ramp.elements[0].color, ramp.color_ramp.elements[1].color = (*bottom, 1), (*top, 1)
    l.new(tc.outputs["Window"], sep.inputs[0])
    l.new(sep.outputs["Y"], ramp.inputs[0])
    l.new(ramp.outputs[0], n["Background"].inputs[0])
    n["Background"].inputs[1].default_value = strength


def studio(color, glow=0):
    """Seamless one-colour backdrop: floor that curves up into the wall. glow keeps yellows from going brown."""
    prof = [(-9, 0), (5, 0)] + [(5 + 3 * math.sin(rad(a)), 3 - 3 * math.cos(rad(a))) for a in range(5, 95, 5)] + [(8, 14)]
    k = len(prof)
    return mesh("sweep", [(x, y, z) for x in (-16, 16) for y, z in prof],
                [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], [material("sweep", color, .95, glow=glow)], 60)


# ---------------------------------------------------------------- materials

def material(name, color, rough=.5, metal=0, glass=0, ior=1.45, glow=0, coat=0, alpha=1):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    i = m.node_tree.nodes["Principled BSDF"].inputs
    for key, value in (("Base Color", (*color, 1)), ("Roughness", rough), ("Metallic", metal), ("Transmission Weight", glass),
                       ("IOR", ior), ("Coat Weight", coat), ("Alpha", alpha)):
        i[key].default_value = value
    if glow:
        i["Emission Color"].default_value, i["Emission Strength"].default_value = (*color, 1), glow
    return m


def textured(m, dark, bright, scale=6, bump=.15, grain=90, rings=0):
    """Patchy colour between two shades + fine grain; rings adds potter's-wheel lines."""
    n, l = m.node_tree.nodes, m.node_tree.links
    p, tc = n["Principled BSDF"], n.new("ShaderNodeTexCoord")

    def noise(size, detail):
        t = n.new("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value, t.inputs["Detail"].default_value = size, detail
        l.new(tc.outputs["Object"], t.inputs["Vector"])
        return t.outputs["Fac"]

    ramp = n.new("ShaderNodeValToRGB")
    for e, pos, col in zip(ramp.color_ramp.elements, (.35, .7), (dark, bright)):
        e.position, e.color = pos, (*col, 1)
    l.new(noise(scale, 6), ramp.inputs[0])
    l.new(ramp.outputs[0], p.inputs["Base Color"])
    height = noise(grain, 4)
    if rings:
        w = n.new("ShaderNodeTexWave")
        w.bands_direction = "Z"
        w.inputs["Scale"].default_value, w.inputs["Distortion"].default_value = rings, 1.2
        l.new(tc.outputs["Object"], w.inputs["Vector"])
        add = n.new("ShaderNodeMath")
        l.new(w.outputs["Fac"], add.inputs[0])
        l.new(height, add.inputs[1])
        height = add.outputs[0]
    b = n.new("ShaderNodeBump")
    b.inputs["Strength"].default_value, b.inputs["Distance"].default_value = bump, .02
    l.new(height, b.inputs["Height"])
    l.new(b.outputs[0], p.inputs["Normal"])
    return m


def water_drop(surface=(.5, .18, .08), shine=(.8, .93, 1)):
    """A bead of water on a coloured surface: dark at the top, light gathered at the bottom, sharp highlight.

    Painted on, not refracted: real refraction renders black on a CPU budget, and plain
    transparency looks like soap bubbles. Only for drop() and drip(), which store "up" on the mesh.
    """
    m = material("water", surface, .03, coat=1)
    n, l = m.node_tree.nodes, m.node_tree.links
    up, ramp = n.new("ShaderNodeAttribute"), n.new("ShaderNodeValToRGB")
    up.attribute_name = "up"
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = .05, (*shine, 1)
    e[1].position, e[1].color = 1, (*(c * .22 for c in surface), 1)
    e.new(.24).color = (*(min(1, c * 1.5 + .16) for c in surface), 1)
    e.new(.56).color = (*(c * .75 for c in surface), 1)
    l.new(up.outputs["Fac"], ramp.inputs[0])
    l.new(ramp.outputs[0], n["Principled BSDF"].inputs["Base Color"])
    return m


def split_paint(m, color, at=0):
    """Turn a material glossy `color` on the +X side of the object, with a brushed edge at x = at."""
    n, l = m.node_tree.nodes, m.node_tree.links
    raw = n["Principled BSDF"]
    out = next(x for x in n if x.type == "OUTPUT_MATERIAL")
    paint = n.new("ShaderNodeBsdfPrincipled")
    paint.inputs["Base Color"].default_value = (*color, 1)
    paint.inputs["Roughness"].default_value, paint.inputs["Coat Weight"].default_value = .13, 1
    tc, sep, noise, wob, gt, mix = (n.new(f"ShaderNode{t}") for t in
                                    ("TexCoord", "SeparateXYZ", "TexNoise", "Math", "Math", "MixShader"))
    noise.inputs["Scale"].default_value = 5
    wob.operation, wob.inputs[1].default_value = "MULTIPLY_ADD", .22
    gt.operation, gt.inputs[1].default_value = "GREATER_THAN", at + .11
    l.new(tc.outputs["Object"], sep.inputs[0])
    l.new(tc.outputs["Object"], noise.inputs["Vector"])
    l.new(noise.outputs["Fac"], wob.inputs[0])
    l.new(sep.outputs["X"], wob.inputs[2])
    l.new(wob.outputs[0], gt.inputs[0])
    l.new(gt.outputs[0], mix.inputs[0])
    l.new(raw.outputs[0], mix.inputs[1])
    l.new(paint.outputs[0], mix.inputs[2])
    l.new(mix.outputs[0], out.inputs[0])


# ---------------------------------------------------------------- shapes

def mesh(name, verts, faces, mats, sharp=40):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for m in mats:
        me.materials.append(m)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.set_sharp_from_angle(angle=rad(sharp))
    return link(bpy.data.objects.new(name, me))


def curve(points, steps=8):
    """Smooth (radius, height) outline through a few points."""
    p = [Vector(q) for q in points]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for k in range(steps):
            t = k / steps
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [(max(0, v.x), v.y) for v in out + [p[-2]]]


def lathe(name, outline, mats, start=0, end=360, solid=False, segments=160):
    """Spin a (radius, height) outline round the Z axis: pots, bottles, glasses, wheels.

    solid=True: the outline is a closed wall (outside + inside). With start/end short of a full
    circle the pot is cut open, and the cut faces use the second material.
    """
    full = abs(end - start) >= 360
    n = segments if full else int(segments * abs(end - start) / 360)
    ring = n if full else n + 1
    k = len(outline)
    verts = []
    for i in range(ring):
        a = rad(start + (end - start) * i / n)
        verts += [(r * math.cos(a), r * math.sin(a), z) for r, z in outline]
    faces = [(i * k + j, (i + 1) % ring * k + j, (i + 1) % ring * k + (j + 1) % k, i * k + (j + 1) % k)
             for i in range(n) for j in range(k if solid else k - 1)]
    o = mesh(name, verts, faces, mats)
    if solid and not full and len(mats) > 1:
        for a in (rad(start), rad(end)):
            mesh(name + "_cut", [(r * math.cos(a), r * math.sin(a), z) for r, z in outline], [tuple(range(k))], [mats[1]])
    return o


def tube(points, radius, mat, taper=None):
    """Smooth tube through the points; taper = one thickness factor per point."""
    c = bpy.data.curves.new("tube", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.use_fill_caps = "3D", radius, 6, True
    s = c.splines.new("NURBS")
    s.points.add(len(points) - 1)
    s.use_endpoint_u, s.order_u = True, 3
    for i, (q, p) in enumerate(zip(s.points, points)):
        q.co, q.radius = (*p, 1), taper[i] if taper else 1
    c.materials.append(mat)
    return link(bpy.data.objects.new("tube", c))


def arrow(points, radius, mat):
    tube(points, radius, mat)
    tip, d = Vector(points[-1]), (Vector(points[-1]) - Vector(points[-2])).normalized()
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=radius * 2.6, depth=radius * 5.2, location=tip + d * radius * 2,
                                    rotation=d.to_track_quat("Z", "Y").to_euler())
    head = bpy.context.object
    head.data.materials.append(mat)
    head.data.shade_smooth()
    head.data.set_sharp_from_angle(angle=rad(40))


def box(center, size, mat, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    o = bpy.context.object
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False)
    o.data.materials.append(mat)
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width, b.segments = bevel, 4
    return o


def ball(name, mat, shape=lambda x, y, z: (x, y, z)):
    """Sphere mesh with "up" (0 at the bottom, 1 at the top) stored for water_drop()."""
    me = bpy.data.meshes.get(name)
    if not me:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=1)
        o = bpy.context.object
        me = o.data
        me.name = name
        up = me.attributes.new("up", "FLOAT", "POINT")
        for v in me.vertices:
            up.data[v.index].value = (v.co.y + 1) / 2
            v.co = shape(*v.co)
        me.shade_smooth()
        me.materials.append(mat)
        bpy.data.objects.remove(o)
    return me


def drop(loc, size, mat, normal=None, flat=.55, long=1):
    """A bead. With a surface normal it sits flat on that surface."""
    o = link(bpy.data.objects.new("drop", ball("ball_" + mat.name, mat)))
    o.location = loc
    o.scale = (size, size * long, size * flat) if normal else (size, size, size * long)
    if normal:
        o.rotation_euler = Vector(normal).to_track_quat("Z", "Y").to_euler()
    return o


def drip(outline, angle, z, size, tail, mat):
    """A drop running down a lathe shape, with a thin wet trail `tail` drop-sizes long above it.

    Returns (point, radius) pairs for sweat(taken=...).
    """
    a = rad(angle)
    out, side = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))

    def at(height):
        (r1, z1), (r2, z2) = next(pair for pair in zip(outline, outline[1:]) if pair[0][1] <= height <= pair[1][1])
        return out * (r1 + (r2 - r1) * (height - z1) / ((z2 - z1) or 1)) + Vector((0, 0, height))

    def shape(x, y, h):
        if y > 0:                                        # upper half becomes the trail
            width = (.2 + .8 * (1 - y) ** 5) * math.sqrt(max(0, 1 - y ** 10)) / math.sqrt(max(1e-4, 1 - y * y))
            x, h, y = x * width, h * width, y * tail
        return at(z + y * size) + side * (x * size) + out * (h * size * .7)

    link(bpy.data.objects.new("drip", ball(f"drip_{angle}_{z}", mat, shape)))
    return [(at(z + k * size), size * .8) for k in range(tail + 1)]


def sweat(outline, count, angles, heights, mat, small=.012, big=.028, keep=lambda p: True, taken=()):
    """Scatter beads that never touch over the outside of a lathe shape, between two angles and two heights.

    taken: (point, radius) pairs to stay away from, such as drips already placed.
    """
    placed, tries = list(taken), 0
    goal = count + len(placed)
    while len(placed) < goal and tries < count * 40:
        tries += 1
        j = random.randrange(2, len(outline) - 3)
        (r1, z1), (r2, z2) = outline[j], outline[j + 1]
        t = random.random()
        r, z = r1 + (r2 - r1) * t, z1 + (z2 - z1) * t
        if not heights[0] < z < heights[1]:
            continue
        a = rad(random.uniform(*angles))
        p = Vector((r * math.cos(a), r * math.sin(a), z))
        size = random.uniform(small, big) * (1 if random.random() < .8 else 1.5)
        if not keep(p) or any((p - q).length < (size + s) * 1.08 for q, s in placed):
            continue
        d = Vector((r2 - r1 or 1e-4, 0, z2 - z1 or 1e-4)).normalized()
        drop(p, size, mat, (d.z * math.cos(a), d.z * math.sin(a), -d.x), .6, random.choice((1, 1, 1.15)))
        placed.append((p, size))


def label(text, loc, size, mat):
    c = bpy.data.curves.new("label", "FONT")
    c.body, c.size, c.extrude, c.align_x, c.align_y = text, size, .004, "CENTER", "CENTER"
    font = next((f for f in FONTS if Path(f).exists()), None)
    if font:
        c.font = bpy.data.fonts.load(font, check_existing=True)
    c.materials.append(mat)
    o = link(bpy.data.objects.new("label", c))
    o.location, o.rotation_euler = loc, (rad(90), 0, 0)
    return o


# ---------------------------------------------------------------- render

def main(shots, scene_file):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preview", action="store_true", help="270x480 into build/preview/ plus one sheet")
    ap.add_argument("--only", help="comma-separated starts of picture names, e.g. 02,06")
    ap.add_argument("--one", nargs=5, metavar=("NAME", "W", "H", "SAMPLES", "OUT"), help=argparse.SUPPRESS)
    a = ap.parse_args()

    if a.one:                                            # child process: exactly one picture
        name, w, h, samples, out = a.one
        reset(int(w), int(h), int(samples))
        shots[name]()
        bpy.context.scene.render.filepath = out
        bpy.context.scene.render.image_settings.file_format = "PNG"
        bpy.ops.render.render(write_still=True)
        return

    base = Path(scene_file).resolve().parent
    out = base / ("build/preview" if a.preview else "images")
    out.mkdir(parents=True, exist_ok=True)
    size = ("270", "480", "20") if a.preview else ("1080", "1920", "28")
    names = [n for n in shots if not a.only or n.startswith(tuple(a.only.split(",")))]
    if not names:
        sys.exit(f"no picture starts with {a.only}; there are: {', '.join(shots)}")
    batch = 6 if a.preview else 3                        # three full-size renders fit in ~8 GB of memory
    for i in range(0, len(names), batch):
        jobs = [(n, subprocess.Popen([sys.executable, scene_file, "--one", n, *size, str(out / f"{n}.png")],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)) for n in names[i:i + batch]]
        for n, job in jobs:
            err = job.communicate()[1]
            if job.returncode or not (out / f"{n}.png").exists():
                sys.exit(f"Failed: {n}\n{err[-1500:]}")
            print(out / f"{n}.png")
    if a.preview:
        files = [x for n in names for x in ("-i", str(out / f"{n}.png"))]
        row = f"hstack=inputs={len(names)}" if len(names) > 1 else "null"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *files, "-filter_complex", row, "-frames:v", "1",
                        str(out / "sheet.png")], check=True)
        print(out / "sheet.png")


# ---------------------------------------------------------------- animation

ANIM_FPS = 15                                            # rendered; ffmpeg fills in the frames between, up to 30


def ease(t, start=0, length=1):
    """0 before start, 1 after start + length, smooth in between."""
    x = min(1, max(0, (t - start) / length))
    return x * x * (3 - 2 * x)


def push_in(amount=.12, side=0):
    """Slow camera move towards what it looks at; call the result with 0..1."""
    cam = bpy.context.scene.camera
    home, forward = cam.location.copy(), cam.matrix_basis.to_quaternion() @ Vector((0, 0, -1))
    right, far = cam.matrix_basis.to_quaternion() @ Vector((1, 0, 0)), home.length

    def move(x):
        cam.location = home + forward * far * amount * x + right * side * x
    return move


def animate(shots, scene_file):
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--only")
    ap.add_argument("--one", nargs=5, metavar=("NAME", "W", "H", "SECONDS", "OUT"), help=argparse.SUPPRESS)
    a = ap.parse_args()

    if a.one:                                            # child process: one shot
        name, w, h, seconds, out = a.one
        seconds = float(seconds)
        reset(int(w), int(h), 3)
        sc = bpy.context.scene
        c = sc.cycles
        c.max_bounces, c.transmission_bounces, c.adaptive_threshold = 3, 2, .05
        c.denoising_quality, c.denoising_prefilter = "FAST", "FAST"
        sc.render.use_persistent_data = True
        sc.render.threads_mode, sc.render.threads = "FIXED", 2   # two shots render side by side on 4 cores
        sc.render.image_settings.file_format = "PNG"
        update = shots[name]()
        total = math.ceil(seconds * ANIM_FPS) + 2
        for f in ([int(total * k) for k in (.04, .35, .65, .95)] if a.preview else range(total)):
            png = Path(out) / f"{f:04d}.png"
            if png.exists():
                continue
            update(f / ANIM_FPS, seconds)
            sc.render.filepath = str(png.with_suffix(".part.png"))
            bpy.ops.render.render(write_still=True)
            png.with_suffix(".part.png").rename(png)
        return

    base = Path(scene_file).resolve().parent
    seconds = {Path(s["video"]).stem: s["duration"] for s in json.loads((base / "shots.json").read_text())["shots"] if "video" in s}
    names = [n for n in shots if not a.only or n.startswith(tuple(a.only.split(",")))]
    size = ("270", "480") if a.preview else ("720", "1280")
    folder = base / "build" / ("anim_preview" if a.preview else "frames")
    (base / "clips").mkdir(exist_ok=True)
    waiting, running = list(names), {}
    while waiting or running:
        while waiting and len(running) < 2:
            n = waiting.pop(0)
            out = folder / n
            if a.fresh or a.preview:
                shutil.rmtree(out, ignore_errors=True)
            out.mkdir(parents=True, exist_ok=True)
            log = open(folder / f"{n}.log", "w")
            running[n] = subprocess.Popen([sys.executable, scene_file, *(["--preview"] if a.preview else []), "--one", n, *size,
                                           str(seconds[n]), str(out)], stdout=log, stderr=log)
        n = next((k for k, job in running.items() if job.poll() is not None), None)
        if n is None:
            time.sleep(.5)
            continue
        if running.pop(n).returncode or "Traceback" in (folder / f"{n}.log").read_text():
            for job in running.values():
                job.terminate()
            sys.exit(f"Failed: {n}\n{(folder / f'{n}.log').read_text()[-1500:]}")
        if not a.preview:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(ANIM_FPS), "-i", str(folder / n / "%04d.png"), "-vf",
                            "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none,scale=1080:1920:flags=lanczos,"
                            "unsharp=5:5:.5,format=yuv420p", "-c:v", "libx264", "-crf", "14", str(base / "clips" / f"{n}.mp4")], check=True)
        print("done", n, flush=True)
    if a.preview:
        rows = []
        for n in names:
            files = sorted((folder / n).glob("*.png"))
            subprocess.run(["ffmpeg", "-v", "error", "-y", *(x for f in files for x in ("-i", str(f))), "-filter_complex",
                            f"hstack=inputs={len(files)}", str(folder / f"{n}.png")], check=True)
            rows.append(folder / f"{n}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *(x for f in rows for x in ("-i", str(f))), "-filter_complex",
                        f"vstack=inputs={len(rows)}" if len(rows) > 1 else "null", str(folder / "sheet.png")], check=True)
        print(folder / "sheet.png")
