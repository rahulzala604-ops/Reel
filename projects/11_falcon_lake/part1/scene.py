"""Falcon Lake part 1: cold open + chapter 1, on the supplied voiceover. Reuses the pilot's painted panels
and adds new ones. All pictures are original, drawn in code; documents are marked RECREATION."""
import importlib.util, math, pathlib
import numpy as np
import skia
from engine import (BigText, Film, GeoMap, Item, MapPin, PaperDoc, PenMark, Route, Stamp, StringLine, draw_text, clamp,
                    ease_in_out, ease_out_cubic, paint, ramp)
_s = importlib.util.spec_from_file_location("pilot", pathlib.Path(__file__).resolve().parent.parent / "scene.py")
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
Panel, lin, rad, poly, pines, PW, PH, C = P.Panel, P.lin, P.rad, P.poly, P.pines, P.PW, P.PH, skia.Color


def vig(c, a=170):
    c.drawPaint(rad(0, 0, 3000, [C(0, 0, 0, 0), C(0, 0, 0, 0), C(0, 0, 0, a)], [0, .5, 1]))


def glow(c, x, y, r, rgb, a):
    c.drawCircle(x, y, r, rad(x, y, r, [C(*rgb, int(255 * clamp(a))), C(*rgb, 0)], add=True))


def head(c, cap=True):
    """Blank mannequin head, neck at (0, 380)."""
    c.drawRect(skia.Rect.MakeLTRB(-105, 180, 105, 400), lin(-105, 0, 105, 0, [C(190, 160, 140), C(104, 98, 92)]))
    hd = skia.Path(); hd.moveTo(-232, -120); hd.cubicTo(-240, 130, -130, 292, 0, 292); hd.cubicTo(130, 292, 240, 130, 232, -120); hd.cubicTo(200, -380, -200, -380, -232, -120); hd.close()
    c.drawPath(hd, rad(-70, -20, 460, [C(236, 224, 204), C(190, 178, 160), C(88, 84, 80)], [0, .5, 1]))
    if cap:
        cp = skia.Path(); cp.moveTo(-256, -110); cp.cubicTo(-290, -470, 290, -470, 256, -110); cp.cubicTo(120, -160, -120, -160, -256, -110); cp.close()
        c.drawPath(cp, lin(-256, 0, 256, 0, [C(120, 92, 66), C(84, 74, 60), C(38, 36, 34)], [0, .4, 1]))
        br = skia.Path(); br.moveTo(-262, -112); br.cubicTo(-120, -172, 120, -172, 262, -112); br.cubicTo(180, -30, -180, -30, -262, -112); br.close()
        c.drawPath(br, paint((44, 38, 32)))


def flame(c, x, y, h, t, ph):
    for k, rgb in ((1, (226, 62, 16)), (.68, (255, 138, 30)), (.36, (255, 226, 130))):
        H = h * k * (1 + .16 * math.sin(t * 11 + ph)); w = h * .3 * k; s = w * .7 * math.sin(t * 7 + ph)
        p = skia.Path(); p.moveTo(x - w, y); p.cubicTo(x - w * 1.3, y - H * .5, x + s - w * .3, y - H * .6, x + s, y - H); p.cubicTo(x + s + w * .2, y - H * .55, x + w * 1.4, y - H * .45, x + w, y); p.close()
        c.drawPath(p, paint(rgb, .92, blur=5))


def shirt_fire(t0):
    tr = pines(31, 200, 700, 1400, 230)

    def draw(c, res, t):
        c.drawPaint(lin(0, -PH / 2, 0, 500, [C(12, 24, 30), C(54, 62, 60), C(112, 76, 54)])); c.drawPath(tr, paint((17, 28, 30)))
        c.drawPath(poly([(-2400, 260), (2400, 210), (2400, 1400), (-2400, 1400)]), lin(0, 220, 0, 1300, [C(58, 46, 36), C(14, 14, 14)]))
        glow(c, 450, 620, 1900, (255, 110, 30), .5 + .07 * math.sin(t * 13))
        s = skia.Path(); s.moveTo(-150, 640); s.cubicTo(-80, 500, 180, 560, 330, 500); s.cubicTo(520, 440, 700, 560, 950, 540); s.lineTo(1130, 690); s.lineTo(900, 740); s.cubicTo(800, 850, 250, 860, 60, 790); s.lineTo(-190, 800); s.close()
        c.drawPath(s, lin(0, 480, 0, 860, [C(158, 60, 44), C(60, 22, 20)]))
        for i in range(5):
            c.drawLine(40 + i * 190, 560, 0 + i * 195, 800, paint((40, 16, 14), .6, stroke=16)); c.drawLine(-60, 600 + i * 50, 950, 580 + i * 52, paint((36, 24, 22), .35, stroke=9))
        for i, (x, h) in enumerate(((60, 330), (260, 520), (470, 660), (680, 480), (870, 300))):
            flame(c, x, 640 + 30 * math.sin(i), h, t, i * 1.7)
        r = np.random.default_rng(2)
        for i in range(50):
            k = (t * r.uniform(.25, .6) + r.random()) % 1; x = 450 + r.uniform(-500, 500)
            c.drawCircle(x + 90 * math.sin(t + i), 560 - 1500 * k, 9 * (1 - k) + 3, paint((255, 176, 70), .9 * (1 - k)))
        # the man on his knees, seen from the side
        c.save(); c.translate(-1130, 330 + 8 * math.sin(t * 5)); c.rotate(6)
        body = skia.Path(); body.moveTo(-60, 0); body.cubicTo(-330, 60, -400, 430, -330, 760); body.lineTo(-520, 900); body.lineTo(330, 900); body.lineTo(250, 700); body.cubicTo(180, 520, 270, 150, 130, 20); body.close()
        c.drawPath(body, lin(-400, 0, 300, 0, [C(14, 17, 18), C(52, 40, 34), C(210, 128, 78)], [0, .6, 1]))
        arm = paint((92, 60, 44), stroke=110); c.drawLine(60, 180, 330, 480, arm); c.drawLine(330, 480, 430, 860, arm)
        c.drawOval(skia.Rect.MakeLTRB(-90, -300, 180, 50), lin(-90, 0, 180, 0, [C(70, 62, 56), C(236, 178, 130)])); c.restore(); vig(c)
    return draw


def torso(t0):
    r = np.random.default_rng(12)
    marks = [(r.uniform(-250, 300), r.uniform(-40, 420), r.uniform(28, 58), r.uniform(.6, 1.5), r.uniform(0, 90)) for _ in range(13)]

    def draw(c, res, t):
        c.drawPaint(lin(-2300, 0, 2300, 0, [C(16, 24, 32), C(48, 62, 72), C(14, 20, 26)]))
        c.drawPaint(rad(-500, -500, 2200, [C(190, 210, 214, 110), C(120, 150, 160, 0)], add=True))
        b = skia.Path(); b.moveTo(-640, -1400); b.cubicTo(-700, -500, -470, -200, -490, 240); b.cubicTo(-500, 700, -600, 900, -640, 1400); b.lineTo(640, 1400); b.cubicTo(600, 900, 500, 700, 490, 240); b.cubicTo(470, -200, 700, -500, 640, -1400); b.close()
        c.drawPath(b, lin(-640, 0, 640, 0, [C(120, 116, 110), C(226, 212, 192), C(206, 190, 170), C(84, 82, 82)], [0, .32, .6, 1]))
        c.drawLine(0, -1300, 0, 330, paint((120, 104, 92), .35, stroke=18, blur=10)); c.drawOval(skia.Rect.MakeLTRB(-26, 470, 26, 530), paint((96, 80, 70), .8, blur=6))
        for sx in (-1, 1):
            c.drawPath(poly([(sx * 640, -1400), (sx * 330, -1400), (sx * 380, -500), (sx * 440, 200), (sx * 560, 1400), (sx * 1150, 1400), (sx * 1000, -1400)]), paint((66, 32, 28)))
        q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(-640, 860, 640, 1400)); c.drawPath(q, paint((36, 42, 50))); c.drawLine(-600, 870, 600, 870, paint((20, 18, 16), stroke=80))
        c.drawOval(skia.Rect.MakeLTRB(-380, -140, 430, 540), paint((205, 80, 56), .32, blur=70))
        u = ramp(t, t0, 1.8)
        for i, (x, y, rr, sq, a) in enumerate(marks):
            k = ease_out_cubic(clamp(u * 2 - i / 13))
            c.save(); c.translate(x, y); c.rotate(a); c.scale(1, sq)
            c.drawCircle(0, 0, rr * 1.35, paint((190, 52, 34), .65 * k, blur=12)); c.drawCircle(0, 0, rr * .75, paint((92, 24, 16), .85 * k, blur=6)); c.restore()
        vig(c, 200)
    return draw


def mechanic(t0):
    def draw(c, res, t):
        c.drawPaint(lin(0, -PH / 2, 0, PH / 2, [C(48, 38, 30), C(150, 100, 58), C(40, 28, 22)]))
        for i in range(5):
            x = -2000 + i * 960; c.drawRect(skia.Rect.MakeXYWH(x, -1100, 560, 900), lin(0, -1100, 0, -200, [C(255, 226, 170), C(206, 146, 84)]))
            for k in range(1, 4):
                c.drawLine(x + k * 140, -1100, x + k * 140, -200, paint((56, 42, 32), stroke=16))
            c.drawLine(x, -650, x + 560, -650, paint((56, 42, 32), stroke=16))
        for (x, y, R, d) in ((-1500, 420, 520, 1), (-800, 780, 330, -1.6), (1650, 500, 600, .8)):
            c.save(); c.translate(x, y); c.rotate(t * 14 * d); g = skia.Path(); n = int(R / 28)
            for i in range(n):
                a = 2 * math.pi * i / n; w = math.pi / n * .55
                for k, (rr, aa) in enumerate(((R * .84, a - w * 1.5), (R, a - w), (R, a + w), (R * .84, a + w * 1.5))):
                    (g.moveTo if i == k == 0 else g.lineTo)(rr * math.cos(aa), rr * math.sin(aa))
            g.close(); c.drawPath(g, lin(-R, -R, R, R, [C(104, 84, 64), C(30, 24, 22)])); c.drawCircle(0, 0, R * .5, paint((26, 20, 18))); c.drawCircle(0, 0, R * .2, paint((92, 74, 56))); c.restore()
        c.save(); c.translate(150, 40 + 5 * math.sin(t * 1.2)); c.scale(1.5, 1.5)
        b = skia.Path(); b.moveTo(-660, 900); b.cubicTo(-640, 480, -540, 400, -170, 330); b.lineTo(170, 330); b.cubicTo(540, 400, 640, 480, 660, 900); b.close()
        c.drawPath(b, lin(-660, 0, 660, 0, [C(134, 146, 150), C(66, 84, 98), C(26, 34, 42)]))
        for s in (-1, 1):
            c.drawLine(s * 200, 340, s * 230, 900, paint((38, 46, 54), stroke=90)); c.drawCircle(s * 226, 640, 22, paint((206, 176, 96)))
        head(c); c.restore()
        r = np.random.default_rng(5)
        for i in range(26):
            k = (t * .9 + r.random()) % 1; a = r.uniform(-2.6, -.5); c.drawCircle(-1100 + 700 * k * math.cos(a), 620 + 700 * k * math.sin(a) + 500 * k * k, 8, paint((255, 206, 120), 1 - k))
        vig(c)
    return draw


def plant(t0):
    def draw(c, res, t):
        c.drawPaint(lin(0, -PH / 2, 0, 600, [C(70, 92, 104), C(196, 172, 138), C(236, 196, 138)]))
        c.drawCircle(1100, -200, 210, paint((255, 236, 190), .95, blur=20)); r = np.random.default_rng(8)
        for lay, col, base in ((0, (138, 134, 122), 420), (1, (86, 88, 86), 560)):
            x = -2400
            while x < 2400:
                w = r.uniform(160, 420); h = r.uniform(180, 620); c.drawRect(skia.Rect.MakeLTRB(x, base - h, x + w, 1400), paint(col))
                if lay:
                    for a in range(int(w // 80)):
                        for b in range(int(h // 90)):
                            if r.random() > .45: c.drawRect(skia.Rect.MakeXYWH(x + 25 + a * 80, base - h + 30 + b * 90, 34, 46), paint((250, 214, 140), .75))
                x += w + r.uniform(0, 60)
        for x, w, h in ((-1500, 170, 1300), (-1180, 170, 1500), (-820, 150, 1180)):
            c.drawPath(poly([(x - w / 2, 700), (x - w * .36, 700 - h), (x + w * .36, 700 - h), (x + w / 2, 700)]), lin(x - w / 2, 0, x + w / 2, 0, [C(126, 100, 84), C(40, 38, 40)]))
            c.drawRect(skia.Rect.MakeLTRB(x - w * .4, 760 - h, x + w * .4, 820 - h), paint((168, 56, 40)))
            for i in range(9):
                k = (t * .13 + i / 9) % 1; c.drawCircle(x + 900 * k + 40 * math.sin(i), 640 - h - 420 * k, 70 + 260 * k, paint((214, 200, 184), .38 * (1 - k), blur=40))
        for i in range(4):
            x = -300 + i * 400; c.drawRect(skia.Rect.MakeLTRB(x, 0, x + 340, 800), lin(x, 0, x + 340, 0, [C(178, 168, 150), C(70, 68, 68)])); c.drawOval(skia.Rect.MakeLTRB(x, -60, x + 340, 60), paint((190, 182, 166)))
        c.drawRect(skia.Rect.MakeLTRB(-2400, 700, 2400, 1400), paint((26, 27, 30)))
        draw_text(c, res, "INLAND CEMENT", 480, 600, 210, "cond", (52, 40, 34), .9, .06, "center"); vig(c)
    return draw


def quartz(t0):
    r = np.random.default_rng(17); fac = [(r.uniform(-2300, 2300), r.uniform(-1300, 1300), r.uniform(260, 640), r.uniform(0, 6), r.uniform(.7, 1.25)) for _ in range(70)]
    sp = [(r.uniform(0, 1), r.uniform(-80, 80), r.uniform(0, 6)) for _ in range(30)]
    vein = [(-2400, 700), (-1500, 330), (-900, 420), (-200, -20), (500, 60), (1200, -420), (2400, -760)]

    raw = vein; vein = []
    for i in range(61):                                   # smooth the seam, then roughen its edges
        k = i / 60 * (len(raw) - 1); a = min(int(k), len(raw) - 2); q = k - a; q = q * q * (3 - 2 * q)
        vein.append((raw[a][0] + (raw[a + 1][0] - raw[a][0]) * (k - a), raw[a][1] + (raw[a + 1][1] - raw[a][1]) * q + r.uniform(-22, 22)))
    jag = r.uniform(-34, 60, (2, 61))

    def at(k):
        k *= len(vein) - 1; i = min(int(k), len(vein) - 2); f = k - i; return tuple(vein[i][j] + (vein[i + 1][j] - vein[i][j]) * f for j in (0, 1))

    def draw(c, res, t):
        c.drawPaint(paint((50, 52, 54)))
        for x, y, R, a, b in fac:
            v = int(46 + 34 * b); c.drawPath(poly([(x + R * math.cos(a + k * 1.26) * (1 + .3 * math.sin(k * 5 + a)), y + R * math.sin(a + k * 1.26)) for k in range(5)]), lin(x - R, y - R, x + R, y + R, [C(v + 34, v + 30, v + 24, 210), C(v - 20, v - 18, v - 14, 210)]))
        up = vein; pth = poly([(x, y - 105 - 50 * math.sin(i * .23) - jag[0][i]) for i, (x, y) in enumerate(up)] + [(x, y + 100 + 55 * math.cos(i * .31) + jag[1][i]) for i, (x, y) in enumerate(up)][::-1])
        c.drawPath(pth, paint((226, 226, 214), .5, blur=40)); c.drawPath(pth, lin(-2300, 0, 2300, 0, [C(222, 216, 200), C(250, 248, 240), C(196, 202, 206), C(244, 240, 226)]))
        for i in range(24):
            x, y = at((i + .5) / 24); c.drawLine(x - 60, y - 80, x + 50, y + 90, paint((150, 150, 146), .6, stroke=8))
        for k, d, ph in sp:
            x, y = at(k); s = max(0, math.sin(t * 2.6 + ph)) ** 6
            if s > .02:
                for a, b in ((1, 0), (0, 1)): c.drawLine(x - 90 * s * a, y + d - 90 * s * b, x + 90 * s * a, y + d + 90 * s * b, paint((255, 255, 246), s, stroke=9))
                glow(c, x, y + d, 150, (255, 246, 214), .7 * s)
        sw = max(0, math.sin(t * 3.4)); c.save(); c.translate(1150, 640); c.rotate(-34 - 20 * sw)       # prospector's hammer
        c.drawRoundRect(skia.Rect.MakeXYWH(-60, -40, 1500, 105), 50, 50, lin(0, -40, 0, 65, [C(176, 124, 74), C(84, 52, 30)]))
        c.drawPath(poly([(-190, -330), (-20, -350), (40, -120), (60, 150), (10, 380), (-50, 380), (-190, 120)]), lin(-190, 0, 60, 0, [C(196, 200, 202), C(78, 84, 88)])); c.restore(); vig(c, 200)
    return draw


def trail(t0, dawn=True):
    a, b, n = pines(41, 260, 600, 1100, 170), pines(43, 470, 900, 1600, 330), pines(44, 1500, 2300, 3000, 380, -2350, -1500)
    n2 = pines(47, 1500, 2300, 3000, 380, 1650, 2450)

    def draw(c, res, t):
        c.drawPaint(lin(0, -PH / 2, 0, 500, [C(58, 78, 98), C(214, 152, 116), C(255, 214, 150)])); c.drawCircle(120, 20, 190, paint((255, 244, 206), 1, blur=16)); glow(c, 120, 20, 1700, (255, 196, 120), .6)
        c.drawPath(a, paint((112, 96, 92))); c.drawPaint(lin(0, -200, 0, 500, [C(255, 210, 160, 0), C(255, 206, 156, 130)])); c.drawPath(b, paint((44, 52, 52)))
        c.drawPath(poly([(-2400, 480), (2400, 440), (2400, 1400), (-2400, 1400)]), lin(0, 440, 0, 1300, [C(74, 66, 50), C(16, 18, 18)]))
        c.drawPath(poly([(40, 470), (190, 470), (760, 1400), (-900, 1400)]), lin(0, 470, 0, 1300, [C(220, 176, 122), C(84, 66, 50)]))
        for i in range(7):
            an = -1.2 + i * .38; c.drawPath(poly([(120, 20), (120 + 3000 * math.sin(an), 20 + 3000 * math.cos(an)), (120 + 3000 * math.sin(an + .1), 20 + 3000 * math.cos(an + .1))]), paint((255, 220, 160), .06 + .02 * math.sin(t + i)))
        k = clamp((t - t0) / 12); s = 1.15 - .5 * k; st = math.sin(t * 5.2)
        c.save(); c.translate(-90 + 150 * k, 1010 - 330 * k + 10 * abs(st)); c.scale(s, s)          # walking away, pack on his back
        for q in (-1, 1): c.drawLine(q * 55, 60, q * 70 + q * 26 * st, 440 - 40 * max(0, q * st), paint((22, 24, 26), stroke=100))
        c.drawRoundRect(skia.Rect.MakeLTRB(-170, -390, 170, 130), 90, 90, paint((36, 40, 40))); c.drawRoundRect(skia.Rect.MakeLTRB(-150, -350, 150, 60), 60, 60, lin(-150, 0, 150, 0, [C(98, 76, 48), C(154, 112, 66), C(64, 48, 34)]))
        c.drawRect(skia.Rect.MakeLTRB(-150, -200, 150, -170), paint((40, 30, 24))); c.drawLine(110, -420, 230, 120, paint((120, 84, 52), stroke=28)); c.drawLine(50, -430, 190, -470, paint((150, 154, 156), stroke=46))
        c.drawOval(skia.Rect.MakeLTRB(-100, -600, 100, -370), paint((120, 92, 74))); c.drawOval(skia.Rect.MakeLTRB(-112, -625, 112, -470), paint((70, 60, 48))); c.restore()
        c.drawPath(n, paint((14, 20, 22))); c.drawPath(n2, paint((14, 20, 22))); vig(c)
    return draw


def motel(dawn):
    tr = pines(51 + dawn, 380, 600, 1300, 220); r = np.random.default_rng(3); st = [(r.uniform(-2300, 2300), r.uniform(-1290, -200), r.uniform(3, 8), r.uniform(0, 6)) for _ in range(130)]

    def draw(c, res, t):
        if dawn: c.drawPaint(lin(0, -PH / 2, 0, 500, [C(46, 62, 92), C(150, 116, 128), C(246, 176, 128)]))
        else:
            c.drawPaint(lin(0, -PH / 2, 0, 500, [C(8, 12, 28), C(24, 36, 62), C(58, 62, 84)]))
            for x, y, R, p in st: c.drawCircle(x, y, R, paint((236, 236, 250), .5 + .4 * math.sin(t * 2 + p)))
        c.drawPath(tr, paint((34, 38, 52) if dawn else (9, 16, 24))); c.drawRect(skia.Rect.MakeLTRB(-2400, 640, 2400, 1400), lin(0, 640, 0, 1300, [C(60, 56, 60), C(18, 18, 22)]))
        c.drawRect(skia.Rect.MakeLTRB(-1000, 60, 2100, 680), lin(0, 60, 0, 680, [C(120, 88, 76), C(66, 48, 46)] if dawn else [C(70, 48, 44), C(38, 28, 30)])); c.drawPath(poly([(-1120, 80), (-960, -90), (2060, -90), (2220, 80)]), paint((40, 36, 42)))
        for i in range(4):
            x = -860 + i * 740; on = (not dawn) and i in (1, 2, 3); c.drawRect(skia.Rect.MakeXYWH(x, 210, 180, 460), paint((52, 74, 74)))
            c.drawRect(skia.Rect.MakeXYWH(x + 250, 220, 300, 230), paint((255, 206, 120) if on else (56, 62, 80))); c.drawLine(x + 400, 220, x + 400, 450, paint((40, 32, 32), stroke=12))
            if on: glow(c, x + 400, 340, 520, (255, 180, 90), .42)
        c.drawRect(skia.Rect.MakeLTRB(-1690, -560, -1640, 700), paint((30, 30, 34))); c.drawRect(skia.Rect.MakeLTRB(-1420, -560, -1370, 700), paint((30, 30, 34)))
        fl = .35 if dawn else (.35 if math.sin(t * 17) > .93 else 1.0)
        c.drawRoundRect(skia.Rect.MakeLTRB(-2060, -930, -1000, -430), 50, 50, paint((26, 26, 36))); c.drawRoundRect(skia.Rect.MakeLTRB(-2030, -900, -1030, -460), 40, 40, paint((255, 84, 60), fl, stroke=14)); glow(c, -1530, -680, 1100, (255, 60, 50), .45 * fl)
        draw_text(c, res, "MOTEL", -1530, -590, 300, "cond", (255, 190, 170) if not dawn else (180, 120, 110), 1, .1, "center")
        c.save(); c.translate(900, 850); c.drawOval(skia.Rect.MakeLTRB(-560, 90, 560, 170), paint((0, 0, 0), .5, blur=20))
        car = skia.Path(); car.moveTo(-540, 90); car.lineTo(-560, -20); car.lineTo(-280, -60); car.lineTo(-170, -210); car.lineTo(200, -210); car.lineTo(330, -60); car.lineTo(550, -30); car.lineTo(560, 90); car.close()
        c.drawPath(car, lin(0, -210, 0, 100, [C(108, 140, 146), C(34, 48, 56)])); c.drawPath(poly([(-230, -65), (-145, -185), (180, -185), (275, -65)]), paint((20, 28, 36)))
        for x in (-330, 330): c.drawCircle(x, 100, 92, paint((12, 12, 14))); c.drawCircle(x, 100, 44, paint((150, 154, 156)))
        c.restore(); vig(c)
    return draw


def bar(t0):
    r = np.random.default_rng(9); bk = [(x, r.uniform(200, 340), r.integers(0, 4)) for x in range(-2250, 2300, 150)]; cols = [(96, 60, 30), (40, 84, 60), (120, 44, 34), (150, 120, 60)]

    def draw(c, res, t):
        c.drawPaint(lin(0, -PH / 2, 0, 700, [C(34, 20, 16), C(86, 46, 28)]))
        for sy in (-620, -120):
            c.drawRect(skia.Rect.MakeLTRB(-2400, sy, 2400, sy + 36), paint((30, 18, 14)))
            for x, h, k in bk:
                c.drawRoundRect(skia.Rect.MakeXYWH(x, sy - h, 92, h), 22, 22, paint(cols[(k + (sy > -300)) % 4], .8)); c.drawRect(skia.Rect.MakeXYWH(x + 30, sy - h - 80, 32, 90), paint(cols[(k + (sy > -300)) % 4], .8)); c.drawLine(x + 18, sy - h + 40, x + 18, sy - 30, paint((255, 220, 160), .4, stroke=8))
        for x in (-1300, 200, 1700): c.drawLine(x, -1300, x, -960, paint((14, 10, 10), stroke=14)); c.drawPath(poly([(x - 170, -860), (x - 60, -970), (x + 60, -970), (x + 170, -860)]), paint((36, 84, 66))); glow(c, x, -830, 1300, (255, 190, 100), .42)
        c.drawRect(skia.Rect.MakeLTRB(-2400, 620, 2400, 1400), lin(0, 620, 0, 1300, [C(150, 88, 46), C(38, 22, 16)])); c.drawRect(skia.Rect.MakeLTRB(-2400, 610, 2400, 640), paint((226, 156, 92), .8))
        for i, x in enumerate((-900, -330, 1050, 1420)):                      # empties appear one by one
            k = ease_out_cubic(ramp(t, t0 + i * .5, .35))
            if k <= 0: continue
            y = 760; c.save(); c.translate(x, y); p = skia.Path(); p.moveTo(-95, 0); p.lineTo(-95, -430); p.cubicTo(-95, -540, -38, -560, -38, -640); p.lineTo(-38, -780); p.lineTo(38, -780); p.lineTo(38, -640); p.cubicTo(38, -560, 95, -540, 95, -430); p.lineTo(95, 0); p.close()
            c.drawPath(p, lin(-95, 0, 95, 0, [C(196, 116, 44, int(250 * k)), C(110, 56, 22, int(250 * k)), C(52, 26, 14, int(250 * k))])); c.drawRect(skia.Rect.MakeLTRB(-95, -360, 95, -160), paint((232, 218, 186), k)); draw_text(c, res, "BEER", 0, -225, 84, "cond", (140, 40, 28), k, .04, "center"); c.drawLine(-66, -420, -66, -30, paint((255, 226, 170), .5 * k, stroke=10)); c.restore()
        c.save(); c.translate(330, 790); g = [(-190, -520), (190, -520), (160, 0), (-160, 0)]; c.drawPath(poly(g), lin(0, -430, 0, 0, [C(255, 196, 70), C(214, 124, 24)])); glow(c, 0, -250, 520, (255, 170, 50), .35)
        for i in range(16):
            k = (t * .35 + r.random() * 0 + i * .37) % 1; c.drawCircle(-120 + (i * 53) % 240, -20 - 400 * k, 8, paint((255, 240, 190), .7))
        for i in range(8): c.drawCircle(-175 + i * 50, -520 - 18 * math.sin(i * 2), 62, paint((255, 248, 230)))
        c.drawLine(205, -400, 300, -360, paint((240, 216, 170), .6, stroke=30)); c.drawLine(300, -360, 290, -160, paint((240, 216, 170), .6, stroke=30)); c.drawLine(290, -160, 180, -110, paint((240, 216, 170), .6, stroke=30)); c.restore(); vig(c, 200)
    return draw


def build_film(doc):
    L, E = doc.L, doc.E
    f = Film(doc.duration, fps=24, look="wall"); f.fade_out = 1.8
    X = lambda i: i * 5300
    A, B, D, T_ = (X(0), 0), (X(1), 60), (X(2), -40), (X(3), 40)
    M, MAPC, F_ = (X(1) + 1700, 3500), (X(3), 3500), (X(0), 7000)
    WD, G, H = (X(1), 7000), (X(2), 7050), (X(3), 6980)
    N, BR, QT, DW, FO = (X(0), 10200), (X(1), 10240), (X(2), 10200), (X(3), 10180), (X(3) + 4700, 7000)
    craft = L(5) + .2
    fo = P.forest(dict(geese=L(3), craft=craft, voice=L(6) + .9))
    cu = P.closeup(dict(touch=L(8) + 1.6, melt=L(9) + .5, gas=E(10) - 3.6))
    pans = [(A, -.5, fo), (B, .7, cu), (D, -.6, shirt_fire(0)), (T_, .5, torso(E(12) - 2.3)), (M, .5, mechanic(0)), (F_, -.6, plant(0)), (G, .6, quartz(0)),
            (H, -.5, trail(L(25))), (N, .5, motel(0)), (BR, -.6, bar(L(28) + 2.4)), (DW, .6, motel(1))]
    for p, rot, fn in pans: f.add(Panel(*p, 1, rot, fn))
    dawn_walk = (X(2), 13300); f.add(Panel(*dawn_walk, 1, -.5, trail(L(32) - 1)))

    # who investigated: three files, one per spoken word
    docs = []
    d16 = E(16) - L(16)
    for i, (h1, h2, k) in enumerate((("RCMP", "POLICE", .1), ("R.C.A.F.", "FAUJ / VAYU SENA", .27), ("HOSPITAL", "DOCTOR", .42))):
        docs.append(f.add(PaperDoc(-1750 + i * 1900, 3500, 1600, 2150, (-1.5, .8, -.7)[i], t_in=L(16) + d16 * k, header=((h1, 260, "cond"), (h2, 96, "mono")), rows=13, seed=30 + i)))
    f.add(StringLine((-1750, 2500), (150, 2500), L(16) + d16 * .5, persist=True, sfx=False)); f.add(StringLine((150, 2500), (2050, 2500), L(16) + d16 * .6, persist=True, sfx=False))
    f.add(BigText("SABSE BADA SAWAAL", 150, 3500, 480, L(15) + .1, t_out=L(16) - .25, rgb=(222, 176, 52)))
    f.add(Stamp("UNSOLVED?", 150, 3620, 560, -9, t_in=L(17) + .75))

    f.add(BigText("STEFAN MICHALAK", M[0] + 130, M[1] + 790, 280, t_in=E(20) - 1.7, bar=(168, 28, 24), bar_h=1.0, z=60, hit=.4))
    gm = f.add(GeoMap(doc.map("world"), 1700, origin=(MAPC[0], MAPC[1])))
    pl, wi = gm.place("Poland"), gm.place("Winnipeg")
    f.add(MapPin(*pl, "POLAND", t_in=L(21) + .1, label_size=80, label_side="left", size=1.7)); f.add(Route(pl, wi, t_in=L(21) + .7, dur=1.6, bend=.22, width=22))
    f.add(MapPin(*wi, "WINNIPEG", t_in=L(21) + 2.2, label_size=80, size=1.7))
    d23 = E(23) - L(23); w0 = L(23)
    f.add(BigText("UMAR: 50", WD[0], WD[1] - 720, 380, w0 + .1, rgb=(222, 176, 52)))
    f.add(BigText("SCIENTIST", WD[0], WD[1] - 180, 480, w0 + d23 * .33, type_on=.35)); f.add(PenMark("strike", WD[0], WD[1] - 340, 2300, 60, t_in=w0 + d23 * .47, dur=.35, width=46, rgb=(206, 36, 28)))
    f.add(BigText("SAINIK", WD[0], WD[1] + 420, 480, w0 + d23 * .55, type_on=.3)); f.add(PenMark("strike", WD[0], WD[1] + 260, 1650, 60, t_in=w0 + d23 * .66, dur=.35, width=46, rgb=(206, 36, 28)))
    f.add(BigText("EK AAM MAZDOOR", WD[0], WD[1] + 1100, 520, w0 + d23 * .8, rgb=(20, 16, 14), bar=(246, 206, 46), bar_h=.98, shadow=False, hit=.4))
    f.add(BigText("19 MAY 1967", N[0] + 760, N[1] - 520, 330, L(27) + .5, z=60, type_on=.6))
    f.add(BigText("\u201cMAIN HOSH MEIN THA\u201d", QT[0], QT[1] - 60, 420, L(29) + 1.5, type_on=.8)); f.add(BigText("MICHALAK KA DAAVA", QT[0], QT[1] + 460, 210, L(29) + .5, rgb=(222, 176, 52)))
    f.add(BigText("YAAD RAKHIYE", BR[0], BR[1] - 180, 400, L(30) + 1.1, bar=(168, 28, 24), bar_h=1.0, z=60, hit=.5))
    f.add(BigText("5:30 AM", DW[0] + 760, DW[1] - 480, 520, L(31) + .9, z=60, type_on=.4, hit=.3))
    fold = f.add(PaperDoc(FO[0], FO[1], 2300, 2700, 1.4, header=(("POLICE FILE", 270, "cond"), ("FALCON LAKE, MANITOBA", 92, "mono"), ("20 MAY 1967", 92, "mono")), rows=14, row_start=.36, sentence="MICHALAK, STEFAN", sentence_row=2, sentence_size=140, seed=77))
    (hx, hy), hw = fold.phrase_pos(doc.res(), "MICHALAK, STEFAN"); f.add(PenMark("ellipse", hx, hy - 20, hw + 260, 330, t_in=E(33) - 1.6, width=20, rgb=(206, 34, 26)))

    class Notes(Item):
        z = 40
        def draw(self, c, res, t):
            for p in docs + [fold]:
                if t > p.t_in + .4: draw_text(c, res, "RECREATION", p.x, p.y - p.h / 2 + 180, 50, "mono", (90, 70, 50), .75, .1, "center")
    f.add(Notes())

    class Veil(Item):
        """Black card for the title and the chapter heading, drawn over whatever the camera is on."""
        z = 90
        def __init__(self, a, b, big, small, y=0): super().__init__(a); self.a, self.b, self.big, self.small = a, b, big, small
        def draw(self, c, res, t):
            k = ease_in_out(ramp(t, self.a, .35)) * (1 - ease_in_out(ramp(t, self.b - .4, .4)))
            if k <= 0: return
            v = res.view; cx, cy, w = v.centerX(), v.centerY(), v.width() / 1.25; d = 1 + .03 * (t - self.a)
            c.drawRect(v, paint((6, 5, 5), .93 * k)); draw_text(c, res, self.big, cx, cy + w * .02, w * .125 * d, "cond", (246, 243, 236), k, .05, "center"); draw_text(c, res, self.small, cx, cy + w * .085, w * .034, "cond", (222, 176, 52), k, .14, "center")
    f.add(Veil(L(19) + .5, L(20) - .1, "FALCON LAKE", "CHAPTER 1  -  EK AAM AADMI"))

    def S(t, p, dx, dy, z, r=0, st=.2): f.shot(t, p[0] + dx, p[1] + dy, z, r, radius=2300 / z, strength=st)
    def hold(i0, i1, p, a, b, r=0, lead=.25, st=.2, cut=.3):
        """Land on p just after line i0 starts, drift from framing a to framing b until line i1 ends."""
        S(L(i0) + lead, p, *a, r, st); S(E(i1) - (0 if cut is None else -(.3 - cut)), p, *b, -r * .5, st)
    S(0, A, 150, -180, .90); S(E(2), A, -150, -20, .98); S(L(3) + .5, A, -420, 130, 1.12); S(E(4), A, -560, 150, 1.5)
    S(craft + 1.4, A, 170, 0, .94); S(E(5), A, 420, 50, 1.1); S(L(6) + .9, A, 740, 70, 1.45); S(E(6), A, 760, 70, 1.55)
    S(L(7) + .4, A, 300, 90, 1.05); S(E(7) + .05, A, 480, 80, 1.28)
    S(L(8) + .45, B, -250, 100, .92, .5); S(E(9) + .1, B, -120, 200, 1.12, .5); S(L(10) + .55, B, 500, -30, 1.0, .5); S(E(10) - .1, B, 250, 0, .92)
    S(L(11) + .35, D, -250, 120, .93, -.4); S(E(11), D, 100, 180, 1.12, .2); S(L(12) + .6, T_, 0, -150, .92, .4); S(E(12), T_, 20, 60, 1.2); S(E(13) - .1, T_, 25, 170, 1.7, -.4)
    S(L(14) + .8, A, 500, 0, .92); S(E(14), A, 700, 60, 1.2); S(L(15) + .4, (150, 3500), 0, -100, .72); S(E(16), (150, 3500), 0, 160, .8); S(E(17) + .1, (150, 3500), 0, 230, 1.0, -.6)
    S(L(18) + .8, H, 0, 60, .92); S(L(19) + 1.3, H, 60, 90, 1.1)
    S(L(20) - .2, M, 0, 60, .92, .3); S(E(20), M, 110, 190, 1.1); S(L(21) + .4, MAPC, 900, 0, 1.0); S(L(21) + 1.4, MAPC, 500, 60, 1.0); S(E(21), MAPC, -650, 160, 1.12)
    S(L(22) + .5, F_, 0, 40, .93); S(E(22) - 2.2, F_, 250, 120, 1.15); S(E(22) - 1.3, M, -500, 100, .98); S(E(22), M, -250, 60, 1.05)
    S(L(23) + .5, WD, 0, 190, .74); S(E(23) - .1, WD, 0, 260, .8); S(L(24) + .35, G, 250, 0, .92, .4); S(E(24), G, 100, 0, 1.2); S(L(25) + .55, H, 0, 90, .93); S(E(25), H, 60, 80, 1.3)
    S(L(26) + .4, G, -300, 80, 1.05, -.5); S(E(26), G, -100, 60, 1.45); S(L(27) + .6, N, 0, 0, .92); S(E(27), N, 250, 60, 1.1); S(L(28) + .5, BR, 0, 40, .92); S(E(28), BR, 60, 170, 1.12)
    S(L(29) + .4, QT, 0, 180, .72); S(E(29), QT, 0, 190, .78); S(L(30) + .5, BR, 100, 170, .92); S(E(30), BR, 0, 250, 1.12, .4); S(L(31) + .6, DW, 0, 0, .92); S(E(31), DW, 200, 40, 1.08)
    S(L(32) + .5, dawn_walk, 0, 90, .95); S(E(32) + .3, dawn_walk, 60, 90, 1.25); S(L(33) + 1.2, FO, 0, 150, .8, -.5); S(E(33), FO, 0, 60, 1.02, .3); S(f.duration, FO, 0, 40, 1.08, .4)

    f.room_tone = [[0, f.duration]]
    f.cue("riser", craft - .8, .4, dur=2.2); f.cue("impact", craft + 1.7, .4); f.cue("boom", E(10) - 3.6, .8); f.cue("boom", L(19) + .5, .8); f.cue("riser", L(18) + 2.6, .4, dur=2.4)
    for i in range(5): f.cue("heartbeat", L(8) - .3 + i * 1.0, .55)
    f.cue("clock", L(31) + .6, .5, dur=4); f.cue("riser", E(33) - 2.2, .4, dur=2.2); f.cue("boom", E(33) + .2, .7)
    return f
