#!/usr/bin/env python3
"""Crisp, large Noto emoji as PIL images: free picture building blocks when there are no AI credits.

The colour emoji font only holds ~128 px bitmaps, which blur when scaled up. This reads the
Noto Emoji SVGs instead (Google's noto-emoji artwork, Apache-2.0; packed as one sprite by the
MIT-licensed npm package @svgmoji/noto) and renders each one at any size with cairosvg.

  from emoji_art import emoji, sepia
  cup = emoji("☕", 600)            # RGBA PIL image, 600x600
  old = sepia(cup)                  # brown-toned, for flashbacks

First use downloads the sprite (~27 MB) to ~/.cache/noto-emoji/all.svg from registry.npmjs.org.
Needs: pip install cairosvg pillow.
CLI check:  python3 tools/emoji_art.py "☕🚂🎩" out.png
"""
import io
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import cairosvg
from PIL import Image, ImageOps

SPRITE = Path.home() / ".cache" / "noto-emoji" / "all.svg"
TARBALL = "https://registry.npmjs.org/@svgmoji/noto/-/noto-3.2.0.tgz"
_INDEX = None
_TEXT = None


def _ensure():
    if SPRITE.exists():
        return
    SPRITE.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tgz = Path(tmp) / "noto.tgz"
        subprocess.run(["curl", "-sSfL", "-o", str(tgz), TARBALL], check=True)
        with tarfile.open(tgz) as tf:
            member = tf.getmember("package/sprites/all.svg")
            SPRITE.write_bytes(tf.extractfile(member).read())


def _load():
    global _INDEX, _TEXT
    if _INDEX is not None:
        return
    _ensure()
    _TEXT = SPRITE.read_text(encoding="utf-8")
    _INDEX = {}
    for m in re.finditer(r'<svg\b[^>]*?\bid="([0-9A-F-]+)"', _TEXT):
        _INDEX[m.group(1)] = m.start()


def _element(start):
    """The <svg>...</svg> element starting at `start`, nested <svg> tags allowed."""
    depth, i = 0, start
    tag = re.compile(r"<svg\b|</svg>")
    for m in tag.finditer(_TEXT, start):
        depth += 1 if m.group(0) == "<svg" else -1
        if depth == 0:
            return _TEXT[start:m.end()]
    raise ValueError("unterminated svg")


def has(ch):
    _load()
    return _key(ch) is not None


def _key(ch):
    base = "-".join(f"{ord(c):04X}" for c in ch)
    for k in (base, base.replace("-FE0F", ""), base + "-FE0F"):
        if k in _INDEX:
            return k
    return None


def emoji(ch, size):
    """Render one emoji (a str, ZWJ sequences allowed) to an RGBA image `size` px wide (square for most;
    flags keep their own aspect)."""
    _load()
    key = _key(ch)
    if key is None:
        raise KeyError(f"no Noto SVG for {ch!r}")
    svg = _element(_INDEX[key])
    if "xlink:" in svg and "xmlns:xlink" not in svg[:svg.index(">")]:
        # the sprite declares xlink only on its root element; each piece needs it on its own
        svg = svg.replace("<svg ", '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1)
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=size)
    return Image.open(io.BytesIO(png)).convert("RGBA")


def sepia(img, dark=(58, 38, 20), light=(243, 230, 200), keep=0.0):
    """Brown-tone an RGBA image for an old-photo look; keep=0.2 keeps 20% of the original colour."""
    alpha = img.getchannel("A")
    toned = ImageOps.colorize(ImageOps.grayscale(img.convert("RGB")), dark, light).convert("RGBA")
    if keep:
        toned = Image.blend(toned, img.convert("RGBA"), keep)
    toned.putalpha(alpha)
    return toned


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    chars = [c for c in sys.argv[1] if c not in "\ufe0f\u200d"]
    tiles = [emoji(c, 256) for c in chars]
    sheet = Image.new("RGBA", (256 * len(tiles), 256), (255, 255, 255, 255))
    for i, t in enumerate(tiles):
        sheet.alpha_composite(t, (256 * i, 0))
    sheet.save(sys.argv[2])
    print("wrote", sys.argv[2])
