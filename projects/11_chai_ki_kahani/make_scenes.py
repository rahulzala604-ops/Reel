#!/usr/bin/env python3
"""Draws the 18 stills of "Chai Ki Asli Kahani" with code, no AI credits.

Present-day scenes: a night chai tapri in colour.  Flashback (1930s): sepia old-film look.
Pictures are Noto emoji (tools/emoji_art.py) plus simple PIL drawing.
Layout keeps clear of the Reels UI (top 13%, bottom 22%, right 17%) and of the caption band
(about 60-75% height): pictures live between y=250 and y=1130, x=50..880.

  python3 projects/11_chai_ki_kahani/make_scenes.py     -> images/s01.png ... s18.png
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from emoji_art import emoji, sepia  # noqa: E402

W, H = 1080, 1920
OUT = HERE / "images"
FD = "/usr/share/fonts/truetype/noto/"
SANS = FD + "NotoSans-Black.ttf"
SANS_B = FD + "NotoSans-ExtraBold.ttf"
SERIF = FD + "NotoSerif-Black.ttf"
SERIF_B = FD + "NotoSerif-Bold.ttf"
INK = (58, 38, 20)          # sepia dark
PAPER = (236, 220, 186)     # sepia light
SKIN = "\U0001F3FD"         # medium skin tone modifier
CX = 465                    # horizontal centre of the safe area (50..880)


def F(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- backgrounds
def night():
    """Deep indigo night with a warm bulb glow around the tapri."""
    y = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([18, 16, 46]), np.array([46, 30, 60])
    grad = (top * (1 - y) + bot * y)[:, None, :].repeat(W, 1)[:, :, 0, :] if False else None
    arr = np.zeros((H, W, 3))
    for c in range(3):
        arr[:, :, c] = top[c] * (1 - y) + bot[c] * y
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - CX) / 520.0) ** 2 + ((yy - 560) / 430.0) ** 2))
    arr += glow[:, :, None] * np.array([120, 80, 20])
    img = Image.fromarray(np.clip(arr, 0, 255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for _ in range(70):  # a few stars up high
        x, yv = rnd.randint(0, W), rnd.randint(0, 260)
        r = rnd.choice([1, 1, 2])
        d.ellipse((x - r, yv - r, x + r, yv + r), fill=(255, 245, 210, 200))
    return img


def day():
    """Warm present-day colour background (for 'today' and the ending)."""
    arr = np.zeros((H, W, 3))
    y = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([255, 196, 92]), np.array([238, 120, 60])
    for c in range(3):
        arr[:, :, c] = top[c] * (1 - y) + bot[c] * y
    return Image.fromarray(arr.astype("uint8")).convert("RGBA")


def paper():
    """Aged sepia paper: grain, vignette, a few film scratches, double print border."""
    rnd = np.random.default_rng(7)
    base = np.ones((H, W, 3)) * np.array(PAPER)
    base += rnd.normal(0, 9, (H, W, 1))
    yy, xx = np.mgrid[0:H, 0:W]
    v = ((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.38) / (H * 0.62)) ** 2
    base *= np.clip(1.08 - 0.55 * v, 0.45, 1.0)[:, :, None]
    img = Image.fromarray(np.clip(base, 0, 255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    r = random.Random(11)
    for _ in range(9):
        x = r.randint(30, W - 30)
        d.line((x, r.randint(0, 400), x + r.randint(-6, 6), r.randint(1100, H)), fill=INK + (35,), width=2)
    d.rectangle((38, 236, 902, 1150), outline=INK + (255,), width=6)
    d.rectangle((52, 250, 888, 1136), outline=INK + (150,), width=2)
    return img


# ---------------------------------------------------------------- drawing helpers
def put(img, ch, size, cx, cy, old=False, angle=0, shadow=True):
    """Paste emoji `ch` centred at (cx, cy)."""
    e = emoji(ch, size)
    if old:
        e = sepia(e, INK, PAPER, keep=0.08)
    if angle:
        e = e.rotate(angle, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - e.width / 2), int(cy - e.height / 2)
    if shadow:
        sh = Image.new("RGBA", e.size, (0, 0, 0, 0))
        sh.putalpha(e.getchannel("A").point(lambda a: a * 0.35))
        sh = sh.filter(ImageFilter.GaussianBlur(size / 30))
        img.alpha_composite(sh, (x + size // 40, y + size // 25))
    img.alpha_composite(e, (x, y))


def text_c(d, cx, y, text, fnt, fill, stroke=0, stroke_fill=None):
    l, t, r, b = d.textbbox((0, 0), text, font=fnt, stroke_width=stroke)
    d.text((cx - (r - l) / 2 - l, y - t), text, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return b - t


def headline(img, text, old=False, y=262, size=64):
    d = ImageDraw.Draw(img, "RGBA")
    if old:
        f = F(SERIF, size)
        l, t, r, b = d.textbbox((0, 0), text, font=f)
        pad = 22
        d.rectangle((CX - (r - l) / 2 - pad, y - 8, CX + (r - l) / 2 + pad, y + (b - t) + 18), fill=INK + (255,))
        text_c(d, CX, y + 4, text, f, PAPER)
    else:
        f = F(SANS, size)
        text_c(d, CX, y, text, f, (255, 214, 92), stroke=5, stroke_fill=(20, 14, 30))


def label(img, text, cx, cy, old=True, size=40, fill=None, box=True):
    d = ImageDraw.Draw(img, "RGBA")
    f = F(SERIF_B if old else SANS, size)
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    w, h = r - l, b - t
    if box:
        bg = INK + (230,) if old else (20, 16, 38, 230)
        d.rounded_rectangle((cx - w / 2 - 18, cy - h / 2 - 12, cx + w / 2 + 18, cy + h / 2 + 14), 10, fill=bg)
    d.text((cx - w / 2 - l, cy - h / 2 - t), text, font=f, fill=fill or (PAPER if old else (255, 255, 255)))


def wrap(d, text, fnt, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    return out + [cur]


def bubble(img, text, box, tail, size=50, hot=()):
    """Comic speech bubble. box=(x0,y0,x1) width-bounded, height auto; tail=(x,y) tip point.
    Words in `hot` are drawn red."""
    d = ImageDraw.Draw(img, "RGBA")
    f = F(SANS, size)
    x0, y0, x1 = box
    lines = wrap(d, text, f, x1 - x0 - 70)
    lh = int(size * 1.28)
    h = lh * len(lines) + 56
    y1 = y0 + h
    midx = (x0 + x1) / 2
    base = 0.5 * (x0 + x1)
    bx = min(max(tail[0], x0 + 60), x1 - 60)
    if tail[1] > y1:
        poly = [(bx - 34, y1 - 6), (bx + 34, y1 - 6), tail]
    else:
        poly = [(bx - 34, y0 + 6), (bx + 34, y0 + 6), tail]
    d.polygon(poly, fill=(255, 255, 255, 255), outline=(20, 16, 30, 255))
    d.rounded_rectangle((x0, y0, x1, y1), 38, fill=(255, 255, 255, 255), outline=(20, 16, 30, 255), width=6)
    d.polygon([(p[0], p[1] + (-4 if tail[1] > y1 else 4)) for p in poly[:2]] + [tail], fill=(255, 255, 255, 255))
    y = y0 + 26
    for line in lines:
        # word by word so 'hot' words can be coloured
        words = line.split()
        tw = d.textlength(line, font=f)
        x = midx - tw / 2
        for i, w in enumerate(words):
            col = (205, 30, 45) if w.strip(".,!?…'\"").upper() in hot else (25, 20, 35)
            d.text((x, y), w, font=f, fill=col)
            x += d.textlength(w + " ", font=f)
        y += lh


def tapri(img):
    """A small wooden chai stall: striped awning, posts, counter, kettle on a stove."""
    d = ImageDraw.Draw(img, "RGBA")
    # posts
    for x in (90, 840):
        d.rectangle((x - 12, 400, x + 12, 1010), fill=(92, 58, 30))
    # awning with stripes and scalloped edge
    d.polygon([(40, 360), (890, 360), (860, 450), (70, 450)], fill=(200, 40, 40))
    for i in range(9):
        x = 70 + i * 88
        d.polygon([(x + 10, 360), (x + 54, 360), (x + 50, 450), (x + 14, 450)], fill=(248, 236, 210))
    for i in range(10):
        x = 70 + i * 79
        d.pieslice((x, 425, x + 79, 485), 0, 180, fill=(200, 40, 40) if i % 2 == 0 else (248, 236, 210))
    # bulb
    d.line((CX, 450, CX, 505), fill=(30, 20, 20), width=4)
    d.ellipse((CX - 22, 500, CX + 22, 546), fill=(255, 236, 150))
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((CX - 120, 410, CX + 120, 640), fill=(255, 220, 120, 70))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(40)))
    # counter
    d.rectangle((60, 905, 880, 1010), fill=(120, 72, 36), outline=(60, 34, 16), width=5)
    for x in range(60, 880, 70):
        d.line((x, 905, x, 1010), fill=(96, 56, 26), width=3)
    d.rectangle((48, 888, 892, 912), fill=(150, 92, 46), outline=(60, 34, 16), width=4)


def charkha(img, cx, cy, r):
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK + (255,), width=10)
    d.ellipse((cx - r * 0.18, cy - r * 0.18, cx + r * 0.18, cy + r * 0.18), fill=INK + (255,))
    for k in range(12):
        a = k * math.pi / 6
        d.line((cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)), fill=INK + (255,), width=6)
    d.line((cx - r * 0.9, cy + r * 1.25, cx + r * 1.9, cy + r * 1.25), fill=INK + (255,), width=12)
    d.line((cx, cy, cx - r * 0.5, cy + r * 1.25), fill=INK + (255,), width=10)
    d.line((cx, cy, cx + r * 0.5, cy + r * 1.25), fill=INK + (255,), width=10)
    d.ellipse((cx + r * 1.45, cy + r * 0.85, cx + r * 1.85, cy + r * 1.2), outline=INK + (255,), width=6)
    d.line((cx, cy - r, cx + r * 1.65, cy + r * 0.87), fill=INK + (200,), width=3)


def packets(img, x, y, n=4):
    d = ImageDraw.Draw(img, "RGBA")
    f = F(SERIF, 30)
    for i in range(n):
        px = x + i * 120
        d.rectangle((px, y, px + 96, y + 140), fill=(214, 190, 146), outline=INK + (255,), width=5)
        d.polygon([(px, y), (px + 96, y), (px + 80, y - 22), (px + 16, y - 22)], fill=(190, 164, 120), outline=INK + (255,))
        text_c(d, px + 48, y + 30, "CHAI", f, INK + (255,))
        text_c(d, px + 48, y + 80, "1p", F(SERIF, 34), (120, 30, 20, 255))


def steam(img, cx, top, n=3, col=(255, 255, 255, 170)):
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(n):
        x0 = cx + (k - (n - 1) / 2) * 60
        pts = [(x0 + 22 * math.sin(t / 9), top - t * 2.2) for t in range(0, 70)]
        d.line(pts, fill=col, width=10, joint="curve")


def arrow(img, x0, y0, x1, y1, col=INK + (255,), w=12):
    d = ImageDraw.Draw(img, "RGBA")
    d.line((x0, y0, x1, y1), fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    s = w * 3.2
    d.polygon([(x1, y1), (x1 - s * math.cos(a - 0.5), y1 - s * math.sin(a - 0.5)),
               (x1 - s * math.cos(a + 0.5), y1 - s * math.sin(a + 0.5))], fill=col)


def finish(img, name, old=False):
    if old:  # gentle extra grain over everything for one film look
        g = np.random.default_rng(hash(name) % 1000).normal(0, 6, (H, W, 1))
        arr = np.clip(np.asarray(img.convert("RGB")).astype(float) + g, 0, 255).astype("uint8")
        img = Image.fromarray(arr)
    img.convert("RGB").save(OUT / f"{name}.png")
    print("wrote", name)


# ---------------------------------------------------------------- scenes
def s01():
    im = night()
    headline(im, "CHAI KI ASLI KAHANI", size=70)
    put(im, "☕", 560, CX, 800)
    put(im, "🎩", 330, CX - 10, 470, angle=-8)
    label(im, "angrezon ka business plan?", CX, 1090, old=False, size=44)
    finish(im, "s01")


def tapri_scene(name, who, text, hot=(), face_kaka="👴" + SKIN, face_rohan="🧑" + SKIN, extra=None):
    im = night()
    tapri(im)
    put(im, face_kaka, 300, 600, 760)              # Kaka behind the counter
    put(im, "🫖", 150, 790, 850, angle=-18)
    put(im, "☕", 120, 470, 860)
    put(im, face_rohan, 280, 210, 860)             # Rohan in front, left
    put(im, "🎒", 130, 85, 980, angle=10)
    if extra:
        extra(im)
    if who == "rohan":
        bubble(im, text, (70, 520, 560), (220, 700), hot=hot)
    else:
        bubble(im, text, (300, 500, 880), (600, 610), hot=hot)
    finish(im, name)


def s05():
    im = paper()
    headline(im, "CALCUTTA • 1930", old=True)
    put(im, "🏛", 520, CX, 640, old=True)
    put(im, "🚋", 300, 250, 960, old=True)
    put(im, "🚶" + SKIN, 200, 640, 980, old=True)
    put(im, "🚶" + SKIN, 170, 780, 1000, old=True)
    finish(im, "s05", old=True)


def s06():
    im = paper()
    headline(im, "CHAI KE BAAGAAN", old=True)
    put(im, "☀", 170, 160, 420, old=True, shadow=False)
    for row, y in enumerate((560, 700, 840)):
        for k in range(6):
            put(im, "🌿", 130, 110 + k * 145 + (row % 2) * 60, y, old=True, shadow=False)
    put(im, "👳" + SKIN, 230, 260, 760, old=True)
    put(im, "👳" + SKIN, 230, 640, 900, old=True)
    put(im, "🧺", 140, 380, 880, old=True)
    put(im, "🧺", 140, 770, 1010, old=True)
    put(im, "🪙", 120, 760, 440, old=True)
    label(im, "kuch paise", 760, 540, size=34)
    finish(im, "s06", old=True)


def s07():
    im = paper()
    headline(im, "SAARI FASAL ENGLAND KO", old=True, size=56)
    put(im, "🚢", 520, 560, 640, old=True)
    for i, (x, y) in enumerate([(160, 900), (290, 900), (420, 900), (225, 780), (355, 780), (290, 660)]):
        put(im, "📦", 140, x, y, old=True, shadow=False)
    label(im, "UGAATE THE... PEETE NAHI", CX, 1060, size=42)
    finish(im, "s07", old=True)


def s08():
    im = paper()
    headline(im, "MAHAMANDI", old=True, size=72)
    put(im, "📉", 300, 700, 500, old=True)
    pos = []
    for row in range(4):
        for k in range(6 - row):
            pos.append((130 + k * 120 + row * 60, 1010 - row * 112))
    for x, y in pos:
        put(im, "📦", 130, x, y, old=True, shadow=False)
    label(im, "BINA BIKI CHAI", 260, 470, size=42)
    finish(im, "s08", old=True)


def s09():
    im = paper()
    headline(im, "NAYE GRAHAK?", old=True, size=70)
    for x in (210, 420):
        put(im, "😰", 200, x, 560, old=True)
        put(im, "🎩", 170, x, 430, old=True, angle=6)
    put(im, "💸", 160, 660, 470, old=True)
    arrow(im, 330, 720, 560, 860)
    for k, x in enumerate((540, 680, 820)):
        put(im, ("👨", "👩", "👳")[k] + SKIN, 170, x - 40, 950, old=True)
    label(im, "HINDUSTANI!", 640, 1080, size=46)
    finish(im, "s09", old=True)


def s10():
    im = paper()
    headline(im, "STATION PAR MUFT CHAI!", old=True, size=56)
    put(im, "🚂", 470, 360, 560, old=True)
    for k, x in enumerate((180, 360, 540, 720)):
        put(im, "☕", 130, x, 860, old=True)
    put(im, "🙋" + SKIN, 190, 720, 600, old=True)
    label(im, "MUFT!", 760, 430, size=50)
    put(im, "🧍" + SKIN, 150, 200, 1020, old=True)
    put(im, "🧍" + SKIN, 150, 560, 1020, old=True)
    finish(im, "s10", old=True)


def s11():
    im = paper()
    headline(im, "GAON-GAON CHAI-GAADI", old=True, size=58)
    put(im, "🛖", 220, 180, 520, old=True)
    put(im, "🛖", 190, 720, 470, old=True)
    put(im, "🚐", 460, CX, 800, old=True)
    put(im, "♨", 170, CX + 40, 560, old=True, shadow=False)
    for x in (120, 280, 640, 800):
        put(im, "🌾", 120, x, 1050, old=True, shadow=False)
    finish(im, "s11", old=True)


def s12():
    im = paper()
    headline(im, "EK PAISE KA PACKET", old=True, size=60)
    put(im, "⚖", 300, 260, 560, old=True)
    label(im, "KIRANA DUKAAN", 260, 740, size=36)
    packets(im, 120, 820)
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((520, 380, 860, 760), fill=(244, 232, 204, 255), outline=INK + (255,), width=8)
    text_c(d, 690, 410, "CHAI SE", F(SERIF, 46), INK + (255,))
    put(im, "💪", 120, 610, 545, old=True, shadow=False)
    text_c(d, 760, 515, "TAAKAT", F(SERIF, 40), (120, 30, 20, 255))
    put(im, "❤", 110, 610, 680, old=True, shadow=False)
    text_c(d, 760, 655, "SEHAT", F(SERIF, 40), (120, 30, 20, 255))
    finish(im, "s12", old=True)


def s13():
    im = paper()
    headline(im, "AZAADI KI LADAAI", old=True, size=64)
    put(im, "🕊", 200, 700, 440, old=True)
    xs = [130, 260, 390, 540, 670, 800]
    people = ["👨", "👩", "👳", "🧓", "👩", "👨"]
    for x, p in zip(xs, people):
        put(im, p + SKIN, 150, x, 980, old=True)
    put(im, "✊" + SKIN, 180, 230, 470, old=True)
    put(im, "☕", 300, CX, 700, old=True)
    label(im, "SABKO JODNE WALI CHEEZ?", CX, 1090, size=40)
    finish(im, "s13", old=True)


def s14():
    im = paper()
    headline(im, "GANDHIJI KI CHETAVANI", old=True, size=58)
    charkha(im, 250, 560, 150)
    put(im, "📖", 220, 690, 520, old=True)
    put(im, "☕", 200, 690, 800, old=True)
    d = ImageDraw.Draw(im, "RGBA")
    d.line((590, 700, 790, 900), fill=(150, 30, 20, 255), width=18)
    d.line((790, 700, 590, 900), fill=(150, 30, 20, 255), width=18)
    put(im, "⏰", 170, 260, 980, old=True)
    label(im, "PAR DER HO CHUKI THI", 600, 1060, size=40)
    finish(im, "s14", old=True)


def s15():
    im = day()
    headline(im, "AAJ", size=80)
    d = ImageDraw.Draw(im, "RGBA")
    text_c(d, CX, 390, "80%", F(SANS, 230), (255, 255, 255), stroke=10, stroke_fill=(120, 40, 20))
    label(im, "BHARAT KHUD PEETA HAI", CX, 700, old=False, size=46)
    put(im, "🏠", 200, 190, 900)
    put(im, "☕", 220, CX, 900)
    put(im, "🚉", 200, 740, 900)
    finish(im, "s15")


def s18():
    im = night()
    headline(im, "DIN MEIN KITNI CHAI?", size=66)
    put(im, "☕", 520, CX, 720)
    steam(im, CX, 470)
    label(im, "COMMENT KARO", CX, 1030, old=False, size=50)
    put(im, "👇", 120, CX, 1110, shadow=False)
    finish(im, "s18")


def main():
    OUT.mkdir(exist_ok=True)
    s01()
    tapri_scene("s02", "rohan", "Kaka, ek cutting!")
    tapri_scene("s03", "kaka", "Chai nahi beta, PARAMPARA hai!", hot={"PARAMPARA"})
    tapri_scene("s04", "rohan", "Parampara? Kab se?", hot={"KAB", "SE"},
                extra=lambda im: put(im, "❓", 120, 360, 740, shadow=False, angle=12))
    s05(); s06(); s07(); s08(); s09(); s10(); s11(); s12(); s13(); s14(); s15()
    tapri_scene("s16", "rohan", "Matlab parampara... ek ADVERTISEMENT thi?", hot={"ADVERTISEMENT"},
                extra=lambda im: put(im, "❗", 120, 360, 740, shadow=False, angle=12))
    tapri_scene("s17", "kaka", "Shuruaat unki thi... par ye tapri SAB HAMARA hai.", hot={"SAB", "HAMARA"},
                extra=lambda im: put(im, "❤", 110, 760, 640, shadow=False))
    s18()


if __name__ == "__main__":
    main()
