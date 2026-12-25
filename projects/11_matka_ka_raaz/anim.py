#!/usr/bin/env python3
"""The matka short with moving pictures, on top of the stills in scene.py. How to run: see tools/blender_kit.py"""
import random
from math import pi, sin

import scene
import blender_kit as kit  # scene.py puts tools/ on the path
import bpy
from mathutils import Vector


def named(start):
    return [o for o in bpy.data.objects if o.name.startswith(start) and o.users_collection]


def drops(material=None):
    return [o for o in named("drop") if not material or o.data.materials[0].name.startswith(material)]


def growing(beads, seconds):
    """Beads swell up one after another."""
    plan = [(o, o.scale.copy(), random.uniform(-.8, seconds * .7), random.uniform(.8, 1.8)) for o in beads]

    def grow(t):
        for o, full, start, length in plan:
            o.scale = full * max(.02, kit.ease(t, start, length))
    return grow


def arrows(step):
    """Tubes and arrow heads slide along step(x position) and back."""
    parts = [(o, o.location.copy(), step(o)) for o in named("Cone") + [t for t in named("tube") if t.data.materials[0].name in ("blue", "red")]]

    def slide(t):
        k = .5 - .5 * sin(t * 2 * pi / 1.1 + pi / 2)
        for o, home, d in parts:
            o.location = home + d * k
    return slide


def matka():
    scene.matka()
    lid = named("lid")[0]
    home = lid.location.copy()
    water = kit.material("stream", (.1, .5, .95), .05, coat=1, glow=.15)
    stream = kit.tube([(.02 * sin(i), .015 * sin(i * 1.7), -i * .25) for i in range(13)], .075, water, [1.25 - .05 * i for i in range(13)])
    move = kit.push_in(.12)

    def update(t, d):
        up = kit.ease(t, .1, .7) - kit.ease(t, d - 1.1, .8)
        lid.location = home + Vector((-.95 * up, -.1 * up, .5 * sin(min(1, up) * pi / 2)))
        lid.rotation_euler.y = -.5 * up
        fall, gone = kit.ease(t, .7, .35), kit.ease(t, d - 1.7, .4)
        stream.location = (0, 0, 6.6 - 4.4 * gone)
        stream.scale.z = 1.45 * fall * (1 - gone) + .001
        stream.rotation_euler.z = t * 9
        move(t / d)
    return update


def boondein():
    scene.boondein()
    grow = growing(drops(), 2.3)
    runs = [(o, random.uniform(.16, .3), random.uniform(0, .5)) for o in named("drip")]
    move = kit.push_in(.1)

    def update(t, d):
        grow(t)
        for o, far, start in runs:                       # the pot is nearly a ball: turning about X slides along it
            o.rotation_euler.x = far * (max(0, t - start) / d) - .06
        move(t / d)
    return update


def kata_matka():
    scene.kata_matka()
    grow = growing(drops(), 5.3)
    slide = arrows(lambda o: Vector((.11 if (o.location.x if o.type == "MESH" else o.data.splines[0].points[0].co.x) > 0 else -.11, 0, 0)))
    bits = kit.material("bits", (.15, .6, 1), .1, coat=1, glow=.4)
    beads = [(kit.drop((0, 0, 0), .026, bits), random.choice((-1, 1)), random.uniform(.5, 1.45), random.random()) for _ in range(46)]
    move = kit.push_in(.12)

    def update(t, d):
        grow(t)
        slide(t)
        for o, side, z, phase in beads:                  # water creeping out through the clay
            k = (t * .45 + phase) % 1
            wide = (1 - ((z - 1) / 1.05) ** 2) ** .5
            o.location = (side * wide * (.84 + .2 * k), -.06, z)
            o.scale = (.026 * min(1, 6 * k, 6 * (1 - k)) + .001,) * 3
        move(t / d)
    return update


def deewar():
    scene.deewar()
    grow = growing(drops("water"), 1.2)
    slide = arrows(lambda o: Vector((.16, 0, .05)))
    steam = [(o, o.dimensions.x / 2, random.uniform(.2, 2.7), random.uniform(-.6, .2), random.random()) for o in drops("white")]
    move = kit.push_in(.1)

    def update(t, d):
        grow(t)
        slide(t)
        for o, size, z, y, phase in steam:
            k = (t * .4 + phase) % 1
            o.location = (.5 + 1.15 * k, y, z + .9 * k * k + .05 * sin(9 * k + phase * 6))
            o.scale = (.034 * (1 - k * .75) * min(1, 8 * k) + .001,) * 3
        move(t / d)
    return update


def chammach():
    scene.chammach()
    steam = [(o, random.uniform(-.3, .3), random.uniform(-.15, .15), random.random()) for o in drops("white")]
    sip, full = named("sip")[0], named("sip")[0].matrix_world.copy()
    inside = named("inside")
    colour = inside[0].data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    move = kit.push_in(.1)

    def update(t, d):
        for o, x, y, phase in steam:
            k = (t * .5 + phase) % 1
            o.location = (-.42 + x * (1 + k * .6) + .14 * sin(k * 7), -.4 + y, 2.5 + 1.2 * k)
            o.scale = (.02 * (1 - k * .7) * min(1, 8 * k) + .001,) * 3
        sip.matrix_world = full.copy()
        sip.scale = [s * (1 - .3 * t / d) for s in full.to_scale()]
        k = kit.ease(t, d * .45, 1.6)                    # the bottles turn a colder blue
        colour.default_value = (.3 - .28 * k, .62 - .3 * k, .95, 1)
        move(t / d)
    return update


def paint():
    scene.paint()
    skin = bpy.data.materials["clay"]
    edge = next(n for n in skin.node_tree.nodes if n.type == "MATH" and n.operation == "GREATER_THAN").inputs[1]
    beads = [(o, o.scale.copy()) for o in drops()]
    move = kit.push_in(.1)

    def update(t, d):
        at = 1.15 - 2.5 * kit.ease(t, .3, d * .75)       # the paint runs over the pot from right to left
        edge.default_value = at + .11
        for o, full in beads:
            o.scale = full * max(.001, min(1, (at - o.location.x) * 8))
        move(t / d)
    return update


if __name__ == "__main__":
    kit.animate({"01_matka": matka, "02_boondein": boondein, "03_kata_matka": kata_matka,
                 "04_deewar": deewar, "05_chammach": chammach, "06_paint": paint}, __file__)
