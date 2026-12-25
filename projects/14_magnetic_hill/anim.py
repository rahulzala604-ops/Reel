#!/usr/bin/env python3
"""Magnetic Hill, moving pictures from code. How to run: see tools/blender_kit.py

The world is built the way the eye sees it: the road climbs to the right by SEEMS degrees.
True level is a line that climbs even more, by TILT degrees. Rolling the camera by TILT
makes that line flat, and the same road is suddenly a downhill.
"""
import math
import random
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import blender_kit as kit  # noqa: E402
import bpy  # noqa: E402
from mathutils import Matrix, Vector, noise  # noqa: E402

rad = math.radians
SEEMS, TILT = 6, 13
SLOPE = math.tan(rad(SEEMS))


# ---------------------------------------------------------------- parts

def slab(name, outline, y, thick, mat, bevel=.03):
    """A flat (x, z) outline given thickness along Y."""
    k = len(outline)
    verts = [(x, y + s * thick / 2, z) for s in (-1, 1) for x, z in outline]
    faces = [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]
    o = kit.mesh(name, verts, faces, [mat])
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width, b.segments, b.limit_method, b.angle_limit = bevel, 3, "ANGLE", rad(30)
    return o


def car():
    """Small round toy-like car, 2.3 long, standing on z = 0, nose to +X. Returns (parent, wheels)."""
    parent = kit.link(bpy.data.objects.new("car", None))
    paint = kit.material("carpaint", (.85, .02, .2), .2, coat=1)
    glass, black = kit.material("carglass", (.03, .09, .14), .06, coat=1), kit.material("tyre", (.025, .025, .03), .7)
    steel, lamp = kit.material("hub", (.8, .82, .85), .25, metal=.6), kit.material("lamp", (1, .93, .7), .2, glow=1.2)
    white, tail = kit.material("roof", (.95, .93, .88), .3, coat=1), kit.material("tail", (1, .05, .02), .3, glow=.8)
    lower = kit.curve([(-1.15 + 1.2, .3), (-1.16 + 1.2, .62), (-1.0 + 1.2, .74), (-.2 + 1.2, .78), (.62 + 1.2, .74), (1.02 + 1.2, .64),
                       (1.15 + 1.2, .46), (1.14 + 1.2, .26)], 5)
    cabin = kit.curve([(-.95 + 1.2, .72), (-.8 + 1.2, 1.12), (-.5 + 1.2, 1.24), (.05 + 1.2, 1.24), (.32 + 1.2, 1.12), (.66 + 1.2, .72)], 5)

    def shift(points, grow=0):
        return [(x - 1.2, z) for x, z in points]
    parts = [slab("body", shift(lower), 0, 1.16, paint, .09), slab("cabin", shift(cabin), 0, .96, glass, .07),
             slab("top", [(-.72, 1.17), (-.5, 1.285), (.08, 1.285), (.3, 1.17)], 0, .94, white, .06),
             kit.box((-.2, 0, .95), (.09, .985, .5), paint, .02),
             kit.box((0, 0, .3), (2.36, 1.1, .1), steel, .04)]
    for y in (-.4, .4):
        parts += [kit.drop((1.1, y, .52), .11, lamp), kit.box((-1.15, y, .56), (.05, .18, .12), tail, .02)]
    for s in (-1, 1):
        parts.append(kit.box((-.42, s * .585, .62), (.16, .03, .035), steel, .01))
    wheels = []
    for x in (-.72, .7):
        for y in (-.56, .56):
            hub = kit.link(bpy.data.objects.new("wheel", None))
            side = -1 if y < 0 else 1
            tyre = kit.lathe("tyre", kit.curve([(.16, -.1), (.25, -.1), (.28, -.06), (.28, .06), (.25, .1), (.16, .1), (.16, -.1)], 3), [black], segments=48)
            disc = kit.lathe("disc", [(0, .085), (.17, .085), (.17, -.085), (0, -.085)], [steel], segments=40)
            for o in (tyre, disc):
                o.rotation_euler.x = rad(90)
                o.parent = hub
            for k in range(5):
                a = k * 2 * pi / 5
                hole = kit.drop((.105 * cos(a), side * .087, .105 * sin(a)), .034, black)
                hole.scale.y = .01
                hole.parent = hub
            hub.location, hub.parent = (x, y, .28), parent
            wheels.append(hub)
    for o in parts:
        o.parent = parent
    return parent, wheels


def drive(parent, wheels, x, y=-.1, lift=.02, size=1):
    """Put the car on the sloping road at x; the wheels turn by the distance covered."""
    parent.location = (x, y, x * SLOPE + lift)
    parent.rotation_euler.y = -rad(SEEMS)
    parent.scale = (size,) * 3
    for w in wheels:
        w.rotation_euler.y = x / cos(rad(SEEMS)) / (.28 * size)


def mountain(x, y, width, height, seed, mat, base=-1):
    n, verts = 70, []
    for j in range(n + 1):
        for i in range(n + 1):
            u, v = i / n * 2 - 1, j / n * 2 - 1
            r = min(1, math.hypot(u, v * .9))
            p = Vector((u * 2.2 + seed, v * 2.2, seed * 1.7))
            ridge = 1 - abs(noise.noise(p)) * 2
            fine = 1 - abs(noise.noise(p * 2.7)) * 2
            h = (1 - r) ** .85 * (.72 + .3 * ridge + .13 * fine)
            verts.append((x + u * width, y + v * width * .55, base - 1.5 + u * width * SLOPE + height * h))
    m = n + 1
    return kit.mesh("mountain", verts, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n) for i in range(n)],
                    [mat], 28)


def rock(name, low, high, snow):
    """Bare Ladakh rock, white above a height."""
    m = kit.textured(kit.material(name, low, .95), low, high, .55, .5, 5)
    n, l = m.node_tree.nodes, m.node_tree.links
    p, tc, sep, ramp, mix = n["Principled BSDF"], *(n.new(f"ShaderNode{t}") for t in ("TexCoord", "SeparateXYZ", "MapRange", "MixRGB"))
    colour = p.inputs["Base Color"].links[0].from_socket
    ramp.inputs["From Min"].default_value, ramp.inputs["From Max"].default_value = snow, snow + .35
    mix.inputs[2].default_value = (.93, .96, 1, 1)
    l.new(tc.outputs["Object"], sep.inputs[0])
    l.new(sep.outputs["Z"], ramp.inputs[0])
    l.new(ramp.outputs[0], mix.inputs[0])
    l.new(colour, mix.inputs[1])
    l.new(mix.outputs[0], p.inputs["Base Color"])
    return m


def ladakh(near=False):
    """Road, sand, mountains, sky."""
    kit.sky((.7, .86, 1), (1, .85, .68), .62)
    sand = kit.textured(kit.material("sand", (.7, .45, .25), .95), (.6, .36, .19), (.82, .56, .33), 1.3, .4, 16)
    tar = kit.textured(kit.material("tar", (.07, .07, .08), .85), (.055, .058, .068), (.1, .1, .115), 2, .3, 40)
    yellow, white = kit.material("line", (1, .62, .03), .6), kit.material("stone", (.95, .93, .88), .7)
    red = kit.material("stonered", (.8, .04, .03), .6)

    def on_slope(center, size, mat, bevel=0):
        o = kit.box((0, 0, 0), size, mat, bevel)
        o.location = (center[0], center[1], center[0] * SLOPE + center[2])
        o.rotation_euler.y = -rad(SEEMS)
        return o
    on_slope((0, 9, -.45), (90, 52, .8), sand)
    on_slope((0, 0, -.03), (70, 2.7, .1), tar)
    for k in range(-14, 15):
        on_slope((k * 1.5, -.02, .023), (.8, .09, .01), yellow)
    for s in (-1.24, 1.24):
        on_slope((0, s, .022), (70, .07, .01), white)
    for k in range(-8, 9):                               # road-edge stones, painted like Indian hill roads
        on_slope((k * 2.6, 1.62, .13), (.34, .2, .34), white if k % 2 else red, .05)
    if not near:
        brown, violet = rock("rock1", (.36, .17, .085), (.66, .37, .2), 5.6), rock("rock2", (.3, .2, .24), (.55, .4, .42), 6.3)
        for x, y, w, h, seed, mat in ((-8.5, 15, 8, 7.2, 1.3, brown), (3, 19, 9.5, 9.4, 4.1, violet), (12, 14, 8, 8.6, 7.7, brown),
                                      (-2.5, 11.5, 5, 3.3, 9.2, brown)):
            mountain(x, y, w, h, seed, mat, x * SLOPE - .6)
        blue = kit.material("blue_sky", (.12, .45, .85), 1, glow=.55)
        kit.box((0, 40, 10), (130, .1, 90), blue)
    kit.sun((50, -12, -40), 4.6, (1, .9, .74), 3)


def rolling_camera(loc, look, lens):
    """Camera whose roll about its own view line can be set in degrees (+ makes the world turn clockwise)."""
    kit.camera(loc, look, lens)
    cam = bpy.context.scene.camera
    base = cam.rotation_euler.to_matrix().to_4x4()

    def roll(degrees, shift=(0, 0, 0)):
        cam.matrix_world = Matrix.Translation(Vector(loc) + Vector(shift)) @ base @ Matrix.Rotation(rad(degrees), 4, "Z")
    roll(0)
    return roll


LOOK = ((0, -13.5, 2.5), (0, 0, 1.05), 50)


# ---------------------------------------------------------------- shots

def sadak():
    ladakh()
    vehicle, wheels = car()
    roll = rolling_camera(*LOOK)

    def update(t, d):
        x = -1.45 + 2.8 * (t / d) ** 1.35
        drive(vehicle, wheels, x)
        roll(0, (.25 * x, 1.5 * t / d, 0))
    return update


def horseshoe(mat, tips):
    parent = kit.link(bpy.data.objects.new("magnet", None))
    arc = [(.62 * cos(rad(a)), 0, .62 * sin(rad(a))) for a in range(0, 181, 12)]
    parts = [kit.tube([(.62, 0, -.55)] + arc + [(-.62, 0, -.55)], .24, mat)]
    for s in (-1, 1):
        parts.append(kit.tube([(s * .62, 0, -.5), (s * .62, 0, -.7), (s * .62, 0, -.95)], .245, tips))
    for o in parts:
        o.parent = parent
    return parent


def chumbak():
    ladakh()
    vehicle, wheels = car()
    magnet = horseshoe(kit.material("magnet", (.9, .03, .02), .25, coat=1), kit.material("tips", (.85, .88, .92), .2, metal=.7))
    arrow = big_arrow(kit.material("down", (.02, .4, 1), .3, glow=.7))
    roll = rolling_camera(*LOOK)

    def update(t, d):
        turn = 2.35                                      # "lekin"
        x = -.9 + .32 * t + .5 * kit.ease(t, turn, 2)
        drive(vehicle, wheels, x)
        fall = max(0, t - turn)
        magnet.location = (1.05 + .5 * fall, 2.6, 4.05 + .08 * sin(t * 5) - 7 * fall * fall)
        magnet.rotation_euler = (0, rad(28 + 5 * sin(t * 9)) + 3 * fall, 0)
        magnet.scale = (1.15 * kit.ease(t, .1, .45) + .001,) * 3
        roll(TILT * kit.ease(t, turn + .25, 1.1), (.25 * x, 1.2, 0))
        show = kit.ease(t, turn + .9, .4)
        place_arrow(arrow, x + .1 + .12 * sin(t * 6), show)
    return update


def big_arrow(mat):
    parent = kit.link(bpy.data.objects.new("arrow", None))
    o = slab("arrowshape", [(-.95, -.13), (.35, -.13), (.35, -.36), (.98, 0), (.35, .36), (.35, .13), (-.95, .13)], 0, .2, mat, .03)
    o.parent = parent
    return parent


def place_arrow(arrow, x, show, extra=0):
    arrow.location = (x, -.3, x * SLOPE + 2.0)
    arrow.rotation_euler.y = -rad(SEEMS + extra)
    arrow.scale = (show + .001,) * 3


def seedhi_line():
    """True level: a green line with a bubble, then the leaning mountains come up in front of it."""
    ladakh()
    vehicle, wheels = car()
    green, liquid = kit.material("green", (.05, .85, .25), .3, glow=.8), kit.material("liquid", (.5, .95, .1), .08, coat=1, glow=.45)
    line = kit.link(bpy.data.objects.new("level", None))
    parts = [kit.box((0, 0, 0), (13, .07, .07), green, .02), kit.box((0, -.08, 0), (1.5, .2, .42), kit.material("frame", (1, .72, .05), .3, coat=1), .06),
             kit.box((0, -.2, 0), (.85, .06, .24), liquid, .05)]
    bubble = kit.drop((0, -.25, .02), .085, kit.material("bubble", (.97, 1, .85), .1, glow=.5))
    parts.append(bubble)
    for s in (-1, 1):
        parts.append(kit.box((s * .15, -.24, 0), (.02, .02, .24), kit.material("mark", (.02, .05, .02), .5)))
    for o in parts:
        o.parent = line
    line.rotation_euler.y = -rad(TILT)
    front = rock("rock3", (.4, .17, .07), (.7, .37, .18), 30)
    peaks = [mountain(x, 6, w, h, seed, front, -1.2) for x, w, h, seed in ((-4, 5.4, 5.6, 2.2), (.9, 5.2, 6.4, 5.4), (5.4, 5.4, 7.2, 8.3))]
    roll = rolling_camera(*LOOK)

    def update(t, d):
        x = -1.0 + .3 * t
        drive(vehicle, wheels, x)
        line.scale = (kit.ease(t, .15, .7) + .001,) * 3
        line.location = (.25 * x, 2.4, 3.55)
        bubble.location.x = .22 * math.exp(-1.6 * t) * cos(t * 7)
        for k, p in enumerate(peaks):
            p.location.z = -8 * (1 - kit.ease(t, 2.5 + .3 * k, 1.1))
        line.location.y = 2.4 + 6.5 * kit.ease(t, 2.3, .5)
        roll(TILT, (.25 * x, 1.2, 0))
    return update


def dimaag():
    """The camera rolls back: the same road turns into a climb again."""
    ladakh()
    vehicle, wheels = car()
    mat = kit.material("down", (.02, .4, 1), .3, glow=.7)
    colour = [mat.node_tree.nodes["Principled BSDF"].inputs[k] for k in ("Base Color", "Emission Color")]
    arrow = big_arrow(mat)
    roll = rolling_camera(*LOOK)

    def update(t, d):
        x = -.7 + .4 * t
        k = kit.ease(t, .7, 1.1)
        drive(vehicle, wheels, x)
        place_arrow(arrow, x + .1, 1 + .18 * sin(pi * k), 0)
        for c in colour:
            c.default_value = (.02 + .98 * k, .4 - .3 * k, 1 - .97 * k, 1)
        roll(TILT * (1 - k), (.25 * x, 1.2 + .8 * k, 0))
    return update


def model():
    """Card-and-wood model of the road on a table."""
    kit.studio((.98, .6, .13), glow=.3)
    kit.sky((1, .93, .78), (1, .85, .62), .55)
    wood = kit.textured(kit.material("wood", (.3, .15, .07), .5), (.3, .15, .06), (.5, .28, .13), 2.5, .2, 26)
    kit.lathe("table", kit.curve([(0, 0), (3.0, 0), (3.08, -.06), (3.08, -.2), (3.0, -.26), (0, -.26)], 3), [wood])
    kit.tube([(0, 0, -.2), (0, 0, -1.4), (0, 0, -3)], .3, wood)
    card = [kit.material(f"card{k}", c, .85) for k, c in enumerate(((.05, .42, .5), (.85, .28, .12), (.1, .55, .35)))]
    tar, white = kit.material("tar", (.07, .07, .08), .7), kit.material("line", (1, .95, .85), .6)
    slab("ramp", [(-2.3, .02), (2.3, .02), (2.3, .3 + 2.3 * SLOPE), (-2.3, .3 - 2.3 * SLOPE)], -.35, 1.05, card[2], .02)
    top = .3

    def strip(x, length, width, z, mat):
        o = kit.box((0, 0, 0), (length, width, .02), mat)
        o.location, o.rotation_euler.y = (x, -.35, top + x * SLOPE + z), -rad(SEEMS)
    strip(0, 4.55, .8, .012, tar)
    for k in range(-5, 6):
        strip(k * .42, .22, .035, .024, white)
    hills = [slab("hill", pts, y, .09, m, .015) for pts, y, m in (
        ([(-2.4, .02), (-2.2, 1.0), (-1.5, 1.7), (-.7, 1.05), (0, 1.5), (.8, 1.2), (1.2, .02)], .75, card[1]),
        ([(-.8, .02), (-.2, 1.2), (.7, 2.3), (1.3, 1.75), (1.8, 2.05), (2.4, 1.1), (2.5, .02)], 1.0, card[0]))]
    vehicle, wheels = car()
    kit.light((3.4, -5, 6), (0, 0, .5), 620, 2)
    kit.light((-4.5, -4, 3), (0, 0, .5), 260, 3, (1, .95, .85))
    kit.light((0, 4, 5), (0, 0, 1), 260, 2.5)
    for o in list(bpy.context.collection.objects):
        if o.name.startswith("sweep"):
            o.location.z = -3
    cam = bpy.context.scene
    kit.camera((0, -11, 3.6), (0, 0, .75), 52)
    cam = cam.camera

    def update(t, d):
        for k, h in enumerate(hills):                    # the card hills fold up like a pop-up book
            h.location = (0, 0, 0)
            up = kit.ease(t, .15 + .45 * k, .7)
            h.scale.z = max(.01, up * (1 + .12 * sin(pi * up)))
        x = -1.55 + 2.9 * kit.ease(t, 1.2, d - 1.3)
        drive(vehicle, wheels, x, -.35, top + .02, .42)
        a = rad(-13 + 22 * t / d)
        cam.location = (11 * sin(a), -11 * cos(a), 3.6)
        kit.aim(cam, (0, 0, .75))
    return update


def paani():
    """A bottle tips over and the water runs up the road."""
    ladakh()
    vehicle, wheels = car()
    blue = kit.material("stream", (.06, .45, .95), .05, coat=1, glow=.25)
    plastic, cap = kit.material("plastic", (.75, .92, 1), .08, alpha=.35, coat=1), kit.material("cap", (.02, .3, .85), .35)
    bottle = kit.link(bpy.data.objects.new("bottle", None))
    shape = kit.curve([(0, 0), (.3, 0), (.36, .05), (.36, .9), (.33, 1.05), (.16, 1.3), (.13, 1.38), (.13, 1.62)], 5)
    fill = kit.lathe("fill", [(0, .03)] + [(r * .92, z + .01) for r, z in shape if z < 1.3] + [(0, 1.3)], [blue])
    for o in (kit.lathe("skin", shape, [plastic]), fill, kit.lathe("neck", [(.14, 1.5), (.17, 1.5), (.17, 1.56), (.14, 1.56)], [cap])):
        o.parent = bottle
    start = -1.35
    pour = kit.tube([(0, 0, 0), (.1, 0, -.12), (.14, 0, -.6), (.15, 0, -1.6)], .075, blue, (1, 1, .85, .9))
    n = 60                                               # the wet tongue on the road: a strip whose length grows
    strip = kit.mesh("wet", [(i / n, s * (.34 * math.sqrt(max(0, 1 - (i / n) ** 5)) * (1 + .22 * sin(i * .55 + s)) * min(1, .35 + i / 12)), h)
                             for i in range(n + 1) for s, h in ((-1, 0), (-.5, .045), (.5, .045), (1, 0))],
                     [(4 * i + k, 4 * i + k + 1, 4 * i + 5 + k, 4 * i + 4 + k) for i in range(n) for k in range(3)], [blue], 80)
    strip.rotation_euler.y = -rad(SEEMS)
    waves = [(kit.drop((0, 0, 0), .05, kit.material("foam", (.85, .96, 1), .2, glow=.4)), random.random(), random.uniform(-.2, .2)) for _ in range(22)]
    roll = rolling_camera((0, -12.4, 3.1), (0, 0, .95), 50)

    def update(t, d):
        tip = kit.ease(t, .1, .7)
        bottle.location = (start - 1.45, -.55, start * SLOPE + 1.75 + .02 * sin(t * 8))
        bottle.rotation_euler.y = rad(20 + 78 * tip)
        fill.scale.z = 1
        flow = kit.ease(t, .75, .25)
        pour.location = (start + .02, -.55, start * SLOPE + 1.5)
        pour.scale = (flow + .001, flow + .001, flow + .001)
        long = 3.9 * kit.ease(t, .95, (d - .9) * 1.15)
        strip.location = (start, -.55, start * SLOPE + .03)
        strip.scale = (long + .001, 1, 1)
        for o, phase, y in waves:
            k = (t * .55 + phase) % 1
            x = start + k * long * .92
            o.location = (x, -.55 + y, x * SLOPE + .075)
            o.scale = [s * min(1, 5 * k, 5 * (1 - k)) * (long > .3) + .0005 for s in (.07, .022, .012)]
        drive(vehicle, wheels, 1.0 + .25 * t, .75)
        roll(0, (0, 1.2 * t / d, 0))
    return update


if __name__ == "__main__":
    kit.animate({"01_sadak": sadak, "02_chumbak": chumbak, "03_seedhi_line": seedhi_line,
                 "04_dimaag": dimaag, "05_model": model, "06_paani": paani}, __file__)
