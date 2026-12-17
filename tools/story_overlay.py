#!/usr/bin/env python3
"""Text overlays for "Tum kya karoge?" story reels, drawn onto stills before assembly.

  tag     a small time/place label ("8 SAAL PEHLE") in the upper-left safe area
  choice  the ending card: dimmed + blurred still, question pill, A/B option cards,
          optional footer ("COMMENT MEIN A YA B") and banner ("PART 2 MEIN")
  phone   a chat screen over the blurred still: contact name, status, one message (or typing dots);
          --outgoing puts the message on the right in a green "sent" bubble with ticks
  letter  a handwritten letter: first line readable, the rest faded (stays a secret)

Usage:
  python3 tools/story_overlay.py tag IMAGE "8 SAAL PEHLE" -o OUT.png
  python3 tools/story_overlay.py choice IMAGE --question "TUM KYA KAROGE?" \
      --a "HAVELI RAKHO" --b "BETON KO LAUTAO" [--footer "..."] [--banner "PART 2 MEIN"] -o OUT.png
  python3 tools/story_overlay.py phone IMAGE --name Papa --status "last seen 3 saal pehle" \
      [--clock "2:07 AM"] [--message "Beta, almari ke peeche wali deewar dekh."] [--outgoing] -o OUT.png
  python3 tools/story_overlay.py letter IMAGE "apne Chacha par kabhi bharosa mat karna." \
      [--greeting "Beta,"] [--faded-lines 6] -o OUT.png

Positions keep clear of the Reels UI (top 13%, bottom 22%, right 17%) and of the
caption band (~60-75% height), and allow for a 1.15x Ken Burns zoom.
"""
import argparse
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
FONT_B = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def pill(draw, box, fill, outline=None, width=0, radius=None):
    r = radius if radius is not None else (box[3] - box[1]) // 2
    draw.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def centered_text(draw, cx, cy, text, fnt, fill):
    l, t, r, b = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (r - l) / 2 - l, cy - (b - t) / 2 - t), text, font=fnt, fill=fill)


def tag(img, text):
    w, h = img.size
    d = ImageDraw.Draw(img, "RGBA")
    f = font(FONT_B, int(w * 0.04))
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    x, y = int(w * 0.09), int(h * 0.19)
    px, py = int(w * 0.025), int(w * 0.014)
    pill(d, (x, y, x + (r - l) + 2 * px, y + (b - t) + 2 * py), (15, 12, 30, 215),
         outline=(255, 214, 102, 255), width=max(2, w // 300), radius=int(w * 0.012))
    d.text((x + px - l, y + py - t), text, font=f, fill=(255, 214, 102, 255))
    return img


def choice(img, question, a, b, footer=None, banner=None):
    w, h = img.size
    base = img.filter(ImageFilter.GaussianBlur(w / 160))
    dark = Image.new("RGBA", img.size, (8, 6, 20, 150))
    base = Image.alpha_composite(base.convert("RGBA"), dark)
    d = ImageDraw.Draw(base, "RGBA")
    left, right = int(w * 0.09), int(w * 0.80)
    cx = (left + right) // 2

    fq = font(FONT, int(w * 0.052))
    centered_text(d, cx, int(h * 0.215), question, fq, (255, 255, 255, 255))

    fo = font(FONT, int(w * 0.046))
    fl = font(FONT, int(w * 0.05))
    card_h = int(h * 0.062)
    for i, (letter, text, col) in enumerate([("A", a, (255, 196, 64)), ("B", b, (255, 105, 135))]):
        top = int(h * (0.265 + i * 0.085))
        pill(d, (left, top, right, top + card_h), (20, 16, 38, 230), outline=col + (255,),
             width=max(3, w // 220), radius=int(w * 0.02))
        bx = left + int(w * 0.018)
        bs = card_h - int(w * 0.03)
        by = top + (card_h - bs) // 2
        pill(d, (bx, by, bx + bs, by + bs), col + (255,), radius=int(w * 0.012))
        centered_text(d, bx + bs / 2, by + bs / 2, letter, fl, (20, 16, 38, 255))
        tx = bx + bs + int(w * 0.03)
        l, t, r, bb = d.textbbox((0, 0), text, font=fo)
        d.text((tx - l, top + (card_h - (bb - t)) / 2 - t), text, font=fo, fill=(255, 255, 255, 255))

    if footer:
        ff = font(FONT_B, int(w * 0.034))
        centered_text(d, cx, int(h * 0.46), footer, ff, (255, 214, 102, 255))
    if banner:
        fb = font(FONT, int(w * 0.06))
        l, t, r, bb = d.textbbox((0, 0), banner, font=fb)
        bw, bh = (r - l) + int(w * 0.08), (bb - t) + int(w * 0.045)
        top = int(h * 0.50)
        pill(d, (cx - bw // 2, top, cx + bw // 2, top + bh), (190, 30, 60, 240), radius=int(w * 0.015))
        centered_text(d, cx, top + bh / 2, banner, fb, (255, 255, 255, 255))
    return base.convert("RGB")


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=fnt) <= width or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = word
    return lines + ([cur] if cur else [])


def backdrop(img, dim=140):
    w = img.size[0]
    base = img.filter(ImageFilter.GaussianBlur(w / 200)).convert("RGBA")
    return Image.alpha_composite(base, Image.new("RGBA", img.size, (6, 5, 16, dim)))


def phone(img, name, status, clock, message=None, outgoing=False):
    """A chat screen: header with contact name + status, and one bubble (incoming, or outgoing) or typing dots."""
    w, h = img.size
    base = backdrop(img, 120)
    d = ImageDraw.Draw(base, "RGBA")
    left, right, top, bot = int(w * 0.10), int(w * 0.78), int(h * 0.15), int(h * 0.57)
    pill(d, (left, top, right, bot), (14, 14, 22, 255), outline=(70, 70, 90, 255), width=max(4, w // 140),
         radius=int(w * 0.06))
    sx, sy = left + int(w * 0.03), top + int(w * 0.03)
    screen = (sx, sy, right - int(w * 0.03), bot - int(w * 0.03))
    pill(d, screen, (11, 20, 26, 255), radius=int(w * 0.04))
    fs = font(FONT_B, int(w * 0.026))
    d.text((sx + int(w * 0.04), sy + int(w * 0.02)), clock, font=fs, fill=(220, 220, 220, 255))
    hy = sy + int(w * 0.075)
    d.rectangle((screen[0], hy, screen[2], hy + int(w * 0.13)), fill=(24, 36, 44, 255))
    av = int(w * 0.09)
    ax, ay = sx + int(w * 0.04), hy + (int(w * 0.13) - av) // 2
    d.ellipse((ax, ay, ax + av, ay + av), fill=(120, 130, 150, 255))
    centered_text(d, ax + av / 2, ay + av / 2, name[:1].upper(), font(FONT, int(w * 0.05)), (20, 20, 30, 255))
    d.text((ax + av + int(w * 0.03), ay - int(w * 0.004)), name, font=font(FONT, int(w * 0.045)), fill=(255, 255, 255, 255))
    d.text((ax + av + int(w * 0.03), ay + int(w * 0.052)), status, font=font(FONT_B, int(w * 0.027)), fill=(255, 120, 120, 255))
    by = hy + int(w * 0.20)
    bx = sx + int(w * 0.04)
    if message:
        fm = font(FONT_B, int(w * 0.038))
        maxw = int((screen[2] - screen[0]) * 0.78)
        lines = wrap(d, message, fm, maxw)
        lh = int(w * 0.05)
        bw = max(d.textlength(l, font=fm) for l in lines) + int(w * 0.06)
        bh = lh * len(lines) + int(w * 0.075)
        fill = (38, 52, 60, 255)
        if outgoing:
            bx = screen[2] - int(w * 0.04) - bw
            fill = (0, 92, 75, 255)
        pill(d, (bx, by, bx + bw, by + bh), fill, radius=int(w * 0.03))
        for i, l in enumerate(lines):
            d.text((bx + int(w * 0.03), by + int(w * 0.022) + i * lh), l, font=fm, fill=(255, 255, 255, 255))
        fc = font(FONT_B, int(w * 0.022))
        tick_w = int(w * 0.04) if outgoing else 0
        sw = d.textlength(clock, font=fc)
        sx2 = bx + bw - sw - tick_w - int(w * 0.025)
        sy2 = by + bh - int(w * 0.04)
        d.text((sx2, sy2), clock, font=fc, fill=(170, 200, 195, 255) if outgoing else (170, 180, 185, 255))
        if outgoing:  # blue double tick ("seen"), drawn as lines: the fonts have no check-mark glyph
            u, lw = int(w * 0.011), max(2, w // 300)
            ty = sy2 + int(w * 0.016)
            for k in range(2):
                x0 = sx2 + sw + int(w * 0.012) + k * int(w * 0.012)
                d.line((x0, ty, x0 + u * 0.6, ty + u * 0.6, x0 + u * 1.6, ty - u * 0.7),
                       fill=(83, 189, 235, 255), width=lw, joint="curve")
    else:
        pill(d, (bx, by, bx + int(w * 0.2), by + int(w * 0.09)), (38, 52, 60, 255), radius=int(w * 0.03))
        for i in range(3):
            cx = bx + int(w * 0.05) + i * int(w * 0.05)
            r = int(w * 0.012)
            d.ellipse((cx - r, by + int(w * 0.045) - r, cx + r, by + int(w * 0.045) + r), fill=(200, 210, 215, 255))
    return base.convert("RGB")


def letter(img, first_line, rest_lines=6, greeting="Beta,"):
    """A handwritten letter: greeting, the first line readable, the rest faded squiggles (kept secret)."""
    w, h = img.size
    base = backdrop(img, 130)
    d = ImageDraw.Draw(base, "RGBA")
    left, right, top, bot = int(w * 0.10), int(w * 0.80), int(h * 0.15), int(h * 0.56)
    d.rounded_rectangle((left, top, right, bot), int(w * 0.01), fill=(243, 232, 205, 255))
    gap = int(w * 0.06)
    for y in range(top + int(w * 0.16), bot - int(w * 0.03), gap):
        d.line((left + int(w * 0.04), y, right - int(w * 0.04), y), fill=(190, 175, 150, 255), width=2)
    hand = font("/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf", int(w * 0.045))
    d.text((left + int(w * 0.05), top + int(w * 0.05)), greeting, font=hand, fill=(40, 40, 90, 255))
    lines = wrap(d, first_line, hand, right - left - int(w * 0.1))
    y = top + int(w * 0.16) - int(w * 0.055)
    for l in lines:
        d.text((left + int(w * 0.05), y), l, font=hand, fill=(150, 20, 30, 255))
        y += gap
    import random
    rnd = random.Random(7)
    for i in range(rest_lines):
        yy = y + i * gap + int(w * 0.02)
        if yy > bot - int(w * 0.04):
            break
        x = left + int(w * 0.05)
        while x < right - int(w * 0.1):
            seg = rnd.randint(int(w * 0.04), int(w * 0.12))
            d.line((x, yy, x + seg, yy - rnd.randint(-4, 4)), fill=(60, 60, 110, 90), width=max(3, w // 200))
            x += seg + int(w * 0.02)
    return base.convert("RGB")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tag")
    t.add_argument("image"); t.add_argument("text"); t.add_argument("-o", required=True)
    p = sub.add_parser("phone")
    p.add_argument("image"); p.add_argument("--name", required=True); p.add_argument("--status", default="")
    p.add_argument("--clock", default="2:07 AM"); p.add_argument("--message"); p.add_argument("-o", required=True)
    p.add_argument("--outgoing", action="store_true", help="message is sent by you: right side, green")
    l = sub.add_parser("letter")
    l.add_argument("image"); l.add_argument("first_line"); l.add_argument("-o", required=True)
    l.add_argument("--greeting", default="Beta,"); l.add_argument("--faded-lines", type=int, default=6)
    c = sub.add_parser("choice")
    c.add_argument("image"); c.add_argument("--question", default="TUM KYA KAROGE?")
    c.add_argument("--a", required=True); c.add_argument("--b", required=True)
    c.add_argument("--footer"); c.add_argument("--banner"); c.add_argument("-o", required=True)
    args = ap.parse_args()
    img = Image.open(args.image).convert("RGB")
    if args.cmd == "tag":
        out = tag(img, args.text)
    elif args.cmd == "phone":
        out = phone(img, args.name, args.status, args.clock, args.message, args.outgoing)
    elif args.cmd == "letter":
        out = letter(img, args.first_line, args.faded_lines, args.greeting)
    else:
        out = choice(img, args.question, args.a, args.b, args.footer, args.banner)
    out.save(args.o)
    print("wrote", args.o)


if __name__ == "__main__":
    main()
