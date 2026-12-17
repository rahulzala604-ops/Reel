#!/usr/bin/env python3
"""Text overlays for "Tum kya karoge?" story reels, drawn onto stills before assembly.

  tag     a small time/place label ("8 SAAL PEHLE") in the upper-left safe area
  choice  the ending card: dimmed + blurred still, question pill, A/B option cards,
          optional footer ("COMMENT MEIN A YA B") and banner ("PART 2 MEIN")

Usage:
  python3 tools/story_overlay.py tag IMAGE "8 SAAL PEHLE" -o OUT.png
  python3 tools/story_overlay.py choice IMAGE --question "TUM KYA KAROGE?" \
      --a "HAVELI RAKHO" --b "BETON KO LAUTAO" [--footer "..."] [--banner "PART 2 MEIN"] -o OUT.png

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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tag")
    t.add_argument("image"); t.add_argument("text"); t.add_argument("-o", required=True)
    c = sub.add_parser("choice")
    c.add_argument("image"); c.add_argument("--question", default="TUM KYA KAROGE?")
    c.add_argument("--a", required=True); c.add_argument("--b", required=True)
    c.add_argument("--footer"); c.add_argument("--banner"); c.add_argument("-o", required=True)
    args = ap.parse_args()
    img = Image.open(args.image).convert("RGB")
    out = tag(img, args.text) if args.cmd == "tag" else choice(img, args.question, args.a, args.b, args.footer, args.banner)
    out.save(args.o)
    print("wrote", args.o)


if __name__ == "__main__":
    main()
