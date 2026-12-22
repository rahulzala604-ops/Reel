"""KUSHTI: 4,000 saal. One tall 9:16 board, read top to bottom:
title / Egypt, Greece, Milo / akhara, Athens 1896 / the Gama-Zbyszko duel / three modern cards.
Every time comes from the voice (doc.L, doc.W), so a new voice re-times the film.
At zoom 1 the frame shows 3840 x 6827 world units. Heroes sit a little above centre, captions go below."""
import math

import skia
from engine import (HILITE, INK, WHITE, BigText, Card, Chalk, Counter, Film, Item, PenMark, Print, Stamp, StringLine,
                    ease_out_back, paint, ramp)

CREAM = (244, 240, 232)


class Medal(Item):
    """Bronze medal on a ribbon that swings in."""
    z = 40

    def __init__(self, x, y, r, t_in):
        super().__init__(t_in); self.x, self.y, self.r = x, y, r

    def cues(self):
        return [("pop", self.t_in, 0.8, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.15)
        if a <= 0:
            return
        r = self.r
        c.save(); c.translate(self.x, self.y - 2.6 * r); c.rotate(16 * (1 - ease_out_back(ramp(t, self.t_in, 0.8), 2.2)))
        for s, rgb in ((-1, (176, 24, 20)), (1, (142, 18, 16))):
            p = skia.Path(); p.addPoly([skia.Point(s * 1.0 * r, 0), skia.Point(s * 0.35 * r, 0), skia.Point(-s * 0.18 * r, 1.75 * r), skia.Point(s * 0.3 * r, 1.75 * r)], True)
            c.drawPath(p, paint(rgb, a))
        c.translate(0, 2.6 * r)
        c.drawCircle(20, 45, r, paint((0, 0, 0), 0.4 * a, blur=40))
        g = paint((255, 255, 255), a)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(-r, -r), skia.Point(r, r)], [skia.Color(236, 170, 112), skia.Color(176, 104, 54), skia.Color(112, 60, 28)]))
        c.drawCircle(0, 0, r, g)
        c.drawCircle(0, 0, r * 0.83, paint((104, 56, 26), 0.8 * a, stroke=r * 0.05))
        c.drawCircle(0, 0, r * 0.5, paint((240, 184, 128), 0.55 * a, stroke=r * 0.04))
        c.restore()


class Ring(PenMark):
    """A smooth hand-drawn loop (the stock ellipse turns jagged at this size)."""

    def __init__(self, x, y, w, h, **kw):
        super().__init__("ellipse", x, y, w, h, **kw)
        p = skia.Path(); ph = kw.get("seed", 1)
        for i in range(181):
            th = -2.1 + 2 * math.pi * 1.1 * i / 180; k = 1 + 0.018 * math.sin(2 * th + ph) + 0.05 * (i / 180 - 0.5)
            (p.moveTo if i == 0 else p.lineTo)(math.cos(th) * w / 2 * k, math.sin(th) * h / 2 * k)
        self.p = p


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="wall")
    film.look["vignette"] = 0.5

    def shot(t, x, y, z, rot=0.0, strength=0.5, r=2100, lift=480):
        film.cam(t, x, y + lift / z, z, rot)
        film.focus(t, x, y, r / z, strength)

    def string(a, b, t):
        film.add(StringLine(a, b, t_in=t, dur=0.9, sag=0.03, width=46, persist=True))

    # ------------------------------------------------ COLD OPEN: Patiala, 1928 (1-4)
    film.add(BigText("JANUARY 1928", 0, 30600, 1050, L(1) - 0.1, type_on=0.7, bar=HILITE, bar_h=0.92, rgb=(30, 26, 22), shadow=False))
    film.add(BigText("PATIALA", 0, 32150, 1250, W(1, "पटियाला") - 0.05, rgb=CREAM, hit=0.4))
    film.add(Print("P01", -2500, 25300, 3700, rot=-1.6, t_in=W(2, "ज़्बिश्को") - 0.15, label="ZBYSZKO", label_t=W(2, "ज़्बिश्को") + 0.25))
    film.add(Print("P02", 2500, 25300, 3700, rot=1.5, t_in=W(3, "गामा") - 0.2, label="GAMA", label_t=W(3, "गामा") + 0.15))
    film.add(Counter(0, 35200, 2700, 42, W(4, "क़रीब"), dur=0.9, caption="SECOND"))
    film.cue("boom", W(4, "बयालीस"), 0.55)

    shot(0.0, 0, 30600, 0.53, -1.0)
    shot(W(1, "पटियाला"), 0, 31000, 0.5, -0.4)
    shot(E(1) - 0.2, 0, 31200, 0.48, 0.0)
    shot(W(2, "ज़्बिश्को") + 0.3, -2500, 24900, 0.86, -0.8)
    shot(E(2), -2450, 24600, 0.96, -0.5)
    shot(W(3, "गामा") + 0.35, 2500, 25000, 0.86, 0.6)
    shot(E(3) + 0.15, 2450, 24700, 0.95, 0.4)
    shot(W(4, "क़रीब") + 0.4, 0, 34000, 0.62, 0.0)
    shot(E(4) + 0.5, 0, 34200, 0.7, -0.3)

    # ------------------------------------------------ 4,000 YEARS (5-8)
    t5 = W(5, "क़रीब")
    film.cue("riser", t5 - 1.2, 0.5, dur=1.2)
    film.add(BigText("KUSHTI", 0, -1300, 2250, t5 - 0.1, rgb=CREAM, hit=0.5))
    film.add(Counter(0, 1150, 1700, 4000, t5 + 0.1, dur=1.2, caption="SAAL"))
    shot(L(5) + 0.35, 0, 26300, 0.3, 0.0, 0.3)
    shot(t5 + 0.35, 0, -600, 0.46, 0.4, 0.4)
    shot(E(5) + 0.1, 0, -500, 0.5, 0.0, 0.4)

    film.add(Print("P03", -5300, 5900, 3500, rot=-1.5, t_in=L(6) + 0.1, label="BENI HASAN, MISR", label_t=W(6, "मक़बरा") - 0.1))
    film.add(Counter(-5300, 11000, 1500, 220, W(6, "दो सौ") - 0.15, dur=1.0, caption="JODE"))
    shot(L(6) + 0.6, -5300, 5600, 0.86, -0.8)
    shot(W(6, "दीवार"), -5300, 5700, 0.92, -0.5)
    shot(W(6, "दो सौ") + 0.5, -5300, 7900, 0.6, 0.0)
    shot(E(6) + 0.1, -5250, 8100, 0.62, 0.2)

    string((-5300, 3700), (100, 3900), L(7) - 0.1)
    film.add(Print("P04", 100, 5700, 4500, rot=1.2, t_in=W(7, "ग्रीस") - 0.1, label="GREECE", label_t=W(7, "ग्रीस") + 0.3))
    film.add(BigText("708 BC", 100, 10100, 1350, W(7, "सात") - 0.1, rgb=CREAM, hit=0.35))
    shot(W(7, "ग्रीस") + 0.4, 100, 5700, 0.74, 0.5)
    shot(W(7, "ओलंपिक"), 100, 5900, 0.82, 0.8)
    shot(W(7, "सात") + 0.4, 100, 7900, 0.6, 0.2)
    shot(E(7) + 0.1, 100, 8000, 0.62, 0.0)

    string((100, 3900), (5400, 3900), L(8) - 0.15)
    film.add(Print("P05", 5400, 5900, 3500, rot=-1.2, t_in=W(8, "माइलो") - 0.25, label="MILO", label_t=W(8, "माइलो") + 0.1))
    w0 = W(8, "छह") - 0.1
    film.add(Chalk(4650, 9550, [w0 + 0.12 * i for i in range(6)], height=1100, gap=300, rgb=CREAM, width=85))
    shot(W(8, "माइलो") + 0.35, 5400, 5700, 0.84, -0.6)
    shot(w0 + 0.3, 5400, 7600, 0.62, 0.0)
    shot(E(8) + 0.3, 5400, 7700, 0.65, 0.2)

    # ------------------------------------------------ INDIA, ATHENS, LONDON (9-14)
    string((5400, 3900), (-4100, 13900), L(9) - 0.3)
    film.add(Print("P06", -4100, 15800, 6000, rot=-1.0, t_in=L(9) + 0.25, label="PEHLWANI", label_t=W(9, "पहलवानी")))
    shot(L(9) + 0.7, -4000, 15600, 0.56, -0.6)
    shot(W(9, "मुग़ल"), -4300, 15600, 0.6, -0.2)
    shot(E(9) + 0.1, -4400, 15900, 0.6, 0.2)

    string((-4100, 13900), (4000, 13800), L(10) - 0.1)
    film.add(Print("P07", 4000, 15600, 5800, rot=1.3, t_in=W(10, "ओलंपिक") - 0.5, label="ATHENS 1896", label_t=W(10, "ओलंपिक")))
    film.add(Counter(4000, 20100, 1300, 5, W(10, "पाँच") - 0.1, dur=0.4, caption="PEHLWAN"))
    shot(L(10) + 0.9, 4000, 15500, 0.58, 0.5)
    shot(W(10, "कुश्ती"), 4000, 15900, 0.78, 0.9)
    shot(W(10, "पाँच") + 0.3, 4000, 17500, 0.54, 0.2)
    shot(E(10) + 0.1, 4000, 17600, 0.56, 0.0)

    film.cue("riser", L(11) - 1.0, 0.4, dur=1.0)
    film.add(BigText("LONDON 1910", -500, 21050, 880, W(11, "लंदन") - 0.15, bar=HILITE, bar_h=0.92, rgb=(30, 26, 22), shadow=False, hit=0.35, t_out=L(14) + 0.4))
    shot(L(11) + 0.8, 1600, 24300, 0.5, 0.4, 0.4)
    shot(W(11, "लंदन") + 0.3, 0, 23600, 0.42, 0.0, 0.4)
    shot(E(11) + 0.1, 0, 24000, 0.44, -0.2, 0.4)
    for k in range(2):
        film.cue("heartbeat", L(12) + 0.05 + k * 0.7, 0.5)
    film.add(Stamp("DRAW", 0, 25600, size=1250, rot=-9, t_in=W(12, "कोई") - 0.05, t_out=L(13) + 0.1))
    shot(W(12, "कोई") + 0.1, 0, 25000, 0.5, 0.3, 0.4)
    shot(E(12) + 0.1, 0, 25000, 0.53, 0.5, 0.4)

    film.add(PenMark("strike", -2500, 25200, 4200, 1300, t_in=W(13, "आया") - 0.05, dur=0.35, width=110, seed=5, t_out=L(14) + 0.4))
    film.add(Ring( 2500, 25250, 4700, 7300, t_in=W(13, "बेल्ट") - 0.05, dur=0.8, width=80, seed=8, rgb=HILITE, rot=2))
    shot(W(13, "ज़्बिश्को") + 0.2, -2500, 25000, 0.74, -0.7)
    shot(W(13, "नहीं"), -2450, 25000, 0.78, -0.5)
    shot(W(13, "बेल्ट") + 0.45, 2500, 25000, 0.66, 0.4)
    shot(E(13) + 0.1, 2500, 25000, 0.7, 0.6)

    film.add(Ring( 0, 34550, 6200, 4300, t_in=W(14, "बराबर") - 0.15, dur=0.7, width=80, seed=21, rot=-3))
    shot(W(14, "पटियाला") + 0.1, 0, 32100, 0.5, 0.0)
    shot(W(14, "बराबर") + 0.4, 0, 34000, 0.56, -0.3)
    shot(E(14) + 0.5, 0, 34100, 0.6, -0.5)

    # ------------------------------------------------ MODERN TIMES (15-17)
    ck = dict(rgb=(240, 234, 222), text_rgb=(36, 30, 26), title_size=560, body_size=400)
    CY = 40900
    film.add(Card(-5400, CY, 4900, 5200, L(15) + 0.05, "1952", ("K D JADHAV", "Helsinki Olympics", "Bronze"), accent=(176, 24, 20), rot=-1.2, **ck))
    film.add(Medal(-4300, CY + 1650, 620, W(15, "मेडल") - 0.2))
    film.add(Card(0, CY + 300, 4900, 5200, L(16) + 0.05, "1989", ("WWF, America", "Sarkar ke saamne", "khud maana"), accent=HILITE, rot=0.8, **ck))
    film.add(Stamp("SHOW", 200, CY + 1900, size=1000, rot=-8, t_in=W(16, "मनोरंजन") - 0.25))
    film.add(Card(5400, CY, 4900, 5200, L(17) + 0.05, "2016", ("SAKSHI MALIK", "Rio Olympics", "Bronze"), accent=(176, 24, 20), rot=1.0, **ck))
    film.add(Medal(6500, CY + 1650, 620, W(17, "मेडल") - 0.2))
    string((0, 36900), (-5400, CY - 2450), L(15) - 0.3)
    string((-5400, CY - 2450), (0, CY - 2150), L(16) - 0.2)
    string((0, CY - 2150), (5400, CY - 2450), L(17) - 0.2)

    shot(L(15) + 0.6, -5400, CY, 0.66, -0.6)
    shot(E(15) + 0.1, -5350, CY + 100, 0.72, -0.2)
    shot(L(16) + 0.7, 0, CY + 300, 0.66, 0.4)
    shot(E(16) + 0.1, 50, CY + 500, 0.72, 0.6)
    shot(L(17) + 0.7, 5400, CY, 0.66, 0.6)
    shot(E(17) + 0.3, 5350, CY + 100, 0.72, 0.2)

    # ------------------------------------------------ CLOSE (18-19)
    film.cue("riser", L(18) - 0.8, 0.4, dur=0.9)
    shot(L(18) + 0.9, -5300, 5800, 0.72, -0.5)                    # back to the tomb wall
    shot(W(18, "ओलंपिक"), -4300, 7000, 0.52, 0.0)
    shot(E(18) + 0.1, 0, 14500, 0.27, 0.0, 0.25)
    shot(W(19, "पहले"), 0, 20300, 0.15, 0.0, 0.12, lift=0)
    shot(film.duration, 0, 20300, 0.134, 0.0, 0.05, lift=0)

    film.fade_in, film.fade_out = 0.5, 1.8
    return film
