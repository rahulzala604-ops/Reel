"""Splits the hero photo into layers for the moving hero.
usage: python3 hero_layers.py hero.png alpha.png out_dir   (alpha.png = cut-out mask of the people, white on black)
writes bg-am, bg-pm, people-am, people-pm (.webp). No image generation, only the original photo."""
import sys
import cv2, numpy as np
src, alp, out = sys.argv[1:4]
im = cv2.imread(src).astype(np.float32)
A = cv2.imread(alp, 0).astype(np.float32) / 255
H, W = A.shape
A[:, :714] = 0                                       # nobody stands left of the wall
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# 1. background without people: only a thin rim of it is ever seen
hole = cv2.dilate((A > .02).astype(np.uint8), np.ones((9, 9)))
small = cv2.resize(im, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).astype(np.uint8)
hs = cv2.dilate(cv2.resize(hole, None, fx=.25, fy=.25, interpolation=cv2.INTER_NEAREST), np.ones((3, 3)))
fill = cv2.resize(cv2.inpaint(small, hs, 6, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
rng = np.random.default_rng(4)
fill += cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.1)[..., None] * 9
m = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 2.5)[..., None]
m = np.maximum(m, hole[..., None])
bg = im * (1 - m) + fill * m

# 2. sky mask: bright area joined to the top edge, left of the wall
g = cv2.GaussianBlur(cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2GRAY), (3, 3), 0)
b = ((g > 176) & (xx < 706) & (yy < 215)).astype(np.uint8)
n, lab = cv2.connectedComponents(b)
sky = np.isin(lab, [k for k in np.unique(lab[0, :706]) if k]).astype(np.float32)
sky = cv2.GaussianBlur(cv2.morphologyEx(sky, cv2.MORPH_CLOSE, np.ones((5, 5))), (0, 0), 1.0)[..., None]

# 3. evening
def bgr(h): return np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], np.float32)
def dusk(x, k): 
    y = x / 255; l = y @ np.array([.114, .587, .299], np.float32); y = y * .55 + l[..., None] * .45
    return y ** 1.25 * np.array(k, np.float32) * 255
t = np.clip(yy / 215, 0, 1)[..., None]
grad = np.where(t < .55, bgr("#16294a") + (bgr("#5a4a68") - bgr("#16294a")) * (t / .55), bgr("#5a4a68") + (bgr("#d98a5c") - bgr("#5a4a68")) * ((t - .55) / .45))
pm = dusk(bg, (.62, .47, .40))
pm = pm * (1 - sky) + grad * sky
# lamp on the terrace wall, above the frame
d = np.sqrt(((xx - 1010) / 430) ** 2 + ((yy + 10) / 520) ** 2)
edge = np.where(yy < 306, (xx > 708).astype(np.float32), np.clip((xx - 560) / 190, 0, 1) ** 1.6)
lamp = np.exp(-(d ** 2) * 1.35) * edge
lamp = cv2.GaussianBlur(lamp.astype(np.float32), (0, 0), 1.0)[..., None]
pm += (bg / 255) ** 1.1 * np.array([88, 150, 205], np.float32) * lamp
# lit windows: small dark spots well inside the buildings, away from the roof line
inside = cv2.erode((sky[..., 0] < .02).astype(np.uint8), np.ones((37, 25)), borderValue=1).astype(bool)
zone = inside & (xx > 6) & (xx < 672) & (yy > 122) & (yy < 268)
gf = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
sc = (cv2.GaussianBlur(gf, (0, 0), 7) - cv2.GaussianBlur(gf, (0, 0), 1.8)) / (cv2.GaussianBlur(gf, (0, 0), 12) + 20)
sc[~zone] = -99
glow = np.zeros((H, W), np.float32)
for i in range(30):
    y, x = np.unravel_index(np.argmax(sc), sc.shape)
    if sc[y, x] < .05: break
    w, h = (3, 5) if x < 480 else (2, 3)
    if i % 3: glow[y - h:y + h, max(0, x - w):x + w] = rng.uniform(.35, .95)
    sc[max(0, y - 15):y + 15, max(0, x - 13):x + 13] = -99
glow = cv2.GaussianBlur(glow, (0, 0), .8) + cv2.GaussianBlur(glow, (0, 0), 6) * .9
pm += glow[..., None] * np.array([90, 175, 245], np.float32)

# 4. people: pull the light wall colour out of the soft edge
solid = (A > .97).astype(np.uint8)
inner = cv2.erode(solid, np.ones((3, 3)))
wsum = cv2.GaussianBlur(inner.astype(np.float32), (0, 0), 3)[..., None]
core = cv2.GaussianBlur(im * inner[..., None], (0, 0), 3) / np.maximum(wsum, 1e-3)
k = np.where(wsum > .01, 1 - inner[..., None], 0)
ppl = im * (1 - k * .8) + core * k * .8
al = np.clip((A - .06) / .9, 0, 1)
ppl_pm = dusk(ppl, (.74, .62, .56)) + (ppl / 255) * np.array([62, 104, 140], np.float32) * np.clip(1.15 - yy / 700, .15, 1)[..., None]

def save(name, x, a=None, q=80):
    x = np.clip(x, 0, 255).astype(np.uint8)
    if a is not None: x = np.dstack([x, (a * 255).astype(np.uint8)])
    cv2.imwrite(f"{out}/{name}.webp", x, [cv2.IMWRITE_WEBP_QUALITY, q])
x0, x1 = 712, 1330                                   # people only need this strip
save("bg-am", bg, q=76); save("bg-pm", pm, q=78)
save("people-am", ppl[:, x0:x1], al[:, x0:x1], 84); save("people-pm", ppl_pm[:, x0:x1], al[:, x0:x1], 84)
