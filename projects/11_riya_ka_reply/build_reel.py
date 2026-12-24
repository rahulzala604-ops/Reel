#!/usr/bin/env python3
"""Riya Ka Reply: realistic stills -> moving horror reel.

Draws every frame itself (camera sway, chat / video-call screen, rain, flicker, lights-out,
glitch, grain), mixes voice + SFX + ducked music, then captions/exports with ffmpeg-skill.
Usage: python3 build_reel.py            (writes final/Riya_Ka_Reply.mp4)
       python3 build_reel.py --still 12.5 out.png   (one frame, to check a moment)
"""
import os, subprocess, sys
from multiprocessing import Pool
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

cv2.setNumThreads(1)
B = Path(__file__).resolve().parent
W, H, FPS, SR = 1080, 1920, 30, 48000
SKILL = Path.home() / ".claude/skills/ffmpeg-skill/scripts"
FD = "/usr/share/fonts/truetype/noto/NotoSans-"

# --- voice phrases: file, in, out (s), speed, gap before (s), captions [(share of phrase, text)] ---
V = {
 "v1a": ("v1", 0.00, 6.32, 1.10, 0.15, [(.31, "Shaadi se ek raat pehle"), (.30, "Riya ne apni ring ki photo"), (.39, "apne gareeb ex | Aarav ko bheji")]),
 "v1b": ("v1", 6.78, 8.45, 1.08, 0.25, [(1, "Reply 2 second | mein aa gaya")]),
 "v1c": ("v1", 8.85, 10.70, 1.0, 0.30, [(1, '"Bahut khoobsurat | lag rahi ho"')]),
 "v2a": ("v2", 0.00, 5.10, 1.06, 0.80, [(.28, "Par dikkat yeh thi..."), (.33, "ki Aarav ko mare hue"), (.39, "6 MAHINE | ho chuke the")]),
 "v2b": ("v2", 5.55, 9.50, 1.10, 0.35, [(.30, "6 mahine pehle"), (.70, "Riya ne use sabke saamne | zaleel kiya tha")]),
 "v3a": ("v3_riya", 0.00, 1.95, 1.0, 0.20, [(1, '"Teri AUKAT kya hai?"')]),
 "v3b": ("v3_riya", 2.44, 3.95, 1.0, 0.25, [(1, '"Pyar se pet nahi bharta"')]),
 "v4a": ("v4", 0.00, 2.62, 1.05, 0.45, [(.36, "Usi raat..."), (.64, "Aarav ka accident ho gaya")]),
 "v4b": ("v4", 2.82, 4.50, 1.05, 0.55, [(1, "Riya ne mud kar bhi | nahi dekha")]),
 "v4c": ("v4", 4.70, 6.52, 1.05, 0.45, [(.32, "Aur aaj..."), (.68, "USI ka message?")]),
 "v4d": ("v4", 6.70, 8.62, 1.05, 0.20, [(1, "Riya ne gusse mein | video call laga di")]),
 "v5a": ("v5", 0.00, 2.08, 1.0, 0.70, [(.5, "Ek ring..."), (.5, "do ring...")]),
 "v5b": ("v5", 2.52, 3.30, 1.0, 0.35, [(1, "Call uth gaya")]),
 "v5c": ("v5", 3.66, 5.28, 1.0, 0.40, [(1, "Screen poori KAALI thi")]),
 "v5d": ("v5", 5.55, 8.50, 1.04, 0.35, [(.40, "Bas geeli mitti..."), (.60, "aur toote kaanch ki awaaz")]),
 "v6a": ("v6_aarav", 0.00, 3.05, 1.0, 0.80, [(.38, '"Riya...'), (.62, 'ring toh bahut | mehngi hai"')]),
 "v6b": ("v6_aarav", 3.60, 6.80, 1.0, 0.30, [(.55, '"Par mere hisse ka DHOKA...'), (.45, 'abhi BAAKI hai"')]),
 "v7a": ("v7", 0.00, 2.18, 1.05, 0.50, [(1, "Achanak kamre ki | light band ho gayi")]),
 "v7b": ("v7", 2.33, 4.62, 1.0, 0.45, [(.42, "Aur sheeshe pe..."), (.58, "kisi ne HAATH rakha")]),
 "v7c": ("v8", 0.00, 2.22, 1.0, 0.70, [(1, "Us raat Riya ke saath | kya hua?")]),
 "v7d": ("v8", 2.58, 4.88, 1.0, 0.25, [(.55, "Yeh pata chalega..."), (.45, "PART 2 mein")]),
 "v7e": ("v8", 5.22, 7.42, 1.0, 0.30, [(.50, "Part 2 ke liye..."), (.50, "abhi FOLLOW kar lo")]),
}
V = {k: (v[0], v[1], v[2], v[3] * (1.0 if k[:2] == "v6" else 1.08 if k[:2] != "v3" else 1.04), v[4] * .85 if k != "v2a" else v[4], v[5]) for k, v in V.items()}  # overall pace
T, t = {}, 0.0
for k, (f, a, b, sp, gap, _) in V.items():
    t += gap; T[k] = (t, t + (b - a) / sp); t = T[k][1]
END = t + 0.9
s, e = lambda k: T[k][0], lambda k: T[k][1]

# --- shots: name, start time ---
SHOTS = [("ring", 0), ("chat", e("v1a") + .05), ("black", e("v1c") + .12), ("garland", s("v2a") - .05),
 ("party", s("v2b") - .1), ("cold", s("v3a") - .1), ("rain", s("v4a") - .3), ("mud", e("v4a") + .22),
 ("angry", s("v4c") - .15), ("calling", e("v4d") + .1), ("callblack", s("v5c") - .15), ("dread", s("v5d") - .1),
 ("aarav", s("v6a") - .6), ("lightsoff", s("v7a") - .2), ("mirror", s("v7b") - .1), ("cta", s("v7c") - .15)]
ENDS = [x[1] for x in SHOTS[1:]] + [END]
LIGHT_OUT = s("v7a") + 1.45

def F(sz, w="ExtraBold"): return ImageFont.truetype(f"{FD}{w}.ttf", sz)
_c = {}
def img(n):
    if n not in _c:
        im = cv2.imread(str(B / "images" / f"{n}.png"))
        im = cv2.resize(im, (1296, 2322), interpolation=cv2.INTER_LANCZOS4)  # 1.2x headroom
        _c[n] = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2.2), -.35, 0)
    return _c[n]

def cam(im, t, z0, z1, p, cx=.5, cy=.5, sway=1., cx1=None, cy1=None):
    """Zoom z0->z1 around a (moving) focus point, with slow handheld drift."""
    p = p * p * (3 - 2 * p) * .35 + p * .65
    z = z0 + (z1 - z0) * p
    cx += ((cx1 if cx1 is not None else cx) - cx) * p
    cy += ((cy1 if cy1 is not None else cy) - cy) * p
    h, w = im.shape[:2]
    k = max(W / w, H / h) * z
    dx = sway * (5 * np.sin(t * 1.3) + 3 * np.sin(t * 2.9 + 1)); dy = sway * (6 * np.sin(t * 1.1 + 2) + 3 * np.sin(t * 2.3))
    a = np.radians(sway * .22 * np.sin(t * .9))
    # keep the crop inside the picture
    hw, hh = W / 2 / k + 14, H / 2 / k + 14
    X = np.clip(cx * w + dx / k, min(hw, w / 2), max(w - hw, w / 2)); Y = np.clip(cy * h + dy / k, min(hh, h / 2), max(h - hh, h / 2))
    c, sn = k * np.cos(a), k * np.sin(a)
    M = np.float32([[c, -sn, W / 2 - c * X + sn * Y], [sn, c, H / 2 - sn * X - c * Y]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# --- phone screen contents (590x1280), composited into the green screen plate ---
SW, SH = 590, 1280
def ui_chat(t0, now):
    typing_at, msg_at = t0 + .35, s("v1c") - .12
    im = Image.new("RGB", (SW, SH), (11, 20, 26)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, SW, 175), fill=(31, 44, 52)); d.text((34, 14), "2:07", font=F(24), fill="white")
    face = Image.open(B / "images/03_garland.png").convert("RGB").crop((285, 365, 505, 585)).resize((84, 84))
    m = Image.new("L", (84, 84), 0); ImageDraw.Draw(m).ellipse((0, 0, 83, 83), fill=255); im.paste(face, (30, 74), m)
    d.text((134, 70), "Aarav", font=F(38), fill="white")
    typing = typing_at < now < msg_at
    d.text((134, 120), "typing..." if typing else ("online" if now >= msg_at else "last seen 24 June"), font=F(25, "Medium"), fill=(0, 200, 140) if typing or now >= msg_at else (150, 165, 172))
    d.rounded_rectangle((160, 215, 562, 745), 24, fill=(0, 92, 75))
    im.paste(Image.open(B / "images/01_ring.png").convert("RGB").crop((420, 540, 690, 880)).resize((378, 476)), (172, 227))
    d.text((400, 706), "2:07 AM", font=F(22, "Medium"), fill=(190, 220, 210))
    for o in (0, 10): d.line([(512 + o, 722), (519 + o, 729), (533 + o, 712)], fill=(83, 189, 235), width=3)
    if typing:
        d.rounded_rectangle((28, 785, 160, 855), 30, fill=(31, 44, 52))
        for i in range(3):
            y = 820 - 8 * max(0, np.sin(now * 9 - i * .9)); d.ellipse((58 + i * 27, y - 7, 72 + i * 27, y + 7), fill=(170, 185, 190))
    if now >= msg_at:
        d.rounded_rectangle((28, 785, 520, 940), 28, fill=(31, 44, 52))
        d.text((56, 796), "Bahut khoobsurat", font=F(44, "SemiBold"), fill="white"); d.text((56, 850), "lag rahi ho", font=F(44, "SemiBold"), fill="white")
        d.text((400, 898), "2:07 AM", font=F(22, "Medium"), fill=(150, 165, 172))
    d.rounded_rectangle((24, 1180, 490, 1250), 35, fill=(31, 44, 52)); d.ellipse((505, 1180, 575, 1250), fill=(0, 168, 132))
    d.text((60, 1192), "Message", font=F(30, "Medium"), fill=(130, 145, 152))
    return im

def ui_call(now):
    con = now >= s("v5b") + .15
    if con:
        im = Image.new("RGB", (SW, SH), (3, 4, 5))
    else:
        im = Image.open(B / "images/03_garland.png").convert("RGB").crop((230, 330, 562, 1050)).resize((SW, SH)).resize((5, 9), Image.BOX).resize((SW, SH), Image.BICUBIC).point(lambda v: int(v * .45))
        face = Image.open(B / "images/03_garland.png").convert("RGB").crop((285, 365, 505, 585)).resize((230, 230))
        m = Image.new("L", (230, 230), 0); ImageDraw.Draw(m).ellipse((0, 0, 229, 229), fill=255)
        d = ImageDraw.Draw(im); r = 125 + 26 * ((now * 1.1) % 1); d.ellipse((295 - r, 485 - r, 295 + r, 485 + r), outline=(120, 140, 140), width=4); im.paste(face, (180, 370), m)
    d = ImageDraw.Draw(im)
    d.text((295, 170), "Aarav", font=F(60), fill="white", anchor="mm")
    d.text((295, 235), f"00:0{min(9, int(now - s('v5b') - .15) + 1)}" if con else "Ringing...", font=F(32, "Medium"), fill=(200, 210, 210), anchor="mm")
    for x, col in ((130, (60, 66, 70)), (295, (225, 45, 50)), (460, (60, 66, 70))): d.ellipse((x - 52, 1078, x + 52, 1182), fill=col)
    d.rounded_rectangle((265, 1121, 325, 1139), 8, fill="white")
    d.rounded_rectangle((104, 1112, 144, 1148), 6, fill="white"); d.polygon([(148, 1130), (162, 1116), (162, 1144)], fill="white")
    d.rounded_rectangle((449, 1102, 471, 1138), 11, fill="white"); d.arc((438, 1112, 482, 1150), 0, 180, fill="white", width=5)
    return im

_plate = None
def phone(ui, t, z0, z1, p, shake=0):
    global _plate
    if _plate is None:
        im = cv2.imread(str(B / "images/02_phone_plate.png")).astype(np.float32)
        S = 2.0; im = np.clip(cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC), 0, 255)
        o = np.maximum(im[..., 0], im[..., 2]); key = im[..., 1] - o
        a = np.clip((key - 25) / 90, 0, 1); box = np.zeros_like(a); box[820:1770, 545:1040] = 1; a *= box
        im[..., 1] = np.where(cv2.dilate(box, np.ones((9, 9))) > 0, np.minimum(im[..., 1], o + 4), im[..., 1])
        q = np.float32([[284, 420], [476.5, 420], [480, 874], [292, 874]]) * S
        _plate = im, a[..., None], cv2.getPerspectiveTransform(np.float32([[0, 0], [SW, 0], [SW, SH], [0, SH]]), q)
    im, a, M = _plate
    scr = cv2.warpPerspective(cv2.cvtColor(np.asarray(ui), cv2.COLOR_RGB2BGR), M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA).astype(np.float32)
    fr = (im * (1 - a) + scr * a).astype(np.uint8)
    jx = shake * .0035 * np.sin(t * 190)
    return cam(fr, t, z0, z1, p, .505 + jx, .515, .7)

def rain(fr, t, seed, n=170, a=.5):
    r = np.random.default_rng(seed); lay = np.zeros((H, W), np.uint8)
    x = r.uniform(-100, W, n); y0 = r.uniform(0, H + 300, n); v = r.uniform(2300, 3600, n); L = r.uniform(50, 150, n); c = r.integers(60, 170, n)
    for i in range(n):
        y = (y0[i] + v[i] * t) % (H + 300) - 200
        cv2.line(lay, (int(x[i]), int(y)), (int(x[i] + L[i] * .1), int(y + L[i])), int(c[i]), 1 if c[i] < 130 else 2, cv2.LINE_AA)
    return cv2.add(fr, cv2.cvtColor((cv2.GaussianBlur(lay, (3, 3), 0) * a).astype(np.uint8), cv2.COLOR_GRAY2BGR))

def glow(fr, cx, cy, rad, amt, col=(120, 190, 255)):
    y, x = np.mgrid[0:H:8, 0:W:8]; g = np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * rad ** 2)).astype(np.float32)
    g = cv2.resize(g, (W, H))[..., None] * amt
    return np.clip(fr + fr * g * 1.2 + g * np.float32(col) * .15, 0, 255).astype(np.uint8)

def glitch(fr, t, amt):
    r = np.random.default_rng(int(t * 15)); out = fr.copy(); o = int(4 + 16 * amt)
    out[..., 2] = np.roll(fr[..., 2], o, 1); out[..., 0] = np.roll(fr[..., 0], -o, 1)
    for _ in range(int(9 * amt)):
        y = r.integers(0, H - 90); h = r.integers(8, 80); out[y:y + h] = np.roll(out[y:y + h], int(r.integers(-130, 130) * amt), 1)
    return out

def text(fr, items):
    """items: (x-centre, y-centre, text, size, fill, box fill or None, box outline or None)"""
    im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im, "RGBA")
    for x, y, s_, sz, fill, bx, ol in items:
        f = F(sz, "Black"); l, tp, r, b = d.textbbox((x, y), s_, font=f, anchor="mm")
        if bx: d.rounded_rectangle((l - 28, tp - 20, r + 28, b + 20), 18, fill=bx, outline=ol, width=4)
        d.text((x, y), s_, font=f, fill=fill, anchor="mm", stroke_width=0 if bx else 6, stroke_fill=(0, 0, 0, 255))
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)

yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - .42 * np.clip(((xx - W / 2) / (W * .72)) ** 2 + ((yy - H / 2) / (H * .66)) ** 2, 0, 1)).astype(np.float32)[..., None]
GOLD, YEL = (255, 214, 102, 255), (255, 210, 0, 255)

def frame(n):
    t = n / FPS
    i = max(j for j, x in enumerate(SHOTS) if t >= x[1] - 1e-6)
    name, a, b = SHOTS[i][0], SHOTS[i][1], ENDS[i]
    p, u = (t - a) / (b - a), t - a
    gain, grain = 1., 3.5
    if name == "ring":
        snap = 3.0
        if t < snap: fr = cam(img("01_ring"), t, 1.12, 1.24, t / snap, .53, .40)
        else: fr = cam(img("01_ring"), t, 1.95, 2.2, (t - snap) / (b - snap), .70, .52, 1.2)
        if snap <= t < snap + .22: gain = 1 + 3.2 * (1 - (t - snap) / .22)
        if t < snap: fr = text(fr, [(W / 2, 330, "USNE GAREEB BOLKE", 74, "white", None, None), (W / 2, 425, "CHHOD DIYA...", 74, "white", None, None), (W / 2, 535, "PAR REPLY ABHI BHI AAYA", 62, YEL, None, None)])
    elif name == "chat":
        buzz = 1 if 0 <= t - (s("v1c") - .12) < .45 else 0
        fr = phone(ui_chat(a, t), t, 1.62, 1.92, p, buzz)
    elif name == "black": return np.zeros((H, W, 3), np.uint8)
    elif name == "garland":
        fr = cam(img("03_garland"), t, 1.06, 1.42, p, .51, .42)
        fl = .5 + .5 * np.sin(t * 11) * np.sin(t * 7.3) + .25 * np.sin(t * 23)
        fr = glow(fr, W * .5, H * .66, 520, .10 + .16 * fl); gain = .93 + .05 * fl
    elif name == "party":
        fr = cam(img("04_party"), t, 1.55, 1.12, p, .30, .55, 1.2, .55, .58)
        # phone flashes from the laughing guests
        for ft in (.7, 1.35, 2.3):
            if 0 <= u - ft < .12: gain = 1.45
        fr = text(fr, [(330, 330, "6 MAHINE PEHLE", 50, GOLD, (12, 10, 20, 215), GOLD)])
    elif name == "cold":
        z = (1.08, 1.2) if t < s("v3b") - .1 else (1.45, 1.6)
        fr = cam(img("05_riya_cold"), t, *z, p, .48, .40, 1.3)
    elif name == "rain":
        fr = cam(img("06_rain"), t, 1.05, 1.5, p, .5, .38, 1.6)
        fr = rain(fr, t, 5, 220, .55); fr = glow(fr, W * .72, H * .38, 260 + 500 * p ** 3, .25 + 2.6 * p ** 4, (235, 250, 255))
        if b - t < .16: gain = 1 + 9 * (1 - (b - t) / .16)
    elif name == "mud":
        if u < .30: return np.zeros((H, W, 3), np.uint8)
        fr = rain(cam(img("07_mud_phone"), t, 1.35, 1.12, p, .48, .62), t, 9, 150, .4)
        gain = 1 if (int(t * 12) % 7) else .86
    elif name == "angry":
        z = (1.08, 1.2) if t < s("v4d") - .08 else (1.5, 1.62)
        fr = cam(img("08_angry"), t, *z, p, .52, .42, 1.8)
    elif name == "calling":
        fr = phone(ui_call(t), t, 1.6, 1.78, p, .35 if (t - a) % 1.35 < .6 and t < s("v5b") else 0)
    elif name == "callblack":
        fr = phone(ui_call(t), t, 1.85, 2.9, p); gain = 1 - .35 * p; grain = 8
    elif name == "dread":
        # the man standing behind her becomes visible only slowly
        # extra dark space below the phone, so the captions sit under her mouth
        if "dread+" not in _c:
            ex = cv2.copyMakeBorder(img("10_dread"), 0, 420, 0, 0, cv2.BORDER_REPLICATE).astype(np.float32)
            ex[2322:] = cv2.GaussianBlur(ex[2322:], (0, 0), 25); ex[2100:] *= np.linspace(1, .05, len(ex) - 2100)[:, None, None]; _c["dread+"] = ex.astype(np.uint8)
        fr = cam(_c["dread+"], t, 1.0, 1.10, p, .60, .49, .8)
        lift = np.clip((p - .35) / .5, 0, 1); g = np.exp(-(((xx - W * .80) / 260) ** 2 + ((yy - H * .12) / 380) ** 2)).astype(np.float32)[..., None]
        fr = np.clip(fr * (1 + g * (1.1 * lift - .55)), 0, 255).astype(np.uint8); grain = 9; gain = 1.12
    elif name == "aarav":
        rev = np.clip((t - a) / 1.1, 0, 1)
        fr = cam(img("11_aarav_call"), t, 1.03, 1.42, p, .52, .42, .6, cy1=.49); grain = 14
        gain = rev * (.80 + .22 * (np.random.default_rng(int(t * 12)).random()))
        near = min(abs(t - a - .5), abs(t - s("v6b")), abs(t - b + .05))
        fr = glitch(fr, t, 1.) if near < .14 else glitch(fr, t, .05)
    elif name == "lightsoff":
        fr = cam(img("08_angry"), t, 1.6, 1.75, p, .52, .48, 2)
        fr[:] = np.clip(fr * np.float32([1.05, .95, .9]), 0, 255)
        k = t - (LIGHT_OUT - .75)
        if k > 0: gain = .25 if int(k * 17) % 3 == 0 else .95
        if t >= LIGHT_OUT: return np.zeros((H, W, 3), np.uint8)
    elif name == "mirror":
        hit = s("v7b") + .95
        if t < hit: fr = cam(img("12_mirror"), t, 1.05, 1.1, u / (hit - a), .5, .45, 1); gain = .38 + .1 * np.sin(t * 9)
        else:
            q = (t - hit) / (b - hit); fr = cam(img("12_mirror"), t, 1.62, 1.95, q, .77, .43, 2.6); gain = 1.18
            if t - hit < .16: fr = glitch(fr, t, .9); gain = 1.7
    else:  # cta
        fr = cam(img("13_handprint"), t, 1.04, 1.16, p, .5, .55, .7); gain = min(1, u / .3) * .95
        c0 = s("v7d") + (e("v7d") - s("v7d")) * .55
        if t >= c0:
            pop = min(1, (t - c0) / .15)
            fr = text(fr, [(W / 2, 470, "AAGE KI KAHANI", int(54 * pop) + 1, "white", None, None), (W / 2, 595, "PART 2", int(130 * pop) + 1, (15, 12, 20, 255), (255, 210, 0, 255), None)])
        if t >= s("v7e") + .9: fr = text(fr, [(W / 2, 745, "+ FOLLOW KARO", 56, "white", (200, 25, 40, 235), None)])
    r = np.random.default_rng(n)
    g = cv2.resize(r.normal(0, grain, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None]
    out = fr.astype(np.float32) * VIG * gain + g
    if u < .07 and name in ("party", "cold", "dread"): out *= .6
    if END - t < .35: out *= (END - t) / .35
    return np.clip(out, 0, 255).astype(np.uint8)

def render(seg):
    k, a, b = seg; o = B / f"build/part{k}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-threads", "1", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", str(o)], stdin=subprocess.PIPE)
    for n in range(a, b): ff.stdin.write(frame(n).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
    return o

# --- audio ---
def load(f, *af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(B / "audio" / f"{f}.mp3"), *(["-af", ",".join(af)] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()

def audio():
    N = int(END * SR); vo, fx = np.zeros(N), np.zeros(N)
    def add(buf, x, at, g=1.):
        i = max(0, int(at * SR)); x = x[:N - i]; buf[i:i + len(x)] += x * g
    def tone(fr, d, dec=0): tt = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * fr * tt) * (np.exp(-tt * dec) if dec else 1)
    def edge(x, a=.01, b=.03): n1, n2 = int(a * SR), int(b * SR); x = x.copy(); x[:n1] *= np.linspace(0, 1, n1); x[-n2:] *= np.linspace(1, 0, n2); return x
    rms = {}
    for k, (f, a, b, sp, _, _) in V.items():
        x = edge(load(f, f"atrim={a}:{b}", "asetpts=PTS-STARTPTS", f"atempo={sp}"))
        if f not in rms: y = load(f); rms[f] = np.sqrt((y[np.abs(y) > .01] ** 2).mean())
        x *= .13 / rms[f]
        if f == "v6_aarav":  # ghost: whispering echo + a low double underneath
            low = load(f, f"atrim={a}:{b}", "asetpts=PTS-STARTPTS", "asetrate=36000", f"aresample={SR}", "atempo=1.3333") * .13 / rms[f]
            add(vo, low, s(k) + .012, .38)
            for d, g in ((.11, .30), (.23, .20), (.41, .13), (.66, .07)): add(vo, x, s(k) + d, g)
        if k == "v1c": add(vo, x, s(k) + .16, .22)
        add(vo, x, s(k))
    r = np.random.default_rng(1)
    def buzz(d): return edge((tone(155, d) + .5 * tone(310, d) + .3 * tone(465, d)) * (.75 + .25 * np.sign(tone(24, d))))
    def boom(d=1.6): tt = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (36 * tt + 9 * (1 - np.exp(-tt * 9)))) * np.exp(-tt * 3)
    click = r.normal(0, 1, 900) * np.exp(-np.arange(900) / 130)
    add(fx, click, 3.0, .22); add(fx, click, 3.07, .16)                     # camera shutter
    m = s("v1c") - .12
    add(fx, tone(1175, .5, 9) + .6 * tone(1760, .5, 12), m, .12); add(fx, buzz(.4), m, .07)   # message
    add(fx, boom(), s("v2a") + 2.95, .40)                                  # "6 mahine"
    rn = load("sfx_rain"); rn /= np.abs(rn).max()
    a, b = dict(SHOTS)["rain"], dict(SHOTS)["mud"]
    pk = int(np.argmax(np.convolve(rn ** 2, np.ones(4800) / 4800, "same"))) / SR
    hit = rn[int((pk - (b - a) + .1) * SR) if pk > b - a else 0:]; add(fx, edge(hit[:int((b - a) * SR)], .3, .02), a, .55)
    bed = rn[int(12 * SR):int(12 * SR) + int((ENDS[7] - b - .3) * SR)]; bed = bed / (np.sqrt((bed ** 2).mean()) + 1e-9) * .022
    add(fx, edge(bed, .15, .3), b + .3); add(fx, boom(), b, .55)
    c = dict(SHOTS)["calling"]                                             # call: buzz + ringback
    add(fx, buzz(.5), s("v4c") - .1, .08)
    for q in range(3):
        x = c + .1 + q * 1.35
        if x + .5 < s("v5b"): add(fx, edge(tone(440, .75) + tone(480, .75)), x, .035); add(fx, buzz(.6), x, .035)
    add(fx, click, s("v5b") + .15, .25)
    gl = load("sfx_glass"); gl /= np.abs(gl).max()
    add(fx, edge(gl[int(1.0 * SR):int(5.0 * SR)], .1, .4), s("v5c") + .5, .30); add(fx, edge(gl[int(5.0 * SR):int(8 * SR)], .05, .5), s("v5d") + 1.0, .55)
    st = r.normal(0, 1, int(.28 * SR)) * (np.sign(tone(31, .28)) > 0)
    for x in (dict(SHOTS)["aarav"] + .36, s("v6b") - .14, dict(SHOTS)["lightsoff"] - .12): add(fx, edge(st), x, .05)
    for x in (LIGHT_OUT - .62, LIGHT_OUT - .3): add(fx, edge(tone(100, .16) + .5 * tone(200, .16)), x, .08)
    add(fx, click, LIGHT_OUT, .6); add(fx, boom(), LIGHT_OUT, .5)
    h = s("v7b") + .95; add(fx, boom(1.8), h, .75); add(fx, click, h, .5)
    n_ = int(.9 * SR); add(fx, edge(np.convolve(r.normal(0, 1, n_), np.ones(12) / 12, "same") * np.linspace(0, 1, n_) ** 3), h - .9, .22)  # riser
    for q in np.arange(dict(SHOTS)["callblack"], h - .6, .92):             # heartbeat
        if not LIGHT_OUT - .1 < q < LIGHT_OUT + .3: add(fx, tone(52, .22, 16), q, .34); add(fx, tone(48, .22, 18), q + .2, .22)
    mu = load("music")[int(2 * SR):int(2 * SR) + N]; mu = np.pad(mu, (0, N - len(mu))); mu *= .055 / np.sqrt((mu ** 2).mean())
    w = int(.12 * SR); env = np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, "same")); mu *= 1 - .45 * np.clip(env / .08, 0, 1)
    tt = np.arange(N) / SR
    def dip(a, b, g=0., f=.04): return np.interp(tt, [a - f, a, b, b + .5], [1, g, g, 1])
    mu *= dip(dict(SHOTS)["black"], s("v2a") + .1) * dip(dict(SHOTS)["mud"], dict(SHOTS)["mud"] + .5) * dip(dict(SHOTS)["callblack"], dict(SHOTS)["aarav"], .35) * dip(LIGHT_OUT, h - .02)
    keep = dip(dict(SHOTS)["black"] + .05, s("v2a") - .02); fx *= keep     # true silence before the twist
    mix = (vo + fx + mu) * np.interp(tt, [END - .9, END], [1, 0]); mix = np.tanh(mix / mix.std() * .11 * 1.25) 
    side = np.roll(mu, 700) * .35
    raw = np.stack([mix + side * .5, mix - side * .5], 1).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), str(B / "build/mix.wav")], input=raw.tobytes(), check=True)

def cues():
    def ts(x): return f"{int(x // 3600):02d}:{int(x // 60 % 60):02d}:{x % 60:06.3f}"
    L = []
    for k, v in V.items():
        a, d = s(k), e(k) - s(k)
        for sh, tx in v[5]: L.append(f"{ts(a)} --> {ts(a + d * sh - .02)} {tx}"); a += d * sh
    (B / "cues.txt").write_text("\n".join(L) + "\n")

def main():
    if "--still" in sys.argv:
        q = sys.argv.index("--still"); cv2.imwrite(sys.argv[q + 2], frame(int(float(sys.argv[q + 1]) * FPS))); return
    (B / "build").mkdir(exist_ok=True); (B / "final").mkdir(exist_ok=True)
    N = int(END * FPS); print(f"{END:.1f}s", {n: round(x, 2) for n, x in SHOTS})
    cues(); audio()
    if "--audio-only" not in sys.argv:
        c = np.linspace(0, N, 17).astype(int); segs = [(k, c[k], c[k + 1]) for k in range(16)]
        with Pool(os.cpu_count()) as pool: parts = pool.map(render, segs, chunksize=1)
        (B / "build/list.txt").write_text("".join(f"file '{o}'\n" for o in parts))
    run = lambda *a: subprocess.run(list(map(str, a)), check=True)
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", B / "build/list.txt", "-i", B / "build/mix.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", B / "build/joined.mp4")
    run(sys.executable, SKILL / "caption.py", B / "build/joined.mp4", "--text", B / "cues.txt", "--platform", "reels", "--bold", "--size", 17, "--font", "Noto Sans", "--outline", 3, "--shadow", 1,
        "--animate", "pop", "--karaoke", "--max-lines", 2, "--min-duration", .3, "--preset", "veryfast", "-o", B / "build/captioned.mp4", "--overwrite", "--json-brief")
    out = B / "final/Riya_Ka_Reply.mp4"
    run(sys.executable, SKILL / "export.py", B / "build/captioned.mp4", "--preset", "reels", "-o", B / "build/export.mp4", "--overwrite", "--json-brief")
    run("ffmpeg", "-v", "error", "-y", "-i", B / "build/export.mp4", "-c:v", "libx264", "-preset", "fast", "-crf", 21, "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out)
    run(sys.executable, SKILL / "check.py", out, "--platform", "reels", "--json-brief")

if __name__ == "__main__": main()
