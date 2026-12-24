"""Diya aur Toofan: renders the picture. python3 film.py [width] [out.mp4] | film.py still W t1 t2 ..."""
import sys, subprocess, numpy as np, moderngl, cv2, os
from PIL import Image, ImageDraw, ImageFont
from story import *
FONT = os.environ.get('FONT', '/usr/share/fonts/truetype/noto/NotoSerifDisplay-BoldItalic.ttf')
HERE = os.path.dirname(os.path.abspath(__file__))
class Film:
    def __init__(s, w):
        s.w, s.h = w, w * 16 // 9
        s.c = moderngl.create_context(standalone=True, backend='egl')
        s.p = s.c.program(vertex_shader='#version 330\nin vec2 v;void main(){gl_Position=vec4(v,0,1);}', fragment_shader=open(HERE + '/lane.glsl').read())
        s.va = s.c.simple_vertex_array(s.p, s.c.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()), 'v')
        s.k = float(os.environ.get('SS', 1)); s.W, s.H = int(s.w * s.k), int(s.h * s.k)   # supersampling
        s.fb = s.c.framebuffer([s.c.texture((s.W, s.H), 4, dtype='f4')])
        s.sp = sparks(); r = np.random.default_rng(4)
        s.leaves = [dict(t=r.uniform(.3, 4.6) if i > 5 else GUSTS[i % 4][0] + r.uniform(0, .25), y=r.uniform(.45, 1.15), z=r.uniform(.05, 1.1), v=r.uniform(2.2, 3.6),
                         s=r.uniform(.018, .034), a=r.uniform(0, 6), w=r.uniform(8, 17)) for i in range(26)]
        s.embers = [(k, r.uniform(-1, 1, 3), r.uniform(.4, 1.1)) for k in range(N) for _ in range(9)] + [(-1, r.uniform(-1, 1, 3), r.uniform(.5, 1.3)) for _ in range(26)]
        s.grain = r.normal(0, 1, (s.h + 64, s.w + 64)).astype('f4')
    def text_setup(s):                           # the greeting, as a mask plus the pen's path
        S = s.w / 1080; s.pen, s.masks, s.halos = [], [], []
        for txt, y, sz in [('Shubh', 300, 150), ('Deepavali', 455, 168)]:
            m = Image.new('L', (s.w, s.h)); d = ImageDraw.Draw(m); f = ImageFont.truetype(FONT, int(sz * S)); d.text((s.w / 2, y * S), txt, 255, f, anchor='mm'); w = f.getlength(txt)
            s.pen.append((s.w / 2 - w / 2 - 12 * S, s.w / 2 + w / 2 + 12 * S, y * S, sz * S))
            s.masks.append(np.asarray(m, 'f4') / 255); s.halos.append(cv2.GaussianBlur(s.masks[-1], (0, 0), 16 * S))
    def greeting(s, img, t):
        if t <= TEXT[0] - .4: return
        if not hasattr(s, 'masks'): s.text_setup()
        S = s.w / 1080; u = (t - TEXT[0]) / (TEXT[1] - TEXT[0]); cut = .36; msk, halo, hot = (np.zeros((s.h, s.w), 'f4') for _ in range(3)); xx = np.arange(s.w, dtype='f4')
        def pen(u):
            if u < 0:                            # rises out of the diya
                k = ss(-.4, 0, u); a = s.proj(WICK + [0, .2, 0], s.cam(t)); b = np.array([s.pen[0][0], s.pen[0][2]]); return a[:2] * (1 - k) + b * k + np.array([-130 * S * np.sin(np.pi * k), 0])
            i = 0 if u < cut else 1; v = u / cut if i == 0 else (u - cut) / (1 - cut); x0, x1, y, sz = s.pen[i]
            return np.array([x0 + (x1 - x0) * min(v, 1), y + .20 * sz * np.sin(v * (5 + 4 * i) * 2 * np.pi)])
        for i, (x0, x1, y, sz) in enumerate(s.pen):
            v = u / cut if i == 0 else (u - cut) / (1 - cut); e = x0 + (x1 - x0) * v
            if v <= 0: continue
            r = np.clip((e - xx) / (14 * S), 0, 1); r = r if v < 1.02 else np.ones_like(r); msk = np.maximum(msk, s.masks[i] * r); halo = halo + s.halos[i] * r; hot = np.maximum(hot, s.masks[i] * r * np.exp(-np.maximum(e - xx, 0) / (150 * S)))
        fl = 1 + .05 * np.sin(23 * t) + .04 * np.sin(37 * t); m = msk[..., None]
        img *= 1 - .45 * np.clip(halo * 1.6, 0, 1)[..., None]     # quiet the sky behind the letters
        img += halo[..., None] * np.array([.30, .10, .015], 'f4') * fl
        img[:] = img * (1 - m) + m * (np.array([2.3, 1.15, .24], 'f4') * fl + hot[..., None] * np.array([3., 2.2, 1.], 'f4'))
        if u < 1.0:
            us = np.linspace(u - .16, u, 16); q = [pen(k) for k in us if k > -.4 and not (u >= cut > k)]
            for k in range(len(q) - 1): e = ((k + 1) / len(q)) ** 1.6; s.splat(img, q[k], q[k + 1], 5 * S * (.4 + .6 * e), np.array([2.4, 1., .22]) * e)
            if u > -.4: p = pen(u); s.splat(img, p, p, 9 * S, [8, 5.5, 2.4]); s.splat(img, p, p, 42 * S, [.5, .2, .05])
        rg = np.random.default_rng(11)               # gold dust shaken off the pen
        for _ in range(46):
            b = rg.uniform(0, 1); v = rg.uniform(-1, 1, 2); L_ = rg.uniform(.4, 1.); x = (u - b) * (TEXT[1] - TEXT[0])
            if 0 < x < L_: p = pen(b) + np.array([v[0] * 60 * x, v[1] * 40 * x + 150 * x * x]) * S; s.splat(img, p, p, 2.1 * S, np.array([3., 1.4, .35]) * (1 - x / L_) ** 1.5)
    def cam(s, t):
        P, K, foc = camera(t); F = K - P; F /= np.linalg.norm(F); Rr = np.cross([0, 1, 0], F); Rr /= np.linalg.norm(Rr); U = np.cross(F, Rr)
        return P, F, Rr, U, foc
    def proj(s, X, cam):
        P, F, Rr, U, foc = cam; q = np.asarray(X, float) - P; z = q @ F; zz = np.maximum(z, .05)
        return np.stack([(q @ Rr) / zz * foc * s.h / 2 + s.w / 2, s.h / 2 - (q @ U) / zz * foc * s.h / 2, z], -1)
    def splat(s, img, a, b, rad, col):            # soft additive capsule
        r = int(rad * 3 + 2); x0, x1 = int(min(a[0], b[0])) - r, int(max(a[0], b[0])) + r + 1; y0, y1 = int(min(a[1], b[1])) - r, int(max(a[1], b[1])) + r + 1
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, s.w), min(y1, s.h)
        if x0 >= x1 or y0 >= y1: return
        yy, xx = np.mgrid[y0:y1, x0:x1].astype('f4'); d = np.array(b[:2]) - a[:2]; l = d @ d + 1e-6
        u = np.clip(((xx - a[0]) * d[0] + (yy - a[1]) * d[1]) / l, 0, 1); d2 = (xx - a[0] - u * d[0]) ** 2 + (yy - a[1] - u * d[1]) ** 2
        img[y0:y1, x0:x1] += np.exp(-d2 / (rad * rad))[..., None] * np.array(col, 'f4')
    def light_at(s, X, I, LIs, tmp):
        c = np.array([.030, .030, .034]); f = np.array([1, .47, .13])
        c = c + f * I * .13 / (np.sum((X - WICK - [0, .08, 0]) ** 2) + .03)
        for i in range(N): c = c + f * LIs[i] * .16 / (np.sum((X - diya(i)) ** 2) + .15)
        return c + tmp * f * .05
    def frame(s, t):
        H, B, I, E = hero(t); cam = s.cam(t); P, F, Rr, U, foc = cam; fl = float(flash(t))
        LIs = [catch(t, k) * (1 + .06 * np.sin(29 * t + 5 * i)) for i, k in enumerate(IGN)]; tmp = catch(t, TEMPLE)
        wd = float(wind(t)); g = s.p
        def u(k, v):
            if k in g: g[k].value = v
        u('R', (s.W, s.H)); u('T', t); u('FOC', foc); u('FLASH', fl); u('HH', H); u('HB', B); u('HI', I); u('HE', E); u('TEMPLE', tmp)
        u('WET', float(ss(.2, 1.4, t) * (1 - .93 * ss(7.0, 8.8, t)))); u('CP', tuple(P)); u('CR', tuple(Rr)); u('CU', tuple(U)); u('CF', tuple(F))
        u('LI', LIs); u('LH', [.125 * x for x in LIs]); u('LB', [.45 * np.tanh(wd) + .10 * np.sin(8 * t + 2 * i) for i in range(N)])
        s.fb.use(); s.va.render(); a = np.frombuffer(s.fb.color_attachments[0].read(), 'f4').reshape(s.H, s.W, 4)[::-1]
        img, dep = np.minimum(a[..., :3], 5), a[..., 3]
        if s.k != 1: img, dep = cv2.resize(img, (s.w, s.h), interpolation=cv2.INTER_AREA), cv2.resize(dep, (s.w, s.h), interpolation=cv2.INTER_NEAREST)
        img = img.copy()
        px = lambda z: foc * s.h / 2 / max(z, .1)
        # marigold torans across the lane: they show the wind
        for zt, yt in [(2.35, 2.05), (5.75, 2.3)]:
            xs = np.linspace(-W, W, 25); sag = .24 * (1 - (xs / W) ** 2); sw = .10 * wd * (1 - (xs / W) ** 2)
            pts = np.stack([xs + sw * .6, yt - sag + sw * .5 * np.sin(6 * t + xs * 3), np.full(25, zt)], -1); q = s.proj(pts, cam)
            for k in range(25):
                if q[k, 2] < .2: continue
                hang = 3 if k % 4 == 0 else 1
                for m in range(hang):
                    X = pts[k] + [(.05 + .10 * wd) * m * .6 + .01 * np.sin(11 * t + k), -.075 * m, 0]; qq = s.proj(X, cam); c = s.light_at(X, I, LIs, tmp) + fl * np.array([.26, .27, .3])
                    al = np.array([1., .42, .03]) if (k + m) % 2 else np.array([1., .68, .06]); ctr = (int(qq[0] * 16), int(qq[1] * 16)); rr = .040 * px(qq[2])
                    cv2.circle(img, ctr, int(rr * 16), tuple(map(float, al * c * .55)), -1, cv2.LINE_AA, 4)
                    cv2.circle(img, (ctr[0], ctr[1] + int(rr * 4)), int(rr * 9), tuple(map(float, al * c)), -1, cv2.LINE_AA, 4)
        # storm leaves, 3 sub-frames for blur
        for lf in s.leaves:
            if 1:
                x = -1.0 + lf['v'] * (t - lf['t'])
                if not -1.1 < x < 1.6: continue
                X = np.array([x, lf['y'] + .10 * np.sin(5 * x + lf['a']), lf['z']]); an = lf['a'] + lf['w'] * t; q = s.proj(X, cam)
                if q[2] < .2: continue
                th = np.linspace(0, 2 * np.pi, 16, endpoint=False); lx = np.cos(th) * lf['s'] * 1.5; ly = np.sin(th) * np.abs(np.sin(th)) * lf['s'] * .8 * np.cos(an * .7)
                sx = (lx * np.cos(an) - ly * np.sin(an)) * px(q[2]) + q[0]; sy = (lx * np.sin(an) + ly * np.cos(an)) * px(q[2]) + q[1]
                m = int(max(4, .1 * px(q[2]))); bl = max(1, int(lf['v'] / 60 / 1.3 * px(q[2]))) | 1
                x0, x1, y0, y1 = int(q[0]) - m - bl, int(q[0]) + m + bl, int(q[1]) - m, int(q[1]) + m; x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, s.w), min(y1, s.h)
                if x1 - x0 < 3 or y1 - y0 < 3: continue
                mk = np.zeros((y1 - y0, x1 - x0), 'f4'); cv2.fillPoly(mk, [np.stack([(sx - x0) * 16, (sy - y0) * 16], -1).astype(int)], 1., cv2.LINE_AA, 4); mk = cv2.blur(mk, (bl, 1))[..., None]
                c = s.light_at(X, I, LIs, tmp) * np.array([.42, .30, .09]) + fl * .05; img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - mk) + mk * c.astype('f4')
        vis = lambda q, z: 0 <= q[0] < s.w and 0 <= q[1] < s.h and z < dep[int(q[1]), int(q[0])] + .15
        for n, (a0, a1, f) in enumerate(s.sp):   # travelling sparks with glowing tail
            big = n == 0 or n == len(s.sp) - 1; tail = .30 if big else .16
            if a0 <= t <= a1 + tail:
                ts = np.linspace(max(a0, t - tail), min(t, a1), 26 if big else 14); q = s.proj([f((x - a0) / (a1 - a0)) for x in ts], cam)
                for k in range(len(ts) - 1):
                    if q[k + 1, 2] < .15: continue
                    e = max(0., 1 - (t - ts[k + 1]) / tail) ** 1.8; rad = (2. if n == len(s.sp) - 1 else 1.) * max(1.1 * s.w / 1080, .0065 * px(q[k + 1, 2]) * (.35 + .65 * e) * (1.35 if big else 1.6))
                    s.splat(img, q[k], q[k + 1], rad, np.array([2.6, 1.0, .22]) * e * (1.1 if big else .9))
                if t <= a1 and q[-1, 2] > .15:
                    r = max((5. if n == len(s.sp) - 1 else 1.6) * s.w / 1080, .011 * px(q[-1, 2])); s.splat(img, q[-1], q[-1], r, [9, 6, 2.6]); s.splat(img, q[-1], q[-1], r * 5, [.55, .22, .05])
        for k, v, life in s.embers:              # burst when a flame catches
            t0 = RETURN if k < 0 else IGN[k]; x = t - t0
            if not 0 < x < life: continue
            o = WICK if k < 0 else diya(k); pos = lambda x: o + [0, .06, 0] + v * [.32, .22, .2] * (1 - np.exp(-3 * x)) + [.05 * np.sin(9 * x + v[0] * 9), .42 * x, 0]
            a_, b_ = s.proj(pos(max(x - .02, 0)), cam), s.proj(pos(x), cam)
            if vis(b_, b_[2]): s.splat(img, a_, b_, max(1.0 * s.w / 1080, .0035 * px(b_[2])), np.array([3.2, 1.3, .28]) * (1 - x / life) ** 1.5)
        s.greeting(img, t)
        # lens: bloom, tone, vignette, grain
        sm = cv2.resize(np.minimum(img, 6), (s.w // 4, s.h // 4), interpolation=cv2.INTER_AREA); k = s.w / 1080
        bl = .10 * cv2.GaussianBlur(sm, (0, 0), 5 * k) + .06 * cv2.GaussianBlur(sm, (0, 0), 18 * k) + .035 * cv2.GaussianBlur(sm, (0, 0), 55 * k)
        img = img + cv2.resize(bl, (s.w, s.h), interpolation=cv2.INTER_LINEAR)
        yy, xx = np.ogrid[-1:1:s.h * 1j, -1:1:s.w * 1j]; img *= (1 - .33 * np.clip((xx ** 2 * .6 + yy ** 2 * .75), 0, 1.3) ** 1.5)[..., None].astype('f4')
        x = np.maximum(img * 1.25, 0); x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2)
        i = int(round(t * FPS)); gx, gy = (i * 37) % 64, (i * 23) % 64; x += .011 * s.grain[gy:gy + s.h, gx:gx + s.w, None]
        return (np.clip(x, 0, 1) * 255 + .5).astype('u1')
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        f = Film(int(sys.argv[2])); ims = [f.frame(float(t)) for t in sys.argv[3:]]; n = 5
        while len(ims) % n and len(ims) > n: ims.append(ims[0] * 0)
        cv2.imwrite(HERE + '/build/still.png', np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)])[..., ::-1])
    else:
        w, out = int(sys.argv[1]), sys.argv[2]; f = Film(w); a, b = (int(x) for x in sys.argv[3:5]) if len(sys.argv) > 3 else (0, int(FPS * DUR))
        p = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {f.w}x{f.h} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 {out}'.split(), stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(f.frame(i / FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
