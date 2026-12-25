#!/usr/bin/env python3
"""The six pictures of the matka short, built from code. How to run: see tools/blender_kit.py"""
import math
import random
import sys
from math import cos, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import blender_kit as kit  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402

rad = math.radians

# the pot: outside and inside of its wall as (radius, height)
OUTSIDE = kit.curve([(0, -.86), (.42, -.82), (.78, -.6), (.99, -.2), (1.0, .12), (.84, .44), (.56, .64), (.385, .75),
                     (.36, .86), (.44, .96), (.49, 1.02)])
INSIDE = kit.curve([(.43, 1.02), (.35, .95), (.27, .86), (.29, .75), (.47, .57), (.74, .37), (.88, .1), (.87, -.18),
                    (.67, -.53), (.36, -.71), (0, -.75)])


def clay():
    return kit.textured(kit.material("clay", (.5, .18, .08), .82), (.44, .12, .045), (.72, .27, .11), 4, .12, 70, 7)


def cut_clay():
    return kit.textured(kit.material("cut", (.8, .4, .22), .9), (.62, .27, .13), (.86, .46, .27), 38, .5, 45)


def wood():
    return kit.textured(kit.material("wood", (.3, .15, .07), .6), (.22, .1, .04), (.42, .22, .1), 3, .2, 30)


def pot(skin, start=0, end=360):
    kit.lathe("pot", OUTSIDE + INSIDE, [skin, cut_clay()], start, end, solid=True)


def courtyard(lens):
    """Jodhpur-blue wall, sandstone floor, wooden stool, low sun."""
    kit.sky((.75, .88, 1), (1, .8, .6), .6)
    kit.raise_all(1.75)
    brown = wood()
    kit.lathe("ring", kit.curve([(.62, .86), (.74, .9), (.8, .99), (.72, 1.06), (.6, 1.04), (.55, .95), (.62, .86)]), [brown], solid=True)
    kit.lathe("stool", kit.curve([(0, .84), (.95, .84), (1.02, .8), (1.02, .72), (.95, .68), (0, .68)], 3), [brown])
    for a in (35, 145, 215, 325):
        kit.tube([(.72 * cos(rad(a)), .72 * sin(rad(a)), .7), (.88 * cos(rad(a)), .88 * sin(rad(a)), 0)], .07, brown)
    kit.box((0, 2.6, 3), (14, .2, 8), kit.textured(kit.material("wall", (.1, .35, .6), .95), (.05, .25, .5), (.16, .46, .72), 1.1, .5, 14))
    kit.box((0, -2, -.05), (14, 12, .1), kit.textured(kit.material("floor", (.7, .4, .22), .9), (.6, .33, .18), (.8, .5, .3), 2, .4, 20))
    kit.sun((48, -14, -38))
    kit.light((-4, -5, 4), (0, 0, 1.6), 220, 3, (.75, .88, 1))
    kit.camera((0, -7.4, 2.35), (0, 0, 1.62), lens)


def matka():
    skin = clay()
    pot(skin)
    kit.lathe("lid", kit.curve([(0, 1.13), (.08, 1.12), (.1, 1.08), (.3, 1.06), (.5, 1.03), (.5, 1.0), (.3, 1.0), (0, 1.0)]), [skin])
    courtyard(52)
    glass = kit.lathe("glass", kit.curve([(0, 0), (.17, 0), (.18, .02), (.215, .5), (.225, .52), (.21, .52), (.17, .03), (0, .03)], 4),
                      [kit.material("brass", (.95, .62, .2), .2, metal=1)])
    glass.location, glass.scale = (.78, -.62, 0), (1.15,) * 3


def boondein():
    """Macro: the pot is sweating, some drops run down."""
    water = kit.water_drop()
    kit.sky((.1, .6, .7), (.04, .4, .5), .7)
    pot(clay())
    wet = []
    for angle, z, size, tail in ((259, .02, .036, 9), (272.5, -.26, .042, 7), (286, .12, .034, 9), (250, -.36, .03, 6), (299, -.2, .038, 8)):
        wet += kit.drip(OUTSIDE, angle, z, size, tail, water)
    kit.sweat(OUTSIDE, 420, (210, 330), (-.8, .6), water, .006, .026, taken=wet)
    kit.light((2.6, -3.4, 2.6), (0, -1, 0), 260, 1.2)
    kit.light((-3.5, -2.5, .8), (0, -1, 0), 130, 1.6, (.6, .9, 1))
    kit.light((0, -2.6, -2.2), (0, -1, 0), 90, 2, (1, .93, .85))
    kit.camera((.34, -2.9, .1), (.04, -.95, -.02), 66, fstop=4)


def kata_matka():
    """The pot cut open: water inside, arrows through the wall."""
    water, blue = kit.water_drop((.12, .5, .95)), kit.material("blue", (.02, .42, 1), .25, coat=.6, glow=.35)
    kit.studio((.06, .52, .62))
    kit.sky((.6, .95, 1), (.4, .85, .95), .45)
    pot(clay(), 0, 180)
    level = .34
    body = [(0, level), (.80, level)] + [(r * .985, z) for r, z in INSIDE if z <= level and r <= .89]
    pool = kit.material("pool", (.03, .34, .75), .05, coat=1)
    kit.lathe("pool", body, [pool, pool], 0, 180, solid=True)
    for side in ((1, 4), (176, 179)):
        kit.sweat(OUTSIDE, 26, side, (-.72, .58), water, .02, .032)
    kit.raise_all(.95)
    kit.lathe("ring", kit.curve([(.5, .02), (.72, .04), (.8, .16), (.72, .27), (.56, .24), (.46, .12), (.5, .02)]), [wood()], solid=True)
    for z, k in ((1.35, 1), (.95, 1), (.55, .93)):
        for s in (-1, 1):
            kit.arrow([(s * .8 * k, -.1, z), (s * .97 * k, -.14, z), (s * 1.15 * k, -.16, z + .02)], .034, blue)
    kit.light((3.5, -5, 5), (0, 0, 1), 520, 2.2)
    kit.light((-4.5, -4, 2.5), (0, 0, 1), 230, 3, (.7, .95, 1))
    kit.light((0, 3, 4.5), (0, 0, 1), 260, 2, (1, .9, .75))
    kit.camera((0, -8.4, 2.15), (0, 0, .8), 58)


def deewar():
    """Macro of the wall: water | clay with channels | air. Red arrows carry the heat out."""
    water, blue = kit.water_drop((.12, .5, .95)), kit.material("blue", (.02, .42, 1), .25, coat=.6, glow=.35)
    red, white = kit.material("red", (1, .09, .03), .35, glow=.9), kit.material("white", (1, 1, 1), .4, glow=.35)
    kit.studio((.05, .5, .62))
    kit.sky((.6, .95, 1), (.4, .85, .95), .45)
    kit.box((0, 0, 2.4), (.9, 1.1, 5.6), cut_clay(), .02)
    kit.box((-2.45, .02, 2.4), (3.98, 1.04, 5.6), kit.material("pool", (.03, .34, .75), .05, coat=1))
    for i in range(8):
        z = .35 + i * .36 + random.uniform(-.05, .05)
        middle = [(-.46 + .92 * k / 7, -.557, z + random.uniform(-.1, .1)) for k in range(1, 7)]
        kit.tube([(-.46, -.555, z)] + middle + [(.46, -.557, z - .02)], .032, blue)
        for y in (-.5, -.2, .12, .4):
            kit.drop((.46, y + random.uniform(-.06, .06), z + random.uniform(-.1, .06)), random.uniform(.05, .1), water, (1, 0, 0), .75, 1.15)
    for _ in range(70):
        t = random.random()
        kit.drop((.62 + t + random.uniform(-.1, .1), random.uniform(-.6, .2), .3 + random.random() * 2.9 + t * .7), .012 + .022 * (1 - t), white)
    for z in (.62, 1.5, 2.4):
        kit.arrow([(-.95, -.75, z), (.05, -.8, z + .02), (.62, -.78, z + .12), (.93, -.75, z + .34)], .045, red)
    kit.light((3.5, -5, 5), (0, 0, 1.6), 520, 2)
    kit.light((-4.5, -4, 2.5), (0, 0, 1.6), 260, 3, (.7, .95, 1))
    kit.light((3, 3, 3), (0, 0, 1.6), 200, 2)
    kit.camera((.1, -8.8, 1.9), (.1, 0, 1.5), 62)


def chammach():
    """One spoon of water rising as vapour, three litre bottles below."""
    steel, white = kit.material("steel", (.85, .87, .9), .16, metal=1), kit.material("white", (1, 1, 1), .4, glow=.35)
    kit.studio((.98, .62, .16), glow=.3)
    kit.sky((1, .93, .75), (1, .85, .6), .5)
    bottle = kit.curve([(0, 0), (.3, 0), (.36, .05), (.36, .9), (.33, 1.05), (.16, 1.3), (.13, 1.38), (.13, 1.55), (.15, 1.56), (.15, 1.62)], 6)
    plastic, paper = kit.material("plastic", (.9, .97, 1), .05, alpha=.22, coat=1), kit.material("paper", (1, 1, 1), .6)
    cap, ink = kit.material("cap", (.02, .3, .85), .35), kit.material("ink", (.02, .12, .4), .5)
    inside = kit.material("inside", (.08, .5, .95), .08, alpha=.92)
    for x, y in ((-.86, .75), (0, .95), (.86, .75)):
        parts = [kit.lathe("bottle", bottle, [plastic]),
                 kit.lathe("inside", [(0, .03)] + [(r * .93, z + .02) for r, z in bottle if z < 1.12] + [(0, 1.13)], [inside]),
                 kit.lathe("cap", [(0, 1.68), (.17, 1.68), (.17, 1.5), (0, 1.5)], [cap]),
                 kit.lathe("paper", [(.368, .32), (.368, .72)], [paper])]
        for o in parts:
            o.location = (x, y, 0)
        kit.label("1 L", (x, y - .375, .52), .24, ink)
    # spoon: long side to the right, tipped towards the camera so the water shows
    turn = Matrix.Rotation(rad(24), 4, "X") @ Matrix.Rotation(rad(-80), 4, "Z") @ Matrix.Rotation(rad(5), 4, "X")
    place = Matrix.Translation((-.42, -.35, 2.42)) @ turn @ Matrix.Diagonal((1.25, 1.7, 1.3, 1))
    bowl = kit.lathe("bowl", kit.curve([(0, -.16), (.2, -.13), (.33, -.04), (.37, .03), (.355, .035), (.31, -.03), (.19, -.11), (0, -.14)], 5), [steel])
    sip = kit.lathe("sip", kit.curve([(0, .06), (.2, .055), (.32, .03), (.335, .0), (.18, -.1), (0, -.13)], 5),
                    [kit.material("sip", (.05, .45, .95), .03, coat=1)])
    bowl.matrix_world = sip.matrix_world = place
    neck = place @ Vector((0, .355, .02))
    handle = kit.tube([(0, 0, 0), (.22, .02, .05), (.6, .06, .16), (1.1, .1, .17), (2, .15, .1)], .085, steel, (.75, .6, .7, .9, 1.1))
    handle.location, handle.scale = neck, (1, 1, .55)
    for _ in range(150):
        q = random.random() ** 1.3
        kit.drop((-.42 + random.uniform(-.3, .3) * (1 + q * .5) + .16 * sin(q * 7), -.4 + random.uniform(-.15, .15), 2.55 + q * 1.15),
                 .007 + .009 * (1 - q), white)
    kit.light((3, -5, 5.5), (0, 0, .8), 560, 2.4)
    kit.light((-4.5, -3.5, 3), (0, 0, .8), 240, 3, (1, .95, .85))
    kit.light((0, 4, 4), (0, 0, 1), 260, 2.5)
    kit.camera((0, -9.2, 2.7), (0, 0, 1.45), 58)


def paint():
    """Half raw clay and sweating, half painted and dry."""
    skin = clay()
    kit.split_paint(skin, (.78, .015, .2))
    pot(skin)
    kit.sweat(OUTSIDE, 210, (178, 275), (-.75, .62), kit.water_drop(), .014, .034, keep=lambda p: p.x < -.08)
    courtyard(62)


if __name__ == "__main__":
    kit.main({"01_matka": matka, "02_boondein": boondein, "03_kata_matka": kata_matka,
              "04_deewar": deewar, "05_chammach": chammach, "06_paint": paint}, __file__)
