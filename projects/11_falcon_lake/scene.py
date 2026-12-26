"""Falcon Lake - cold open pilot. Everything is drawn in code: three illustrated panels (faceless
figures, no real person's likeness) and three typeset recreations on an evidence wall."""
import math
import numpy as np
import skia
from engine import (BigText, Film, Item, PaperDoc, PenMark, Stamp, StringLine, clamp, color, draw_text,
                    ease_in_out, ease_out_cubic, paint, ramp)

PW, PH = 4600, 2588
CREAMY = (240, 230, 208)


def lin(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos))
    return p


def rad(x, y, r, cols, pos=None, add=False):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, cols, pos))
    if add:
        p.setBlendMode(skia.BlendMode.kPlus)
    return p


def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close(); return p


def pines(seed, base, hmin, hmax, step, x0=None, x1=None):
    """One row of spruce silhouettes across a panel, as a single path."""
    r = np.random.default_rng(seed); path = skia.Path(); x = -PW * .62 if x0 is None else x0
    while x < (PW * .62 if x1 is None else x1):
        h = r.uniform(hmin, hmax); w = h * r.uniform(.16, .23); n = int(9 + h / 180)
        L, R = [], []
        for i in range(n):
            f = (i + 1) / n; y = base - h * (1 - f * .93)
            hw = w * f ** .85 * r.uniform(.82, 1.12)
            L += [(x - hw, y + h * .03), (x - hw * .55, y)]; R += [(x + hw * r.uniform(.85, 1.1), y + h * .03), (x + hw * .55, y)]
        path.addPath(poly([(x, base - h)] + R + [(x + w * .5, base + 900), (x - w * .5, base + 900)] + L[::-1]))
        x += step * r.uniform(.5, 1.4)
    if x0 is None:
        path.addRect(skia.Rect.MakeLTRB(-PW * .7, base - hmin * .3, PW * .7, base + 1500))
    path.setFillType(skia.PathFillType.kWinding)
    return path


class Panel(Item):
    """An illustrated picture pinned on the wall, drawn live so it moves."""
    z = 10

    def __init__(self, x, y, k, rot, paint_fn, t_in=0.0, tag="KALPANIK CHITRAN"):
        super().__init__(t_in, sfx=False)
        self.x, self.y, self.k, self.rot, self.fn, self.tag = x, y, k, rot, paint_fn, tag

    def bounds(self, res):
        r = PW * self.k * .62
        return skia.Rect.MakeLTRB(self.x - r, self.y - r, self.x + r, self.y + r)

    def draw(self, c, res, t):
        R = skia.Rect.MakeXYWH(-PW / 2, -PH / 2, PW, PH)
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(self.k, self.k)
        c.drawRect(R.makeOutset(60, 60).makeOffset(30, 60), paint((0, 0, 0), .6, blur=50))
        c.drawRect(R.makeOutset(60, 60), paint((226, 217, 198)))
        c.save(); c.clipRect(R); self.fn(c, res, t); c.restore()
        draw_text(c, res, self.tag, PW / 2 - 60, -PH / 2 + 110, 58, "mono", (230, 225, 210), .5, .06, "right")
        c.restore()


C = skia.Color


def forest(T):
    far, mid = pines(3, 330, 500, 900, 120), pines(8, 520, 800, 1350, 210)
    left, right = pines(15, 1500, 2700, 3000, 420, -2420, -1950), pines(18, 1500, 2500, 2900, 420, 2080, 2450)
    r = np.random.default_rng(4)
    dust = [(r.uniform(-PW / 2, PW / 2), r.uniform(-900, 1100), r.uniform(3, 9), r.uniform(0, 6.3)) for _ in range(90)]

    def draw(c, res, t):
        d = t * 7
        c.drawPaint(lin(0, -PH / 2, 0, 600, [C(13, 30, 38), C(52, 84, 84), C(206, 148, 92)], [0, .55, 1]))
        c.drawPaint(rad(700, 250, 2100, [C(255, 206, 140, 150), C(255, 160, 90, 0)], add=True))
        # geese scatter as it arrives
        g = ramp(t, T["geese"], 6)
        if 0 < g < 1:
            for i in range(9):
                gx = -300 - g * 2300 - abs(i - 4) * 105; gy = -380 - g * 620 + (i - 4) * 72
                fl = 26 * math.sin(t * 9 + i)
                q = skia.Path(); q.moveTo(gx - 55, gy - fl); q.quadTo(gx - 20, gy - 14, gx, gy); q.quadTo(gx + 20, gy - 14, gx + 55, gy - fl)
                c.drawPath(q, paint((12, 22, 26), .9, stroke=11))
        c.save(); c.translate(-d * .3, 0); c.drawPath(far, paint((62, 86, 82))); c.restore()
        c.drawPaint(lin(0, -200, 0, 500, [C(220, 170, 120, 0), C(214, 160, 112, 130)]))
        c.save(); c.translate(-d * .7, 0); c.drawPath(mid, paint((27, 47, 48))); c.restore()
        c.drawPaint(lin(0, 100, 0, 720, [C(190, 150, 120, 0), C(190, 140, 104, 100)]))
        # clearing + flat rock
        c.drawPath(poly([(-2400, 640), (-900, 560), (300, 590), (2400, 540), (2400, 1400), (-2400, 1400)]), lin(0, 560, 0, 1300, [C(46, 50, 44), C(9, 13, 14)]))
        # craft
        u = ease_out_cubic(ramp(t, T["craft"], 3.2))
        if u > 0:
            x, y = 780, 330 - (1 - u) * 1900 + 14 * math.sin(t * 1.6)
            heat = 1 - .55 * ramp(t, T["craft"] + 3, 5)
            pul = .85 + .15 * math.sin(t * 5)
            c.drawPaint(rad(x, y, 1500, [C(255, 70, 30, int(150 * heat * pul)), C(255, 40, 10, 0)], add=True))
            c.save(); c.translate(x, 640); c.scale(1, .16)
            c.drawCircle(0, 0, 1150, rad(0, 0, 1150, [C(255, 120, 60, int(190 * u * pul)), C(255, 60, 20, 0)], add=True)); c.restore()
            c.save(); c.translate(x, y); c.rotate(1.6 * math.sin(t * .9))
            dome = skia.Path(); dome.moveTo(-330, -70); dome.cubicTo(-290, -330, 290, -330, 330, -70); dome.close()
            c.drawPath(dome, lin(-330, 0, 330, 0, [C(66, 74, 78), C(206, 212, 206), C(88, 74, 68), C(30, 30, 32)], [0, .32, .7, 1]))
            body = skia.Path(); body.moveTo(-900, 0); body.cubicTo(-560, -165, 560, -165, 900, 0); body.cubicTo(560, 170, -560, 170, -900, 0); body.close()
            c.drawPath(body, lin(0, -130, 0, 135, [C(232, 230, 218), C(134, 138, 138), C(58, 44, 42), C(196, 62, 30)], [0, .42, .7, 1]))
            c.drawPath(body, paint((255, 214, 170), .55, stroke=7))
            c.drawLine(-860, 6, 860, 6, paint((25, 22, 24), .7, stroke=9))
            for i in range(9):                                    # slits with violet light
                sx = (i - 4) * 165; v = .55 + .45 * math.sin(t * 3 + i)
                rr = skia.Rect.MakeXYWH(sx - 42, -62, 84, 26)
                c.drawRoundRect(rr.makeOutset(16, 16), 20, 20, paint((160, 90, 255), .5 * v, blur=22))
                c.drawRoundRect(rr, 12, 12, paint((214, 180, 255), .6 + .4 * v))
            o = ease_in_out(ramp(t, T["voice"] - .5, 1.0))       # the opening the voices come from
            if o > 0:
                rr = skia.Rect.MakeXYWH(-120 * o, -268, 240 * o, 190)
                c.drawRect(rr.makeOutset(70, 70), paint((255, 236, 190), .55 * o, blur=70)); c.drawRect(rr, paint((255, 248, 224), o))
                for i in range(3):                                # sound rings
                    w = ((t - T["voice"]) * .55 + i / 3) % 1
                    if t > T["voice"]:
                        c.drawOval(skia.Rect.MakeLTRB(-1500 * w, -170 - 620 * w, 1500 * w, -170 + 620 * w), paint((255, 240, 205), .32 * (1 - w), stroke=9))
            c.restore()
        # framing trees at both edges
        c.save(); c.translate(-d * .9, 0); c.drawPath(left, paint((8, 16, 18))); c.drawPath(right, paint((8, 16, 18))); c.restore()
        # the man, from behind: cap, coat, no face
        s = math.sin(t * 1.3) * 5
        c.save(); c.translate(-900, 470 + s)
        coat = skia.Path(); coat.moveTo(-430, 1000); coat.cubicTo(-440, 330, -390, 190, -120, 120); coat.lineTo(-95, 10); coat.lineTo(95, 10)
        coat.lineTo(120, 120); coat.cubicTo(390, 190, 440, 330, 430, 1000); coat.close()
        head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(-142, -270, 142, 80))
        cap = skia.Path(); cap.moveTo(-160, -92); cap.cubicTo(-172, -330, 172, -330, 160, -92); cap.cubicTo(80, -66, -80, -66, -160, -92); cap.close()
        c.drawPath(head, lin(-140, 0, 142, 0, [C(40, 36, 34), C(66, 56, 50), C(214, 158, 118)], [0, .6, 1]))
        c.drawPath(coat, lin(-430, 0, 430, 0, [C(11, 17, 19), C(24, 30, 31), C(98, 62, 44)], [0, .68, 1]))
        c.drawPath(cap, lin(-160, 0, 160, 0, [C(16, 20, 22), C(38, 38, 36), C(160, 106, 72)], [0, .6, 1]))
        c.drawLine(0, 150, 0, 1000, paint((8, 12, 14), .5, stroke=9))
        rim = ramp(t, T["craft"] + .6, 1.5)
        q = skia.Path(); q.moveTo(120, 124); q.cubicTo(388, 192, 436, 330, 427, 1000)
        c.drawPath(q, paint((255, 122, 62), .85 * rim, stroke=14, blur=5))
        q = skia.Path(); q.moveTo(120, -270); q.cubicTo(180, -170, 165, -60, 120, 20)
        c.drawPath(q, paint((255, 140, 80), .8 * rim, stroke=11, blur=4)); c.restore()
        for x, y, rr, ph in dust:
            c.drawCircle(x + 40 * math.sin(t * .4 + ph), y - (t * 26 + ph * 90) % 500, rr, paint((255, 214, 160), .22 + .18 * math.sin(t * 2 + ph)))
        c.drawPaint(rad(0, 0, 3000, [C(0, 0, 0, 0), C(0, 0, 0, 0), C(0, 0, 0, 170)], [0, .55, 1]))
    return draw


def closeup(T):
    def draw(c, res, t):
        c.drawPaint(lin(-2300, -900, 2300, 900, [C(18, 24, 28), C(70, 76, 78), C(178, 176, 166), C(92, 80, 74), C(40, 30, 30)], [0, .3, .55, .8, 1]))
        for y in range(-1290, 1300, 26):                          # brushed steel
            c.drawLine(-2300, y, 2300, y, paint((255, 255, 255) if (y // 26) % 3 else (0, 0, 0), .035, stroke=5))
        for x in (-700, 1880):
            c.drawLine(x, -1300, x + 120, 1300, paint((12, 12, 14), .8, stroke=16)); c.drawLine(x + 14, -1300, x + 134, 1300, paint((255, 240, 220), .25, stroke=6))
        for i in range(12):
            c.drawCircle(-640 + i * 10, -1200 + i * 218, 20, paint((24, 24, 26), .85))
        gas = ramp(t, T["gas"], .5) * (1 - ramp(t, T["gas"] + 1.9, .8))
        touch = ease_in_out(ramp(t, T["touch"] - 1.2, 1.2)); melt = ramp(t, T["melt"], 1.2)
        # vent: rows of round holes
        c.drawRoundRect(skia.Rect.MakeXYWH(620, -640, 1080, 800), 50, 50, paint((26, 24, 26)))
        for r in range(6):
            for k in range(8):
                x, y = 740 + k * 120, -540 + r * 120; v = .35 + .2 * math.sin(t * 4 + k + r) + gas
                c.drawCircle(x, y, 58, paint((255, 96, 30), .35 * clamp(v), blur=24)); c.drawCircle(x, y, 36, paint((255, int(110 + 120 * gas), int(50 + 140 * gas)), clamp(.25 + v)))
        # gloved hand
        back = ease_out_cubic(ramp(t, T["melt"] + 1.0, .5))
        c.save(); c.translate(-760 - (1 - touch) * 1500 - back * 900, 330 + 6 * math.sin(t * 23) * melt); c.rotate(-9)
        glove = lin(0, -420, 0, 520, [C(190, 142, 88), C(122, 80, 46), C(48, 30, 20)])
        tips = [(620, -330), (780, -170), (770, 10), (630, 180)]
        c.drawLine(-1900, 90, -560, 40, paint((26, 34, 40), stroke=640)); c.drawLine(-650, -240, -650, 330, paint((58, 38, 24), stroke=130))
        def cap(x0, y0, x1, y1, w):
            for dw, col, a in ((26, (24, 15, 10), 1), (0, None, 1)):
                p = paint((24, 15, 10), 1, stroke=w + dw) if col else skia.Paint(glove)
                if not col:
                    p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawLine(x0, y0, x1, y1, p)
        for (x, y) in tips:
            cap(-40, y * .72, x, y, 150)
        cap(-420, 60, -90, -110, 520); cap(-420, 60, -60, 90, 500)
        cap(-260, -260, 190, -520, 160)
        for y in (-140, -10, 120):
            c.drawLine(-160, y, 60, y * 1.02, paint((52, 32, 20), .6, stroke=10))
        if touch > .9:
            for i, (x, y) in enumerate(tips):
                c.drawCircle(x, y, 270, rad(x, y, 270, [C(255, 150, 40, int(230 * max(.25, melt))), C(255, 60, 0, 0)], add=True))
                c.drawCircle(x + 16, y, 84 * melt, paint((255, 214, 120), .9 * melt, blur=10))
                L = (120 + 60 * i) * ease_in_out(melt)
                if L > 4:
                    c.drawLine(x, y + 40, x + 14, y + 40 + L, paint((255, 130, 40), .95, stroke=34)); c.drawCircle(x + 14, y + 50 + L, 28, paint((255, 170, 70)))
        c.restore()
        r = np.random.default_rng(6)
        if melt > 0:                                             # smoke
            for i in range(14):
                k = ((t - T["melt"]) * .35 + i / 14) % 1
                c.drawCircle(-60 + r.uniform(-240, 240), 200 - 1300 * k, 90 + 240 * k, paint((214, 206, 196), .13 * (1 - k) * melt, blur=60))
        if gas > 0:
            fl = .85 + .15 * math.sin(t * 40)
            c.drawPaint(rad(1150, -240, 4200, [C(255, 250, 220, int(255 * gas)), C(255, 170, 60, int(235 * gas * fl)), C(220, 50, 10, int(150 * gas))], [0, .35, 1], add=True))
            for i in range(46):
                k = ((t - T["gas"]) * r.uniform(1.0, 2.2) + r.random()) % 1; a = math.pi + r.uniform(-.75, .75)
                x0, y0 = 1150 + 300 * k * math.cos(a), -240; L = 3400 * k
                c.drawLine(x0 + L * .8 * math.cos(a), y0 + L * .8 * math.sin(a), x0 + L * math.cos(a), y0 + L * math.sin(a), paint((255, 226, 150), gas * (1 - k), stroke=26 * (1 - k) + 6, blur=6))
        c.drawPaint(rad(0, 0, 2900, [C(0, 0, 0, 0), C(0, 0, 0, 0), C(0, 0, 0, int(170 * (1 - gas)))], [0, .5, 1]))
    return draw


def highway(T):
    trees = pines(21, 330, 500, 1000, 150)

    def draw(c, res, t):
        c.drawPaint(lin(0, -PH / 2, 0, 500, [C(12, 24, 40), C(44, 70, 92), C(132, 146, 148)], [0, .6, 1]))
        c.drawPath(trees, paint((16, 28, 36)))
        c.drawPath(poly([(-2400, 330), (2400, 330), (2400, 1400), (-2400, 1400)]), paint((22, 30, 32)))
        c.drawPath(poly([(-1000, 330), (-720, 330), (1500, 1400), (-2400, 1400)]), lin(0, 330, 0, 1300, [C(70, 78, 84), C(30, 34, 38)]))
        for i in range(6):
            k = (i / 6 + .02) ** 1.7; k2 = k + .05 + k * .12
            f = lambda q: (-860 + q * 410, 330 + q * 1070)
            c.drawLine(*f(k), *f(k2), paint((222, 208, 150), .8, stroke=8 + 44 * k))
        # patrol car, front on
        c.save(); c.translate(-1180, 420); c.scale(1.25, 1.25)
        c.drawOval(skia.Rect.MakeLTRB(-470, 250, 470, 340), paint((0, 0, 0), .6, blur=20))
        c.drawPath(poly([(-300, -20), (-225, -215), (225, -215), (300, -20)]), paint((18, 24, 30)))
        c.drawPath(poly([(-255, -30), (-198, -190), (198, -190), (255, -30)]), lin(0, -190, 0, -30, [C(120, 146, 158), C(40, 54, 64)]))
        c.drawRoundRect(skia.Rect.MakeLTRB(-425, -30, 425, 215), 60, 60, lin(0, -30, 0, 215, [C(214, 216, 210), C(92, 98, 102)]))
        c.drawRoundRect(skia.Rect.MakeLTRB(-235, 60, 235, 140), 14, 14, paint((26, 30, 34)))
        for x in (-370, 370):
            c.drawRect(skia.Rect.MakeLTRB(x - 48, 200, x + 48, 300), paint((10, 11, 12)))
        c.drawRect(skia.Rect.MakeLTRB(-440, 180, 440, 215), paint((150, 154, 154)))
        for x in (-325, 325):
            c.drawCircle(x, 90, 52, paint((255, 246, 214))); c.drawCircle(x, 90, 430, rad(x, 90, 430, [C(255, 236, 180, 170), C(255, 220, 150, 0)], add=True))
        b = .5 + .5 * math.sin(t * 7)
        c.drawRoundRect(skia.Rect.MakeLTRB(-46, -285, 46, -212), 24, 24, paint((200, 30, 24)))
        c.drawCircle(0, -250, 640, rad(0, -250, 640, [C(255, 40, 30, int(190 * b)), C(255, 0, 0, 0)], add=True)); c.restore()
        # the man: blank mannequin head, scorched cap, torn coat
        c.save(); c.translate(1000, 260 + 5 * math.sin(t * 1.2)); c.scale(1.35, 1.35)
        coat = skia.Path(); coat.moveTo(-660, 900); coat.cubicTo(-640, 480, -540, 400, -170, 330); coat.lineTo(170, 330); coat.cubicTo(540, 400, 640, 480, 660, 900); coat.close()
        c.drawPath(coat, lin(-660, 0, 660, 0, [C(112, 40, 34), C(52, 54, 52), C(24, 27, 29)], [0, .3, 1]))
        c.drawPath(poly([(-150, 335), (0, 640), (150, 335)]), paint((206, 196, 178))); c.drawPath(poly([(-70, 440), (-15, 610), (40, 520), (60, 430)]), paint((40, 26, 20), .9))
        c.drawPath(poly([(-170, 325), (-250, 420), (-20, 660)]), paint((38, 40, 39))); c.drawPath(poly([(170, 325), (250, 420), (20, 660)]), paint((26, 28, 28)))
        c.drawRect(skia.Rect.MakeLTRB(-105, 180, 105, 380), lin(-105, 0, 105, 0, [C(190, 160, 140), C(104, 98, 92)]))
        hd = skia.Path(); hd.moveTo(-232, -120); hd.cubicTo(-240, 130, -130, 292, 0, 292); hd.cubicTo(130, 292, 240, 130, 232, -120); hd.cubicTo(200, -380, -200, -380, -232, -120); hd.close()
        c.drawPath(hd, rad(-70, -20, 460, [C(236, 224, 204), C(190, 178, 160), C(88, 84, 80)], [0, .5, 1]))
        cp = skia.Path(); cp.moveTo(-256, -110); cp.cubicTo(-290, -470, 290, -470, 256, -110); cp.cubicTo(120, -160, -120, -160, -256, -110); cp.close()
        c.drawPath(cp, lin(-256, 0, 256, 0, [C(120, 92, 66), C(84, 74, 60), C(38, 36, 34)], [0, .4, 1]))
        br = skia.Path(); br.moveTo(-262, -112); br.cubicTo(-120, -172, 120, -172, 262, -112); br.cubicTo(180, -30, -180, -30, -262, -112); br.close()
        c.drawPath(br, paint((44, 38, 32)))
        c.drawOval(skia.Rect.MakeLTRB(40, -350, 180, -215), paint((14, 8, 6), .95, blur=9)); c.drawOval(skia.Rect.MakeLTRB(66, -326, 152, -240), paint((92, 38, 18), .8, blur=12))
        c.restore()
        c.drawPaint(rad(0, 0, 3000, [C(0, 0, 0, 0), C(0, 0, 0, 0), C(0, 0, 0, 170)], [0, .5, 1]))
    return draw


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    f = Film(doc.duration, look="wall"); f.fade_out = 1.6
    T = dict(geese=L(2) + .3, craft=W(3, "saamne") - 1.4, voice=W(4, "insaani"), touch=W(5, "chhoota"), melt=W(5, "pighal"), gas=W(6, "jhoka") - .1)
    A, B, CC = (0, 0), (5250, 60), (-420, 3420)
    f.add(Panel(*A, 1, -.6, forest(T))); f.add(Panel(*B, 1, .8, closeup(T))); f.add(Panel(*CC, .76, .7, highway(T)))
    hosp = f.add(PaperDoc(2720, 3420, 1750, 2300, 1.2, header=(("MISERICORDIA HOSPITAL", 94, "serif"), ("WINNIPEG  -  20 MAY 1967", 72, "mono")),
                          rows=15, sentence="First-degree burns.", sentence_row=4, sentence_size=140, sfx=False))
    news = f.add(PaperDoc(4900, 3420, 2050, 2300, -1.4, header=(("WINNIPEG TRIBUNE", 150, "serif"), ("22 MAY 1967", 68, "mono"), ("\u201cI WAS BURNED", 235, "cond"), ("BY UFO\u201d", 300, "cond")),
                          rows=10, row_start=.56, seed=5, sfx=False))
    gov = f.add(PaperDoc(7080, 3420, 1750, 2300, 1.0, header=(("GOVERNMENT OF CANADA", 94, "serif"), ("6 NOVEMBER 1967", 78, "mono"), ("INVESTIGATION REPORT", 104, "cond")), rows=14, row_start=.34, seed=9, sfx=False))

    class Tag(Item):
        z = 40
        def draw(self, c, res, t):
            for p in (hosp, news, gov):
                draw_text(c, res, "RECREATION", p.x, p.y - p.h / 2 + 185, 50, "mono", (90, 70, 50), .75, .1, "center")
    f.add(Tag())
    f.add(BigText("SIRF USKA BAYAAN", 2620, 330, 620, t_in=W(7, "sirf"), bar=(168, 28, 24), bar_h=1.0, hit=.5, z=60))
    f.add(PenMark("ellipse", CC[0] + 875, CC[1] - 72, 330, 300, t_in=W(9, "jalne") - .1, width=20, rgb=(214, 34, 26)))
    (hx, hy), hw = hosp.phrase_pos(doc.res(), "First-degree burns.")
    f.add(PenMark("highlight", hx, hy, hw + 60, 190, t_in=W(10, "jalne"), rgb=(246, 206, 46)))
    f.add(Stamp("NOT PUBLIC", 7080, 3560, 300, -12, t_in=W(12, "public")))
    f.add(StringLine((680, 2330), (2720, 2360), L(10) - .4, persist=True)); f.add(StringLine((2720, 2360), (4900, 2360), L(11) - .4, persist=True))
    f.add(StringLine((4900, 2360), (7080, 2360), L(12) - .4, persist=True))

    class Title(Item):
        z = 90
        def draw(self, c, res, t):
            a = ease_in_out(ramp(t, self.t_in, .8)); c.drawRect(res.view, paint((5, 4, 4), .86 * a))
    tt = E(13) + .55
    f.add(Title(tt)); mx, my = 2400, 1650
    f.add(BigText("FALCON LAKE", mx, my - 200, 1650, tt + .35, z=95)); f.add(BigText("CANADA  -  1967", mx, my + 520, 430, tt + .9, z=95, rgb=(222, 176, 52)))

    S = lambda t, x, y, z, r=0, st=.25: f.shot(t, x, y, z, r, radius=2300 / z, strength=st)
    S(0, -250, -150, .92); S(E(1), -150, -20, .96); S(L(2) + .6, -500, 160, 1.12); S(E(2), -420, 130, 1.18)
    S(T["craft"] + 1.6, 170, 0, .94); S(E(3), 500, 60, 1.1); S(T["voice"] + .3, 760, 70, 1.5); S(E(4) + .2, 780, 70, 1.62)
    S(L(5) + .1, 5150, 160, .92, .6); S(T["melt"], 5000, 260, 1.12, .6); S(E(5) + .2, 5060, 260, 1.18, .6); S(T["gas"] - .3, 5700, 0, 1.0, .5); S(E(6) + .3, 5500, 60, .92, .5)
    S(L(7) + 1.2, 2620, 200, .36, 0, .15); S(E(7) + .3, 2620, 260, .34, 0, .15)
    S(L(9) - .1, CC[0], CC[1] + 60, 1.0, -.4); S(W(9, "jalne"), CC[0] + 640, CC[1] + 120, 1.45, -.6); S(E(9), CC[0] + 680, CC[1] + 110, 1.55, -.6)
    S(L(10) + .6, 2720, 3330, .95, -.8, .5); S(E(10), 2720, 3300, 1.12, -.8, .5)
    S(L(11) + .6, 4900, 3280, .9, .8, .5); S(E(11), 4900, 3230, 1.05, .8, .5)
    S(L(12) + .6, 7080, 3420, .86, -.5, .5); S(E(12) + .1, 7080, 3560, 1.0, -.5, .5)
    S(L(13) + 1.5, mx, my, .335, 0, .1); S(f.duration, mx, my + 40, .31, 0, .1)

    f.room_tone = [[0, L(7)], [L(8), f.duration]]
    f.cue("riser", T["craft"] - .6, .45, dur=2.4); f.cue("boom", T["gas"], .8); f.cue("impact", T["craft"] + 1.9, .4)
    for i in range(4): f.cue("heartbeat", L(5) - .6 + i * .95, .6)
    f.cue("riser", L(13) + 1.4, .5, dur=2.0); f.cue("boom", tt + .35, .9)
    return f
