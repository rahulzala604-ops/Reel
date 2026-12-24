"""DO RUN OUT: MS Dhoni, between two run-outs. 9:16, one board, one camera.
The story snakes across a 3 x 3 board; the last shot shows all of it. Times come from the voice."""
import json, math, re
import skia
from engine import (HILITE, RUST, MUSTARD, WHITE, RED, BigText, Card, Counter, Film, GeoMap, Item, PenMark, Print, Route, Stamp,
                    StringLine, XMarker, clamp, draw_text, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp, text_width)
CW, CH = 4600, 7700
INKY, SOFT, GOLD, GREEN = (26, 24, 22), (178, 174, 166), (232, 184, 60), (58, 98, 62)


class Draw(Item):
    """Item from a function draw(c, res, t, a) in local coordinates."""
    def __init__(s, x, y, r, t_in, fn, t_out=None, z=20, cues=()):
        super().__init__(t_in, t_out, z); s.x, s.y, s.r, s.fn, s._c = x, y, r, fn, list(cues)
    def bounds(s, res): return skia.Rect.MakeLTRB(s.x - s.r, s.y - s.r, s.x + s.r, s.y + s.r)
    def cues(s): return s._c
    def draw(s, c, res, t):
        a = ramp(t, s.t_in, .25) * s.fade(t)
        if a <= 0: return
        c.save(); c.translate(s.x, s.y); s.fn(c, res, t, a); c.restore()

def ball(c, x, y, r, a=1., spin=0.):
    c.drawCircle(x + r * .12, y + r * .2, r, paint((0, 0, 0), .4 * a, blur=r * .3)); c.drawCircle(x, y, r, paint((176, 30, 28), a))
    c.drawCircle(x - r * .3, y - r * .35, r * .38, paint((255, 190, 170), .28 * a, blur=r * .25))
    c.save(); c.translate(x, y); c.rotate(spin)
    for d in (-.13, .13): c.drawLine(-r * .97, d * r, r * .97, d * r, paint((250, 236, 214), .9 * a, stroke=r * .055))
    c.restore()

def pitch(t0, thit, from_x):
    """Top view of the running end: a batter sprints for the crease, the throw beats him by a whisker."""
    def fn(c, res, t, a):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-1850, -1500, 3700, 3000), 60, 60), paint(GREEN, a))
        for k in range(-4, 5, 2): c.drawRect(skia.Rect.MakeXYWH(k * 411 - 205, -1500, 411, 3000), paint((255, 255, 255), .035 * a))
        c.drawRect(skia.Rect.MakeXYWH(-520, -1500, 1040, 3000), paint((196, 168, 120), a))
        c.drawLine(-820, -620, 820, -620, paint(WHITE, a, stroke=34)); c.drawLine(-620, -1060, 620, -1060, paint(WHITE, a, stroke=20))
        u = ramp(t, t0, thit - t0); y = 1350 - (1350 + 470) * ease_in_out(.12 + .88 * u) if t < thit else -470 - 330 * ease_out_cubic(ramp(t, thit, .5))
        for k in range(1, 7): c.drawCircle(330, y + 95 * k, 62 - 7 * k, paint(WHITE, .22 * a * (1 - k / 7) * (u > 0)))
        c.drawLine(330, y - 30, 330 + 24, y - 250, paint((214, 178, 116), a, stroke=54)); c.drawCircle(330, y, 118, paint((34, 92, 190), a)); c.drawCircle(330, y, 62, paint((18, 44, 96), a))
        k = ramp(t, thit, .45)
        for i in (-1, 0, 1):
            c.save(); c.translate(i * 88, -1060); dx, dy = i * 260 * ease_out_cubic(k) - math.copysign(150, from_x) * ease_out_cubic(k), -170 * k * (1 - .3 * k)
            c.translate(dx, dy); c.rotate(i * 130 * k); c.drawCircle(0, 0, 34, paint((250, 224, 150), a)); c.restore()
        v = ramp(t, thit - .62, .62)
        if v > 0:
            bx, by = from_x * (1 - v), -1060 + 1500 * (1 - v)
            if v < 1:
                c.drawLine(bx + from_x * .16, by + 240, bx, by, paint((255, 240, 220), .5 * a, stroke=46)); ball(c, bx, by, 92, a, t * 900)
        if k > 0: c.drawCircle(0, -1060, 160 + 900 * k, paint(WHITE, .7 * (1 - k) * a, stroke=40 * (1 - k) + 1))
    return fn

def cup(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = skia.GradientShader.MakeLinear([skia.Point(-260, 0), skia.Point(260, 0)], [skia.Color(150, 104, 24), skia.Color(255, 226, 130), skia.Color(226, 170, 48), skia.Color(120, 80, 18)], [0, .32, .6, 1])
    p = skia.Paint(AntiAlias=True); p.setShader(g); p.setAlphaf(a)
    h = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=44); h.setShader(g); h.setAlphaf(a)
    c.drawOval(skia.Rect.MakeXYWH(-400, -330, 260, 330), h); c.drawOval(skia.Rect.MakeXYWH(140, -330, 260, 330), h)
    b = skia.Path(); b.moveTo(-270, -400); b.lineTo(270, -400); b.cubicTo(262, -60, 150, 110, 44, 150); b.lineTo(44, 300); b.lineTo(170, 360); b.lineTo(170, 410); b.lineTo(-170, 410); b.lineTo(-170, 360); b.lineTo(-44, 300); b.lineTo(-44, 150); b.cubicTo(-150, 110, -262, -60, -270, -400); b.close()
    c.drawPath(b, p); c.drawRect(skia.Rect.MakeXYWH(-220, 410, 440, 110), paint((44, 34, 28), a)); c.drawOval(skia.Rect.MakeXYWH(-270, -440, 540, 80), paint((110, 74, 20), a))
    c.restore()


def build_film(doc):
    L, E = doc.L, doc.E
    AL = json.loads((doc.dir / "audio/align.json").read_text()); PH = json.loads((doc.dir / "photos.json").read_text())["photos"]
    def W(i, word, nth=0):                       # letter share, for Devanagari
        vo = doc.seg[i]["vo"]; k = -1
        for _ in range(nth + 1):
            k = vo.find(word, k + 1)
            if k < 0: raise ValueError(f"{word} not in line {i}: {vo}")
        n = lambda s: len(re.sub(r"[\s।,.]", "", s)); f = n(vo[:k]) / n(vo)
        for (f0, _, t0), (f1, t1, _) in zip(AL[str(i)], AL[str(i)][1:]):
            if f < f1 - 1e-6: return L(i) + t0 + (t1 - t0) * (f - f0) / (f1 - f0) + .03
    film = Film(doc.duration, fps=30, look="slate"); add, cue = film.add, film.cue
    film.look.update(grain=.018, vignette=.45, glow=.24)
    def sh(t, x, y, z, rot=0., st=.5, r=None):
        z *= .88 if z > .7 else 1; st *= .8   # hero sits a little above centre: captions live below
        film.cam(t, x, y + 420 / z, z, rot); film.focus(t, x, y, r or 2100 / z, st)
    def big(txt, x, y, s, t, **k): k.setdefault("grunge", False); return add(BigText(txt, x, y, s, t, **k))
    cell = lambda i, j: (i * CW, j * CH)

    # ===================================================== centre: Wankhede (1-4)
    ax, ay = cell(0, 0)
    wank = add(Print("WSTA", ax, ay - 1500, 3500, rot=-.8, t_in=-1))
    for a0, a1 in [(W(1, "मुंबई"), W(4, "महेंद्र")), (L(22), L(25) - .1)]: big("FINAL KA DIN · WANKHEDE", ax, ay - 90, 250, a0, t_out=a1, bar=RED, bar_h=.95, shadow=False)
    score = [("SEHWAG", W(2, "सहवाग")), ("SACHIN", W(2, "सचिन")), ("GAMBHIR", None), ("KOHLI", W(2, "कोहली"))]
    t5, tD = W(3, "युवराज"), W(4, "धोनी"); tw = L(25) - .1
    def card(c, res, t, a):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-1700, -1330, 3400, 2660), 40, 40), paint((0, 0, 0), .5 * a, blur=60))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-1700, -1330, 3400, 2660), 40, 40), paint((20, 34, 58), a))
        c.drawRect(skia.Rect.MakeXYWH(-1700, -1330, 3400, 60), paint((250, 146, 40), a))
        for k, (nm, to) in enumerate(score):
            y = -880 + 470 * k; o = ramp(t, to, .3) if to else 0
            if nm == "GAMBHIR": o = ramp(t, W(24, "सत्तानवे"), .3)
            draw_text(c, res, nm, -1480, y, 330, "cond", WHITE, a * (1 - .55 * o), .03)
            if nm == "GAMBHIR" and t > W(24, "सत्तानवे"): draw_text(c, res, "97", 1480, y, 380, "cond", HILITE, a * o, .02, "right")
            elif o > 0: draw_text(c, res, "OUT", 1480, y, 300, "cond", (240, 84, 70), a * o, .04, "right")
            if o > 0: c.drawLine(-1500, y - 118, -1500 + (text_width(res, nm, 330, "cond", .03) + 40) * o, y - 118, paint((240, 84, 70), a, stroke=26))
        y = -880 + 470 * 4; u = ramp(t, t5, .3)
        if u > 0:
            c.drawRect(skia.Rect.MakeXYWH(-1700, y - 350, 3400 * u, 470), paint(HILITE, .95 * a)); f = ease_in_out(ramp(t, tD, .4))
            c.save(); c.clipRect(skia.Rect.MakeXYWH(-1700, y - 350, 3400, 470))
            draw_text(c, res, "YUVRAJ ?", -1480, y - 480 * f, 350, "cond", INKY, a * u, .03); draw_text(c, res, "DHONI", -1480, y + 480 * (1 - f), 350, "cond", INKY, a * (f > 0), .03)
            draw_text(c, res, "NO. 5", 1480, y, 300, "cond", INKY, a * u, .03, "right"); c.restore()
    add(Draw(ax, ay + 2080, 2300, L(2) + 1.1, card, t_out=tw, cues=[("pop", L(2) + 1.1, .7, {}), ("impact", tD, .4, {})] + [("snip", s[1], .6, {}) for s in score if s[1]]))
    add(Counter(ax, ay + 560, 600, 275, W(2, "दो सौ") - .1, dur=.9, prefix="TARGET ", t_out=tw))
    face = add(Print("D11", ax, ay - 1900, 2250, rot=1.6, t_in=W(4, "महेंद्र") + .1, t_out=L(5) + 1.2, label="MAHENDRA SINGH DHONI", label_t=W(4, "सिंह")))
    tt = E(4) + .2; big("DO RUN OUT", ax, ay - 3230, 800, tt, rgb=HILITE); cue("boom", tt, .55)
    sh(0, ax, ay - 1900, 1.25, -1.2, .35); sh(E(1), ax, ay - 1500, 1.04, -.5, .4)
    sh(W(2, "चाहिए"), ax, ay + 200, 1.0, 0); sh(W(2, "सहवाग") - .1, ax, ay + 1300, 1.0, .2); sh(E(2), ax, ay + 1700, 1.04, .3)
    sh(t5 + .3, ax, ay + 2200, 1.08, .3); sh(E(3), ax, ay + 2300, 1.14, .4)
    sh(W(4, "महेंद्र") + .5, ax, ay - 1300, 1.2, .8, .6); sh(W(4, "कप्तान"), ax, ay - 1200, 1.12, .6); sh(E(4), ax, ay - 1500, .98, .2); sh(tt + .9, ax, ay - 1900, .92, 0, .4)

    # ===================================================== Ranchi, Kharagpur (5-9)
    bx, by = cell(-1, -1); K = 21500
    d = doc.map("east"); fr = d["frame"]; m = add(GeoMap(d, K, origin=(bx - K * (fr[0] + fr[2]) / 2, by - 2000 - K * (fr[1] + fr[3]) / 2)))
    ran, kgp, ctg = m.place("Ranchi"), m.place("Kharagpur"), m.place("Chittagong")
    add(XMarker(*ran, "", W(5, "राँची"), size=2.0)); big("RANCHI", ran[0] + 150, ran[1] - 260, 280, W(5, "राँची"), rgb=INKY, shadow=False)
    def gloves(c, res, t, a):
        k = ramp(t, W(6, "रिफ़्लेक्स") - .3, .5)
        for sx in (-1, 1):
            c.save(); c.translate(sx * (560 - 160 * ease_out_back(k)), 200); c.scale(sx, 1); c.rotate(-8)
            for (fx, fh) in [(-250, 640), (-85, 760), (85, 740), (250, 600)]: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(fx - 78, -fh, 156, fh + 60), 78, 78), paint((226, 120, 36), a))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-345, -160, 690, 760), 150, 150), paint((240, 236, 226), a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-250, -90, 500, 480), 110, 110), paint((38, 78, 150), a))
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-370, 90, 190, 420), 95, 95), paint((226, 120, 36), a)); c.drawRect(skia.Rect.MakeXYWH(-300, 600, 600, 260), paint((205, 200, 188), a)); c.restore()
        ball(c, 0, -2100 + 1980 * ease_in_out(k), 200, a, t * 500 * (1 - k))
    gone = L(7) + .5
    add(Draw(bx, by + 1500, 2300, L(6) + .1, gloves, t_out=gone, cues=[("whoosh", W(6, "रिफ़्लेक्स") - .3, .5, {}), ("impact", W(6, "रिफ़्लेक्स") + .2, .35, {})]))
    add(Route(ran, kgp, W(7, "नौकरी") - .2, dur=1.0, bend=.18, width=34)); add(XMarker(*kgp, "", W(7, "खड़गपुर"), size=2.0)); big("KHARAGPUR", kgp[0] - 250, kgp[1] + 420, 260, W(7, "खड़गपुर"), rgb=INKY, shadow=False)
    tk = W(7, "खड़गपुर") + .2; tc = W(8, "क्रिकेट")
    def ticket(c, res, t, a):
        u = ease_out_back(ramp(t, tk, .45), 1.1); c.translate(0, 500 * (1 - u)); c.rotate(-3)
        p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-1700, -900, 3400, 1800), 50, 50)); h = skia.Path(); h.addCircle(-1700, 0, 170); h.addCircle(1700, 0, 170)
        if t > tc: h.addCircle(1330, -620, 95 * ramp(t, tc, .08))
        p = skia.Op(p, h, skia.PathOp.kDifference_PathOp); c.save(); c.translate(20, 50); c.drawPath(p, paint((0, 0, 0), .5 * a, blur=50)); c.restore(); c.drawPath(p, paint((226, 206, 160), a))
        c.drawPath(p, paint((150, 110, 60), .5 * a, stroke=12)); draw_text(c, res, "NAAM: M. S. DHONI", -1400, -470, 190, "mono", (70, 50, 34), a)
        draw_text(c, res, "TICKET EXAMINER", 0, 40, 360, "cond", (120, 36, 26), a, .02, "center"); draw_text(c, res, "KHARAGPUR · 2001", 0, 330, 210, "mono", (70, 50, 34), a, 0, "center")
        k = ramp(t, tc, .3); draw_text(c, res, "+ CRICKET", 0, 690, 280, "hand", (30, 60, 140), a * k, 0, "center")
    add(Draw(bx, by + 1200, 2600, tk, ticket, cues=[("pop", tk, .7, {}), ("snip", tc, .8, {})]))
    add(XMarker(*ctg, "", W(9, "इंडिया") + .2, size=2.0)); big("CHITTAGONG", ctg[0] - 420, ctg[1] - 260, 260, W(9, "इंडिया") + .2, rgb=INKY, shadow=False); add(Route(kgp, ctg, L(9) + .2, dur=1.0, bend=-.2, width=34))
    sh(L(5) + .5, bx + 700, by - 1500, .8, 0, .3); sh(E(5), ran[0] + 500, ran[1], 1.5, .4); sh(L(6) + .7, bx, by + 1000, 1.05, -.3); sh(E(6), bx, by + 1200, 1.12, -.6)
    sh(W(7, "नौकरी") + .3, bx, by - 1700, 1.02, 0, .3); sh(W(7, "टिकट"), bx, by + 900, 1.02, .3); sh(E(8), bx, by + 1000, 1.1, .5); sh(L(9) + .6, bx + 100, by - 1900, 1.0, 0, .3); sh(E(9) + .2, bx + 250, by - 1900, 1.04, .2, .4)

    # ===================================================== first run-out (10-11)
    cx, cy = cell(0, -1); S1 = (cx, cy - 650)
    big("23 DEC 2004", cx, cy - 2750, 640, L(10) - .1, type_on=.5); big("PEHLA MATCH", cx, cy - 2330, 330, W(10, "पहला"), rgb=SOFT)
    hit = W(11, "रन") - .05
    add(Draw(*S1, 2500, L(10) - .5, pitch(W(10, "गेंद") - .8, hit, 2300), cues=[("whoosh", hit - .5, .6, {}), ("impact", hit, .8, {})])); add(Stamp("RUN OUT", cx, S1[1] + 450, size=760, rot=-9, t_in=hit + .3, rgb=(255, 58, 44)))
    z0 = W(11, "ज़ीरो"); big("0", cx, cy + 2750, 2100, z0, hit=.5); big("RUN · 1 BALL", cx, cy + 3150, 300, z0 + .3, rgb=SOFT)
    sh(L(10) + .5, cx, cy - 1900, 1.0, -.4, .4); sh(W(10, "गेंद"), cx, cy - 900, 1.0, 0); sh(hit + .1, cx, cy - 800, 1.12, .5); sh(z0 - .1, cx, cy - 500, 1.05, .4); sh(z0 + .5, cx, cy + 1700, 1.02, 0); sh(E(11) + .9, cx, cy + 1800, 1.1, -.3)

    # ===================================================== 148, 183 (12-14)
    dx, dy = cell(1, -1); t148, t183 = W(12, "एक सौ अड़तालीस") - .2, W(13, "एक सौ तिरासी") - .2
    big("PAANCHVA MATCH", dx, dy - 3000, 360, L(12), rgb=SOFT); t123 = W(12, "एक सौ"); add(Counter(dx, dy - 1750, 1500, 148, t123, dur=max(1.0, t148 + .5 - t123))); big("PAKISTAN · 123 BALL", dx, dy - 1300, 330, W(12, "पाकिस्तान"), rgb=SOFT)
    add(Counter(dx, dy + 500, 1650, 183, t183, dur=1.1, suffix="*", rgb=HILITE)); big("SRI LANKA · JAIPUR", dx, dy + 980, 330, t183 + .5, rgb=SOFT)
    t172 = L(14) + .3; big("172", dx, dy + 2300, 900, t172); big("PURANA RECORD · GILCHRIST", dx, dy + 2680, 250, t172 + .15, rgb=SOFT); add(PenMark("strike", dx, dy + 1990, 1700, 60, t_in=W(14, "इतने"), dur=.35, width=60, rgb=(255, 58, 44)))
    sh(L(12) + .6, dx, dy - 2300, .95, .4, .45); sh(E(12), dx, dy - 2000, 1.08, .2); sh(t183 + .3, dx, dy + 200, 1.0, 0); sh(E(13), dx, dy + 200, 1.08, -.2); sh(L(14) + 1.0, dx, dy + 1500, .98, -.3); sh(E(14) + .2, dx, dy + 1700, 1.04, -.3)

    # ===================================================== 2007 (15-21)
    ex, ey = cell(1, 0); off = L(17) - .1
    big("MARCH 2007", ex, ey - 2850, 620, W(15, "दो हज़ार") - .1, t_out=off); big("BANGLADESH SE HAAR", ex, ey - 2430, 300, W(15, "बांग्लादेश"), t_out=off, rgb=SOFT); big("0", ex, ey - 900, 1700, W(15, "ज़ीरो"), t_out=L(16) + .1, hit=.4)
    tb = W(16, "हमला")
    def house(c, res, t, a):
        u = ease_in_out(ramp(t, L(16) + .1, 1.4)); sx = 22 * math.sin(t * 70) * (1 - ramp(t, tb, .5)) * (t > tb); c.translate(sx, 0); p = paint((150, 190, 240), a, stroke=26)
        segs = [((-1300, 1000), (-1300, -300)), ((-1300, -300), (1300, -300)), ((1300, -300), (1300, 1000)), ((-1300, 1000), (1300, 1000)), ((-1000, -300), (-1000, -1150)), ((-1000, -1150), (900, -1150)), ((900, -1150), (900, -300)),
                ((-900, 1000), (-900, 100)), ((-900, 100), (-350, 100)), ((-350, 100), (-350, 1000)), ((150, 600), (150, 50)), ((150, 50), (900, 50)), ((900, 50), (900, 600)), ((900, 600), (150, 600)), ((-600, -500), (-600, -950)), ((-600, -950), (500, -950)), ((500, -950), (500, -500)), ((500, -500), (-600, -500)),
                ((-1500, 1000), (-1500, -1400)), ((1500, 1000), (1500, -1400)), ((-1500, -700), (-1000, -700)), ((900, -700), (1500, -700))]
        for k, (q, r) in enumerate(segs):
            v = clamp(u * len(segs) - k)
            if v > 0: c.drawLine(*q, q[0] + (r[0] - q[0]) * v, q[1] + (r[1] - q[1]) * v, p)
        for k, pts in enumerate([[(1300, -100), (980, 120), (1080, 330), (700, 520), (820, 1000)], [(-1000, -900), (-700, -640), (-820, -420), (-480, -200), (-560, 100)], [(300, -1150), (180, -820), (360, -620), (220, -300)]]):
            v = ramp(t, tb + .12 * k, .18)
            if v > 0:
                q = skia.Path(); q.moveTo(*pts[0]); n = v * (len(pts) - 1)
                for j in range(1, len(pts)):
                    w = clamp(n - j + 1)
                    if w > 0: q.lineTo(pts[j - 1][0] + (pts[j][0] - pts[j - 1][0]) * w, pts[j - 1][1] + (pts[j][1] - pts[j - 1][1]) * w)
                c.drawPath(q, paint((236, 60, 46), a, stroke=44))
    add(Draw(ex, ey - 900, 2300, L(16) + .1, house, t_out=off, cues=[("pencil", L(16) + .1, .6, {}), ("impact", tb, .8, {}), ("snip", tb + .13, .6, {})])); film.shake(tb, 22, .5)
    add(Print("D08", ex, ey - 1800, 2500, rot=-1.4, t_in=off + .25, label="CAPTAIN DHONI · PHOTO 2008", label_t=W(17, "कप्तान")))
    t13 = W(18, "तेरह") - .15; add(Counter(ex, ey + 1080, 700, 13, t13, dur=.6, start=36, suffix=" RUN")); tr = [W(19, "जोगिंदर") + .8, W(20, "मिस्बाह") - .1, W(20, "कैच")]; ts = W(20, "स्कूप")
    def six(c, res, t, a):
        for k in range(6):
            x = (k - 2.5) * 590; o = ramp(t, L(18) + .5 + .1 * k, .25); c.drawCircle(x, 0, 235 * ease_out_back(o), paint((240, 236, 228), .9 * a * o, stroke=22))
            if k < 3 and t > tr[k]:
                q = ease_out_back(ramp(t, tr[k], .25)); c.drawCircle(x, 0, 235 * q, paint([(110, 110, 112), HILITE, (214, 40, 32)][k], a)); draw_text(c, res, ["0", "6", "W"][k], x, 110, 310, "cond", [WHITE, INKY, WHITE][k], a, 0, "center")
        u = ramp(t, ts, tr[2] - ts)
        if 0 < u < 1:
            f = lambda q: (-295 + 1500 * q, -4 * 1250 * q * (1 - q))
            for j in range(12): X, Y = f(max(0, u - j * .02)); c.drawCircle(X, Y, 90 - 5 * j, paint((255, 220, 190), (1 - j / 12) * .35 * a))
            ball(c, *f(u), 130, a, t * 700)
        v = ramp(t, tr[2], .5)
        if 0 < v < 1: c.drawCircle(1205, 0, 150 + 700 * v, paint(WHITE, (1 - v) * a, stroke=40))
    add(Draw(ex, ey + 1720, 2400, L(18) + .4, six, z=65, cues=[("ticks", L(18) + .5, .5, {}), ("impact", tr[2], .7, {})])); big("JOGINDER SHARMA", ex, ey + 2480, 400, W(19, "जोगिंदर") - .05, bar=HILITE, bar_h=.95, rgb=INKY, shadow=False)
    add(Stamp("CHAMPIONS", ex, ey + 3130, size=520, rot=-4, t_in=W(21, "वर्ल्ड") - .05, rgb=(240, 190, 50)))
    for k in range(4): cue("heartbeat", L(19) + k * .95, .5)
    sh(L(15) + .7, ex, ey - 2300, .98, .3); sh(W(15, "ज़ीरो") + .3, ex, ey - 1500, 1.04, 0); sh(E(16), ex, ey - 1100, 1.1, -.5); sh(L(17) + .7, ex, ey - 1700, 1.15, -.4, .55); sh(E(17), ex, ey - 1600, 1.05, -.2)
    sh(L(18) + .9, ex, ey + 1000, 1.0, 0); sh(E(19), ex, ey + 1500, 1.08, .3); sh(ts, ex, ey + 1300, 1.05, .2); sh(tr[2] + .2, ex + 150, ey + 1450, 1.12, .5); sh(W(21, "वर्ल्ड") + .3, ex, ey + 2200, .96, 0); sh(E(21) + .3, ex, ey + 2300, 1.0, -.2)

    # ===================================================== Test No. 1 (22), then the final again (23-26)
    jx, jy = cell(1, 1)
    big("TEST NO. 1", jx, jy + 420, 640, W(22, "नंबर") - .1, rgb=HILITE, hit=.4)
    if "KEEP" in doc.meta: add(Print("KEEP", jx, jy - 1500, 3300, rot=1.0, t_in=L(22) + .2, label="TEST CRICKET, 2010", label_t=L(22) + .7))
    else: big("DEC 2009", jx, jy - 2900, 640, L(22) + .1, type_on=.4); add(Counter(jx, jy - 700, 2300, 1, W(22, "टीम"), dur=.4, start=1)); big("INDIA · TEST RANKING", jx, jy - 280, 330, W(22, "टेस्ट"), rgb=SOFT)
    sh(L(22) + .7, jx, jy - 1700, 1.0, .5); sh(E(22), jx, jy - 700, .98, .2)
    cue("riser", L(23) - .8, .5, dur=1.2)
    sh(L(23) + .9, ax, ay - 1500, .95, 0, .4); sh(E(23), ax, ay - 1500, 1.1, -.4); sh(W(24, "सत्तानवे"), ax, ay + 1700, 1.05, 0); sh(E(24), ax, ay + 2100, 1.12, .3)
    end25 = L(26) - .05; six_t = W(25, "छक्का") - .35
    add(Print("WPAN", ax, ay + 1700, 3600, rot=.5, t_in=tw + .1, t_out=end25)); big("11 BALL · 4 RUN", ax, ay + 60 - 250, 460, W(25, "ग्यारह"), t_out=end25, bar=HILITE, bar_h=.95, rgb=INKY, shadow=False)
    def hitsix(c, res, t, a):
        u = ramp(t, six_t, 1.25); f = lambda q: (-150 + 1450 * q, 250 - 5200 * q + 2100 * q * q)
        if 0 < u < 1:
            for j in range(26):
                q = max(0, u - j * .014); X, Y = f(q); c.drawCircle(X, Y, (60 + 170 * q) * (1 - j / 30), paint((255, 226, 150), .22 * a * (1 - j / 26)))
            ball(c, *f(u), 60 + 190 * u, a, t * 900)
        v = ramp(t, six_t, .4)
        if 0 < v < 1: c.drawCircle(-150, 250, 80 + 700 * v, paint(WHITE, (1 - v) * a, stroke=50 * (1 - v) + 1))
    add(Draw(ax, ay + 1700, 5200, six_t - .3, hitsix, t_out=end25 + .5, z=66, cues=[("impact", six_t, 1.0, {}), ("whoosh", six_t + .1, .8, {})])); film.shake(six_t, 26, .4)
    sh(L(25) + .6, ax, ay + 1200, 1.02, 0); sh(six_t, ax, ay + 1500, 1.12, .3); sh(six_t + 1.0, ax + 200, ay - 900, .86, -.5, .3)
    t91 = L(26) + .1; add(Counter(ax, ay + 2050, 2000, 91, t91, dur=.8, suffix="*", rgb=HILITE)); big("NOT OUT · 79 BALL", ax, ay + 2520, 330, t91 + .5, rgb=SOFT); big("1983 → 2011", ax, ay + 3200, 480, W(26, "अट्ठाईस"), type_on=.6, font="label"); cue("boom", t91, .5)
    sh(t91 + .5, ax, ay + 1400, .95, 0, .4); sh(E(26) + .2, ax, ay + 1900, 1.02, .3, .4)

    # ===================================================== three trophies (27)
    gx, gy = cell(-1, 0); 
    if "BAT" in doc.meta: add(Print("BAT", gx, gy + 1500, 3800, rot=-1.0, t_in=L(27) + .2, label="CHAMPIONS TROPHY, 2013", label_t=W(27, "चैंपियंस")))
    else: big("2013", gx, gy + 1700, 1700, L(27) + .1, hit=.4); big("CHAMPIONS TROPHY", gx, gy + 2250, 420, W(27, "चैंपियंस"), rgb=HILITE)
    tc3 = [W(27, "तीनों") + .28 * k for k in range(3)]
    def cups(c, res, t, a):
        for k, (yr, nm) in enumerate([("2007", "T20 WC"), ("2011", "WORLD CUP"), ("2013", "CHAMPIONS T.")]):
            u = ramp(t, tc3[k], .4)
            if u > 0: x = (k - 1) * 1300; cup(c, x, -150, 1.35 * (.7 + .3 * ease_out_back(u)), a * u); draw_text(c, res, yr, x, 1000, 440, "cond", HILITE, a * u, .02, "center"); draw_text(c, res, nm, x, 1240, 190, "cond", SOFT, a * u, .04, "center")
    add(Draw(gx, gy - 1900, 2600, tc3[0] - .05, cups, cues=[("impact", x, .45, {}) for x in tc3]))
    sh(L(27) + .8, gx, gy + 1300, 1.0, -.4); sh(W(27, "तीनों") + .5, gx, gy - 1000, .95, 0, .4); sh(E(27) + .2, gx, gy - 1200, 1.0, .3, .4)

    # ===================================================== second run-out (28-32)
    hx, hy = cell(-1, 1); S2 = (hx, hy - 650); hit2 = W(30, "थ्रो") + .35
    big("JULY 2019", hx, hy - 2750, 640, L(28) - .1, type_on=.5); big("MANCHESTER · SEMIFINAL", hx, hy - 2330, 290, W(28, "मैनचेस्टर"), rgb=SOFT)
    add(Draw(*S2, 2500, L(28) - .5, pitch(W(29, "दूसरा") - .1, hit2, -2300), cues=[("whoosh", hit2 - .5, .7, {}), ("impact", hit2, 1., {})])); add(Counter(hx, hy + 2750, 2100, 50, W(29, "पचास") - .1, dur=.7)); big("RUN · 72 BALL", hx, hy + 3150, 300, W(29, "पचास") + .4, rgb=SOFT)
    add(Stamp("RUN OUT", hx, S2[1] + 450, size=760, rot=-9, t_in=max(W(31, "रन"), hit2 + .25), rgb=(255, 58, 44))); film.room_tone = [[0, L(29)], [L(33), film.duration]]
    for k in range(3): cue("heartbeat", W(29, "एक") + k * .8, .7)
    sh(L(28) + .7, hx, hy - 1900, 1.0, .4, .4); sh(E(28) + .1, hx, hy - 1700, 1.04, .2, .4); sh(W(29, "पचास") + .5, hx, hy + 1500, .98, 0); sh(W(29, "दूसरा"), hx, hy - 500, 1.0, 0); sh(hit2, hx, hy - 800, 1.15, -.5, .6); sh(E(31), hx, hy - 700, 1.2, -.7, .6); sh(E(31) + .5, hx, hy - 600, 1.1, -.4)
    add(StringLine((S1[0], S1[1] + 1200), (S2[0], S2[1] - 1250), W(32, "पहला") + .3, dur=2.2, sag=.02, width=60, persist=True))
    sh(L(32) + .9, cx - 300, cy - 200, .62, 0, .25); sh(E(32) - .9, hx + 500, hy - 1300, .62, 0, .25); sh(E(32) + .6, (cx + hx) / 2, (cy + hy) / 2, .345, 0, .1)

    # ===================================================== 19:29 (33) and the numbers (34)
    ix, iy = cell(0, 1); tq = W(33, "सात"); 
    def phone(c, res, t, a):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-1500, -700, 3000, 1400), 120, 120), paint((12, 12, 14), a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-1500, -700, 3000, 1400), 120, 120), paint((90, 90, 96), a, stroke=24))
        k = ramp(t, tq, .5); mn = int(29 * ease_out_cubic(ramp(t, tq, 1.3))); draw_text(c, res, f"19:{mn:02d}", 0, 270, 980, "cond", HILITE, a * k, .04, "center")
    add(Draw(ix, iy + 1700, 2200, tq - .4, phone, cues=[("clock", tq, .6, {"dur": 1.4})])); big("15 AUG 2020", ix, iy - 2950, 640, L(33), type_on=.5); P3 = ("D16", "DHONI, 2016") if "D16" in doc.meta else ("D11", "DHONI, 2011")
    add(Print(P3[0], ix, iy - 1050, 2150, rot=1.2, t_in=W(33, "इंस्टाग्राम") - .2, label=P3[1], label_t=W(33, "धोनी")))
    big("RETIRED", ix, iy + 3150, 760, W(33, "रिटायर"), hit=.5)
    sh(L(33) + .9, ix, iy - 2000, 1.0, 0, .4); sh(tq - .7, ix, iy - 2050, 1.04, .1, .4); sh(tq + .4, ix, iy + 1500, 1.0, -.2); sh(W(33, "इंस्टाग्राम") + .5, ix, iy - 900, 1.0, .3); sh(W(33, "रिटायर") + .3, ix, iy + 1900, .95, 0)
    for k, (v, nm, w) in enumerate([(538, "MATCH", "पाँच सौ"), (17266, "RUN", "सत्रह"), (195, "STUMPING", "एक सौ")]): add(Counter(jx, jy + 1520 + 800 * k, 540, v, W(34, w) - .1, dur=.9, suffix=" " + nm))
    sh(L(34) + .7, jx, jy + 1500, 1.0, 0, .45); sh(E(34), jx, jy + 2300, 1.02, .3, .45)
    sh(W(35, "टिकट"), jx - 2600, jy - 3600, .42, 0, .15); sh(E(35), 0, 200, .30, 0, .04); sh(E(35) + 4.6, 0, 0, .272, 0, .02); sh(film.duration, 0, 0, .27, 0, 0)
    def credits(c, res, t, a):
        a = ease_in_out(ramp(t, E(35) + 4.6, .9)); c.drawRect(skia.Rect.MakeXYWH(-15000, -20000, 30000, 40000), paint((8, 10, 14), a)); c.scale(3.7, 3.7)
        draw_text(c, res, "DO RUN OUT", 0, -1900, 560, "cond", HILITE, a, .03, "center"); draw_text(c, res, "PHOTOS · WIKIMEDIA COMMONS", 0, -1250, 170, "cond", SOFT, a, .05, "center")
        for k, (who, lic) in enumerate(sorted({(p.get("credit", "?"), p.get("license", "?")) for p in PH})): draw_text(c, res, f"{who} · {lic}", 0, -960 + 230 * k, 165, "label", WHITE, a, 0, "center")
        for k, s in enumerate(["PITCH, MAP AUR GRAPHICS: RECREATION", "AWAAZ: AI VOICE", "MAP DATA: NATURAL EARTH", "UNOFFICIAL FAN FILM"]): draw_text(c, res, s, 0, 900 + 240 * k, 165, "cond", SOFT, a, .04, "center")
    add(Draw(0, 0, 30000, E(35) + 4.5, credits, z=99))
    film.fade_in, film.fade_out = .5, 1.0
    return film
