"""Drawing kit for the Kohinoor documentary. All coordinates are 1280x720 units."""
import cairo, math, random, json, os, re
import numpy as np
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1280, 720, 30
TM = json.load(open(P + '/timing.json'))
SANS, SERIF, MONO = 'Roboto', 'Caladea', 'FreeMono'
RED = (.82, .19, .18); CREAM = (.94, .90, .81); INK = (.13, .10, .09); GOLD = (.93, .74, .33)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ez(x): x = clamp(x); return x*x*(3-2*x)
def back(x, s=1.6): x = clamp(x)-1; return x*x*((s+1)*x+s)+1
def lerp(a, b, k): return a+(b-a)*k
def r(T, t0, d=.5): return ez((T-t0)/d)
def pop(T, t0, d=.38): return back((T-t0)/d) if T > t0 else 0
def hx(h, a=1): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))+(a,)
def sc(c, col, a=None): c.set_source_rgba(*(tuple(col[:3])+((col[3] if len(col) > 3 else 1) if a is None else a,)))

def cue(l, word=None, n=0):
    """Absolute time a (roman) word of script line l is spoken."""
    o = TM[l]
    if word is None: return o['s']
    ws = [re.sub(r'[^a-z0-9]', '', x.lower()) for x in o['t'].split()]
    ix = [i for i, x in enumerate(ws) if x.startswith(word.lower())]
    if not ix: raise KeyError((l, word, ws))
    j = ix[min(n, len(ix)-1)]/len(ws)*len(o['w'])
    return o['w'][min(int(round(j)), len(o['w'])-1)][0]

def noise(h, w, sig, seed):
    import cv2
    n = np.random.default_rng(seed).normal(0, 1, (h//4, w//4)).astype(np.float32); o = sum(cv2.GaussianBlur(n, (0, 0), q/4)*q for q in sig); o = cv2.resize(o, (w, h), interpolation=cv2.INTER_CUBIC); return (o-o.mean())/o.std()
# ---------- basics
def rr(c, x, y, w, h, q):
    q = min(q, w/2, h/2); c.new_sub_path()
    c.arc(x+w-q, y+q, q, -math.pi/2, 0); c.arc(x+w-q, y+h-q, q, 0, math.pi/2); c.arc(x+q, y+h-q, q, math.pi/2, math.pi); c.arc(x+q, y+q, q, math.pi, 1.5*math.pi); c.close_path()
def poly(c, pts, close=True):
    c.new_sub_path()
    for p in pts: c.line_to(*p)
    if close: c.close_path()
def fs(c, col, lw=2.6, line=INK):
    sc(c, col); c.fill_preserve()
    if lw: sc(c, line); c.set_line_width(lw); c.set_line_join(1); c.stroke()
    else: c.new_path()
def ell(c, x, y, rx, ry, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(rx, .01), max(ry, .01)); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.2832); c.close_path(); c.restore()
def grad(c, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, h in stops: g.add_color_stop_rgba(o, *hx(h))
    c.set_source(g); c.paint()
def glow(c, x, y, q, col, a=.6):
    if a <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, q); g.add_color_stop_rgba(0, *col[:3], a); g.add_color_stop_rgba(1, *col[:3], 0); c.set_source(g); c.arc(x, y, q, 0, 6.3); c.fill()
def vig(c, a=.55):
    g = cairo.RadialGradient(W/2, H/2, 330, W/2, H/2, 800); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a); c.set_source(g); c.paint()
def dim(c, a, col=(0, 0, 0)):
    if a > 0: sc(c, col, a); c.paint()
def font(c, f, size, bold=True, it=False): c.select_font_face(f, 1 if it else 0, 1 if bold else 0); c.set_font_size(size)
def tw(c, s): return c.text_extents(s).x_advance
def text(c, s, x, y, size, col=(1, 1, 1), f=SANS, bold=True, an='c', it=False, a=None, shadow=0):
    font(c, f, size, bold, it); w = tw(c, s); x0 = x-(w/2 if an == 'c' else w if an == 'r' else 0)
    if shadow: c.move_to(x0+shadow, y+shadow); sc(c, (0, 0, 0), .55*(1 if a is None else a)); c.show_text(s)
    c.move_to(x0, y); sc(c, col, a); c.show_text(s); c.new_path(); return w
class at:
    """with at(c,x,y,scale,rot): local coordinates"""
    def __init__(s, c, x, y, k=1, rot=0, ky=None): s.c, s.v = c, (x, y, k, rot, ky)
    def __enter__(s):
        x, y, k, rot, ky = s.v; s.c.save(); s.c.translate(x, y); s.c.rotate(rot); k = k if abs(k) > .001 else .001; s.c.scale(k, ky if ky else abs(k)); return s.c
    def __exit__(s, *a): s.c.restore()
def cam(c, z, cx=W/2, cy=H/2): c.translate(W/2, H/2); c.scale(z, z); c.translate(-cx, -cy)

# ---------- overlays
def tag(c, T, t0, x, y, big, small=None, rot=-.03, col=CREAM):
    k = pop(T, t0)
    if k <= 0: return
    with at(c, x, y, k, rot):
        font(c, SANS, 30); w = tw(c, big); 
        if small: font(c, SANS, 17, False); w = max(w, tw(c, small))
        w += 44; h = 76 if small else 54
        rr(c, -w/2+4, -h/2+6, w, h, 8); sc(c, (0, 0, 0), .35); c.fill()
        rr(c, -w/2, -h/2, w, h, 8); fs(c, col, 3)
        text(c, big, 0, -2 if small else 11, 30, INK)
        if small: text(c, small, 0, 24, 17, (.35, .3, .27), bold=False)
def typed(c, T, t0, x, y, s, size=20, an='l'):
    if T < t0: return
    n = int((T-t0)*24)+1; font(c, MONO, size); w = tw(c, s)+20; x0 = x-(w/2 if an == 'c' else 0)
    c.rectangle(x0, y-size, w*clamp((n+1)/len(s)), size*1.5); sc(c, (.05, .05, .05), .92); c.fill()
    text(c, s[:n], x0+10, y+size*.1, size, CREAM, MONO, an='l')
def stamp(c, T, t0, x, y, s, rot=-.12, size=46, col=RED):
    k = clamp((T-t0)/.16)
    if k <= 0: return
    with at(c, x, y, 1+1.6*(1-k), rot):
        font(c, SANS, size); w = tw(c, s)+40
        rr(c, -w/2, -size*.85, w, size*1.6, 6); sc(c, (.96, .92, .84), .82*k); c.fill()
        for q, lw in ((0, 6), (7, 2)): rr(c, -w/2+q, -size*.85+q, w-2*q, size*1.6-2*q, 5); sc(c, col, k); c.set_line_width(lw); c.stroke()
        text(c, s, 0, size*.32, size, col, a=k)
def bigyear(c, T, t0, s, x=W/2, y=H/2+40, size=170, t1=1e9, col=CREAM):
    a = r(T, t0, .35)*(1-r(T, t1, .35))
    if a <= 0: return
    with at(c, x, y, 1+.12*(1-a)+.01*(T-t0)):
        text(c, s, 0, 0, size, col, SERIF, a=a, shadow=5); w = tw(c, s)/2*r(T, t0+.1, .6)
        for yy in (-size*.86, size*.24): c.move_to(-w, yy); c.line_to(w, yy); sc(c, RED, a); c.set_line_width(4); c.stroke()
def scrawl(c, T, t0, pts, d=.45, lw=5, col=RED):
    """hand-drawn line drawn on over d seconds"""
    k = r(T, t0, d)
    if k <= 0: return
    q = [math.dist(pts[i], pts[i+1]) for i in range(len(pts)-1)]; L = sum(q)*k; c.move_to(*pts[0])
    for i, s in enumerate(q):
        if L <= 0: break
        m = min(1, L/max(s, .01)); c.line_to(lerp(pts[i][0], pts[i+1][0], m), lerp(pts[i][1], pts[i+1][1], m)); L -= s
    sc(c, col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def circle(c, T, t0, x, y, rx, ry, seed=1, lw=5):
    q = random.Random(seed); scrawl(c, T, t0, [(x+rx*(1+.05*math.sin(i*.31+seed))*math.cos(-2+i*.115), y+ry*(1+.04*q.random()+i*.0012)*math.sin(-2+i*.115)) for i in range(60)], .5, lw)
def string(c, T, t0, a, b, d=.5):
    m = ((a[0]+b[0])/2, (a[1]+b[1])/2+18); pts = [((1-u)**2*a[0]+2*u*(1-u)*m[0]+u*u*b[0], (1-u)**2*a[1]+2*u*(1-u)*m[1]+u*u*b[1]) for u in [i/16 for i in range(17)]]
    scrawl(c, T, t0, [(x+2, y+5) for x, y in pts], d, 3, (0, 0, 0, .4)); scrawl(c, T, t0, pts, d, 3.2)
    if T > t0: pin(c, *a)
    if T > t0+d: pin(c, *b)
def pin(c, x, y): ell(c, x+3, y+5, 8, 7); sc(c, (0, 0, 0), .4); c.fill(); ell(c, x, y, 8, 8); sc(c, RED); c.fill(); ell(c, x-2.5, y-2.5, 2.5, 2.5); sc(c, (1, 1, 1), .7); c.fill()

# ---------- pictures
_im = {}
def img(name, crop=None, maxw=1500, sepia=0):
    key = (name, crop, sepia)
    if key not in _im:
        im = Image.open(f'{P}/images/{name}.jpg').convert('RGB'); w, h = im.size
        if crop: im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
        if im.width > maxw: im = im.resize((maxw, int(im.height*maxw/im.width)), Image.LANCZOS)
        a = np.asarray(im).astype(np.float32)
        if sepia: g = a.mean(2, keepdims=True); a = a*(1-sepia)+g*np.array([1.03, .92, .74])*sepia
        a = np.clip(a, 0, 255).astype(np.uint8); b = np.dstack([a[..., 2], a[..., 1], a[..., 0], np.full(a.shape[:2], 255, np.uint8)]).copy()
        _im[key] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, a.shape[1], a.shape[0]), a.shape[1], a.shape[0], b)
    return _im[key]
def pic(c, name, x, y, w, crop=None, sepia=0, a=1):
    """draw picture centred at x,y with width w; returns height"""
    s, iw, ih, _ = img(name, crop, sepia=sepia); k = w/iw; c.save(); c.translate(x-w/2, y-ih*k/2); c.scale(k, k); c.set_source_surface(s); c.get_source().set_filter(cairo.FILTER_GOOD)
    c.rectangle(0, 0, iw, ih); c.clip(); c.paint_with_alpha(a); c.restore(); return ih*k
def photo(c, T, t0, name, x, y, w, rot=0, crop=None, label=None, frm=(0, 60), pinned=True):
    """pinned photo card sliding in at t0"""
    if T < t0: return
    k = back((T-t0)/.5, 1.1); a = clamp((T-t0)/.2); s, iw, ih, _ = img(name, crop); h = w*ih/iw; b = 11; bb = 46 if label else b
    with at(c, x+frm[0]*(1-k), y+frm[1]*(1-k), 1, rot*k+.0025*math.sin(T*.8+x)):
        c.push_group()
        for i in range(4): rr(c, -w/2-b+7-i, -h/2-b+11-i, w+2*b+2*i, h+b+bb+2*i, 4); sc(c, (0, 0, 0), .11); c.fill()
        c.rectangle(-w/2-b, -h/2-b, w+2*b, h+b+bb); sc(c, (.95, .92, .85)); c.fill(); pic(c, name, 0, 0, w, crop)
        if label: text(c, label, 0, h/2+31, 21, INK, SERIF)
        if pinned: pin(c, 0, -h/2-b+3)
        c.pop_group_to_source(); c.paint_with_alpha(a)
def paper(c, T, t0, x, y, w, h, rot=0, lines=None, title=None, col=(.93, .87, .74), draw=None):
    if T < t0: return
    k = back((T-t0)/.45, 1.1)
    with at(c, x, y+70*(1-k), 1, rot):
        a = clamp((T-t0)/.2); rr(c, -w/2+7, -h/2+10, w, h, 3); sc(c, (0, 0, 0), .35*a); c.fill(); c.rectangle(-w/2, -h/2, w, h); sc(c, col, a); c.fill_preserve(); sc(c, (.5, .42, .3), .5*a); c.set_line_width(1.5); c.stroke()
        if title: text(c, title, 0, -h/2+44, 26, INK, SERIF, a=a)
        for i in range(lines or 0):
            q = random.Random(i+w); yy = -h/2+(78 if title else 40)+i*22; c.move_to(-w/2+28, yy); c.line_to(w/2-28-q.random()*70*(i % 3 == 2), yy); sc(c, INK, .32*a); c.set_line_width(4); c.stroke()
        if draw: draw(c)

# ---------- diamond
def gem(c, x, y, q, t=0, col=(.80, .92, 1), old=False, a=1, sparkle=True):
    """faceted stone, top view; old=True gives the taller Mughal dome cut"""
    n = 12; rx, ry = (q*.86, q*1.05) if old else (q*1.08, q*.96)
    if sparkle: glow(c, x, y, q*2.6, col, .32*a)
    out = [(x+rx*math.cos(i*math.tau/n+.1)*(1+(.05*math.sin(i*2.3) if old else 0)), y+ry*math.sin(i*math.tau/n+.1)) for i in range(n)]
    mid = [(x+rx*.66*math.cos((i+.5)*math.tau/n+.1), y+ry*.66*math.sin((i+.5)*math.tau/n+.1)) for i in range(n)]
    inn = [(x+rx*.36*math.cos(i*math.tau/6+.1), y+ry*.36*math.sin(i*math.tau/6+.1)) for i in range(6)]
    def f(p, i):
        v = .55+.45*math.sin(i*2.4+t*1.7+math.sin(i)*3); poly(c, p); sc(c, tuple(clamp(lerp(z**4*.42+.05, .55+.45*z, v**2)) for z in col), a); c.fill_preserve(); sc(c, (1, 1, 1), .35*a); c.set_line_width(max(.6, q*.012)); c.stroke()
    for i in range(n): f([out[i], out[(i+1) % n], mid[i]], i); f([mid[i], out[(i+1) % n], mid[(i+1) % n]], i+20); f([mid[i], mid[(i+1) % n], inn[(i//2+(i % 2)) % 6]], i+41)
    for i in range(6): f([inn[i], inn[(i+1) % 6], mid[(2*i+1) % n], ], i+60)
    f(inn, 77)
    if sparkle:
        for i in range(3):
            v = max(0, math.sin(t*1.3+i*2.1))**8; star(c, x+rx*.6*math.cos(i*2.2+.5), y+ry*.6*math.sin(i*2.2+.5), q*.55*v, a)
def star(c, x, y, q, a=1):
    if q < .5: return
    poly(c, [(x+(q if i % 2 == 0 else q*.09)*math.cos(i*math.pi/4), y+(q if i % 2 == 0 else q*.09)*math.sin(i*math.pi/4)) for i in range(8)]); sc(c, (1, 1, 1), a); c.fill()
def crown(c, x, y, k=1, t=0, stone=True, col=(.80, .82, .86), cap=(.35, .13, .42)):
    with at(c, x, y, k):
        ell(c, 0, -50, 82, 60); fs(c, cap); 
        for s in (-1, 1): c.move_to(s*92, 0); c.curve_to(s*120, -90, s*40, -130, 0, -112); sc(c, INK); c.set_line_width(17); c.stroke_preserve(); sc(c, col); c.set_line_width(12); c.stroke()
        for i in range(13): ell(c, -90+i*15, -8 if 0 else 0, 5, 5)
        rr(c, -98, -14, 196, 34, 6); fs(c, col)
        for i in range(9): ell(c, -84+i*21, 3, 5.5, 5.5); fs(c, (.95, .97, 1), 1.2)
        for px in (-62, 62): poly(c, [(px, -52), (px+13, -34), (px, -14), (px-13, -34)]); fs(c, col, 2)
        poly(c, [(-26, -66), (26, -66), (32, -14), (-32, -14)]); fs(c, col); ell(c, 0, -122, 11, 11); fs(c, col); 
        if stone: gem(c, 0, -40, 20, t)
        else: ell(c, 0, -40, 17, 17); fs(c, (.1, .08, .12))

# ---------- people (cutout puppets, original designs)
def person(c, x, y, k=1, t=0, robe='7a3b3b', turban=None, beard=None, skin='b9815a', arm=(.15, .1), arm2=(.15, .1), child=False, veil=None, coat=False, plume=False, face=1, sad=False, talk=False, sil=None, sash='d9a441', seed=0, legs=None):
    coat = coat or bool(legs)
    F = (lambda h: hx(sil)) if sil else hx; lw = 0 if sil else 2.6; b = math.sin(t*2+seed)*1.3
    with at(c, x, y, k*face, 0, k):
        rb = F(robe); dk = tuple(v*.76 for v in rb[:3])+(1,) if not sil else rb; sk = F(skin)
        if coat:
            for s in (-1, 1): rr(c, s*15-11, -112 if legs else -92, 22, 108 if legs else 88, 4); fs(c, F(legs or 'd8d2c4'), lw); ell(c, s*15+5, -4, 16, 7); fs(c, F('1c1816'), lw)
            q0 = -104 if legs else -84; pts = [(-34, -196+b), (34, -196+b), (36 if legs else 38, q0), (-36 if legs else -38, q0)]
        else:
            for s in (-1, 1): ell(c, s*17+4, -4, 17, 7); fs(c, F('4a2d1c'), lw)
            pts = [(-32, -196+b), (32, -196+b), (52, -10), (-52, -10)]
        def limb(sx, a, w=21):
            ex, ey = sx+math.sin(a[0])*46, -180+b+math.cos(a[0])*46; q = a[0]+a[1]; hx_, hy = ex+math.sin(q)*42, ey+math.cos(q)*42
            for ww, cc in (((w+5, INK),) if not sil else ())+((w, rb),): c.move_to(sx, -180+b); c.line_to(ex, ey); c.line_to(hx_, hy); sc(c, cc); c.set_line_width(ww); c.set_line_cap(1); c.set_line_join(1); c.stroke()
            ell(c, hx_, hy, 9.5, 9.5); fs(c, sk, lw*.8); return hx_, hy
        limb(-29, (-arm2[0], -arm2[1]))
        poly(c, pts); sc(c, rb); c.fill_preserve(); c.save(); c.clip(); c.rectangle(6, -220, 90, 230); sc(c, dk); c.fill(); c.restore(); poly(c, pts); 
        if not sil: sc(c, INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
        c.new_path()
        if not coat and not sil: rr(c, -40, -122, 80, 17, 4); fs(c, hx(sash)); poly(c, [(-9, -190+b), (9, -190+b), (3, -122), (-3, -122)]); fs(c, hx('efe2c4'), 1.5)
        if coat and not sil and not legs: poly(c, [(-11, -196+b), (11, -196+b), (0, -150)]); fs(c, hx('f2efe8'), 1.5); 
        hk = 1.28 if child else 1; hy = -232+b-(8 if child else 0)
        with at(c, 0, hy, hk, math.sin(t*.9+seed)*.025):
            if veil: poly(c, [(-42, 60), (-38, -18), (-20, -42), (12, -42), (32, -20), (36, 60)]); fs(c, F(veil), lw)
            rr(c, -8, 20, 16, 26, 4); fs(c, sk, lw)
            ell(c, 2, 0, 27, 32); fs(c, sk, lw)
            if beard and not sil:
                bl = 52 if beard[0] == 'L' else 30; bc = hx(beard[1:]); c.move_to(-24, 2); c.curve_to(-26, 28, -12, bl, 3, bl+6); c.curve_to(20, bl, 31, 26, 28, 2); c.curve_to(22, 16, -16, 16, -24, 2); fs(c, bc, 2)
            if not sil:
                bl = (t*1.0+seed*.7) % 3.6 < .12
                for ex in (-4, 16):
                    if bl: c.move_to(ex-5, -3); c.line_to(ex+5, -3); sc(c, INK); c.set_line_width(2.5); c.stroke()
                    else: ell(c, ex, -3, 5, 4.2); sc(c, (1, 1, 1)); c.fill(); ell(c, ex+1.3, -3, 2.7, 3.2); sc(c, INK); c.fill()
                    s = (1 if ex > 5 else -1)*(4 if sad else .8); c.move_to(ex-7, -12-s*.5*(1 if ex < 5 else 1)); c.line_to(ex+7, -12+s*.5); sc(c, INK); c.set_line_width(3.4); c.stroke()
                c.move_to(9, 0); c.line_to(13, 9); c.line_to(7, 10); sc(c, INK, .6); c.set_line_width(2); c.stroke()
                mo = 3+2.5*math.sin(t*13) if talk else 0
                if mo: ell(c, 8, 18, 6, max(mo, .8)); sc(c, (.35, .1, .1)); c.fill()
                else: c.move_to(1, 18+(3 if sad else 0)); c.curve_to(5, 18 if sad else 21, 11, 18 if sad else 21, 15, 18+(3 if sad else 0)); sc(c, INK); c.set_line_width(2.4); c.stroke()
            if turban:
                tc = F(turban); c.move_to(-30, -8); c.curve_to(-44, -46, -8, -62, 14, -52); c.curve_to(40, -46, 38, -18, 31, -10); c.curve_to(14, -24, -12, -24, -30, -8); fs(c, tc, lw)
                if not sil:
                    for u in (0, 9, 18): c.move_to(-29+u*.6, -14-u); c.curve_to(-8, -34-u, 14, -32-u, 32-u*.3, -16-u*.6); sc(c, INK, .35); c.set_line_width(1.8); c.stroke()
                if plume: c.move_to(8, -46); c.curve_to(4, -72, 14, -88, 26, -92); sc(c, F('f2efe8')); c.set_line_width(6); c.stroke(); ell(c, 8, -42, 6, 7); fs(c, F('c8332f'), lw*.6)
            elif not veil: c.move_to(-27, 2); c.curve_to(-36, -40, 26, -48, 29, -8); c.curve_to(16, -22, -10, -24, -18, -10); c.close_path(); fs(c, F('241a15'), lw)
        return limb(29, arm)

# ---------- map (land only, no modern borders)
_land = None; _maps = {}
def land():
    global _land
    if _land is None:
        d = json.load(open(P+'/build/land-50m.json')); s, o = d['transform']['scale'], d['transform']['translate']; arcs = []
        for a in d['arcs']:
            x = y = 0; q = []
            for dx, dy in a: x += dx; y += dy; q.append((x*s[0]+o[0], y*s[1]+o[1]))
            arcs.append(q)
        g = d['objects']['land']; ps = []
        for ge in (g.get('geometries') or [g]):
            for pg in (ge['arcs'] if ge['type'] == 'MultiPolygon' else [ge['arcs']]):
                rings = []
                for ring in pg:
                    q = []
                    for i in ring: q += (arcs[i] if i >= 0 else arcs[~i][::-1])
                    rings.append(q)
                ps.append(rings)
        _land = ps
    return _land
class Map:
    def __init__(s, lon0, lon1, latc, style='teal'):
        s.k = W/(lon1-lon0); s.l0 = lon0; s.m = lambda la: math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2))); s.mc = s.m(latc); s.style = style; s.key = (lon0, lon1, latc, style)
    def xy(s, lon, lat): return ((lon-s.l0)*s.k, H/2-(s.m(lat)-s.mc)*s.k)
    def draw(s, c):
        if s.key not in _maps:
            Z = 2.6; sf = cairo.ImageSurface(cairo.FORMAT_RGB24, int(W*Z), int(H*Z)); q = cairo.Context(sf); q.scale(Z, Z)
            sea, ld, ln = {'teal': ((.10, .17, .18), (.29, .36, .31), (.55, .60, .48)), 'parch': ((.66, .60, .46), (.89, .82, .66), (.42, .32, .20))}[s.style]
            sc(q, sea); q.paint()
            for i in range(-180, 181, 5): x, _ = s.xy(i, 0); q.move_to(x, 0); q.line_to(x, H)
            for i in range(-60, 80, 5): _, y = s.xy(0, i); q.move_to(0, y); q.line_to(W, y)
            sc(q, (1, 1, 1), .05); q.set_line_width(1); q.stroke()
            q.set_fill_rule(1)
            for rings in land():
                for g in rings:
                    p = [s.xy(a, max(-75, min(80, b))) for a, b in g]
                    if max(a for a, _ in p) < -50 or min(a for a, _ in p) > W+50: continue
                    poly(q, p)
            sc(q, ln, .25); q.set_line_width(9); q.set_line_join(1); q.stroke_preserve(); sc(q, ld); q.fill_preserve(); sc(q, ln); q.set_line_width(1.5); q.stroke()
            b = np.ndarray(shape=(sf.get_height(), sf.get_width(), 4), dtype=np.uint8, buffer=sf.get_data()); n = noise(sf.get_height(), sf.get_width(), (12, 40, 130), 2)
            b[..., :3] = np.clip(b[..., :3]*(1+.05*n[..., None]), 0, 255).astype(np.uint8); sf.mark_dirty(); _maps[s.key] = (sf, Z)
        sf, Z = _maps[s.key]; c.save(); c.scale(1/Z, 1/Z); c.set_source_surface(sf); c.paint(); c.restore()
    def cam(s, c, z, x, y): cam(c, z, max(W/2/z, min(W-W/2/z, x)), max(H/2/z, min(H-H/2/z, y)))
    def cliplnd(s, c):
        for rings in land():
            for g in rings[:1]:
                if len(g) > 400:
                    p = [s.xy(a, max(-75, min(80, b))) for a, b in g]
                    if max(a for a, _ in p) > 0 and min(a for a, _ in p) < W: poly(c, p)
        c.clip()
    def city(s, c, T, t0, lon, lat, name, z=1, dx=14, dy=-12, an='l', sub=None):
        k = pop(T, t0)
        if k <= 0: return
        with at(c, *s.xy(lon, lat), k/z):
            u = (T-t0) % 1.6/1.6; ell(c, 0, 0, 8+26*u, 8+26*u); sc(c, RED, 1-u); c.set_line_width(3); c.stroke(); ell(c, 0, 0, 8, 8); fs(c, RED, 2.5, (1, 1, 1))
            p = s.style == 'parch'; text(c, name, dx, dy, 27, INK if p else (1, 1, 1), SERIF, an=an, shadow=0 if p else 2)
            if sub: text(c, sub, dx, dy+22, 18, (.35, .16, .1) if p else (.95, .85, .6), an=an, bold=p, shadow=0 if p else 1.5)
    def route(s, c, T, t0, d, pts, z=1, gemq=0, bend=.12, col=RED):
        """dashed route through (lon,lat) points; returns the head position"""
        k = r(T, t0, d); p = [s.xy(*q) for q in pts]; o = []
        for i in range(len(p)-1):
            (x0, y0), (x1, y1) = p[i], p[i+1]; mx, my = (x0+x1)/2+(y1-y0)*bend, (y0+y1)/2-(x1-x0)*bend
            o += [((1-u)**2*x0+2*u*(1-u)*mx+u*u*x1, (1-u)**2*y0+2*u*(1-u)*my+u*u*y1) for u in [j/24 for j in range(25)]]
        c.save(); c.set_dash([14/z, 8/z]); scrawl(c, T, t0, o, d, 5/z, col); c.restore()
        L = [0]
        for i in range(len(o)-1): L.append(L[-1]+math.dist(o[i], o[i+1]))
        g = L[-1]*k; i = next((i for i, v in enumerate(L) if v >= g), len(L)-1); h = o[i]
        if gemq and T > t0-.3: gem(c, h[0], h[1]-gemq*.4/z, gemq/z, T)
        return h

# ---------- captions
def chunks():
    out = []
    for o in TM:
        ws = o['t'].split(); n = len(ws); nw = len(o['w']); sent = [[]]
        for i, w in enumerate(ws):
            sent[-1].append(i)
            if w[-1] in '.?!' and i < n-1: sent.append([])
        cost = lambda g: len(' '.join(ws[i] for i in g)); parts = []
        for g in sent:
            L = cost(g); m = -(-L//38)
            if m == 1: parts.append(g); continue
            best = None   # balanced split, prefers commas
            import itertools
            for cut in itertools.combinations(range(1, len(g)), m-1):
                q = [g[a:b] for a, b in zip((0,)+cut, cut+(len(g),))]; v = sum((cost(x)-L/m)**2 for x in q)+sum(4000 for x in q if cost(x) > 44)-sum(130 for x in q[:-1] if ws[x[-1]][-1] == ',')
                if best is None or v < best[0]: best = (v, q)
            parts += best[1]
        f = lambda j: o['w'][min(nw-1, int(round(j/n*nw)))][0]
        for a, g in enumerate(parts): out.append([o['s'] if a == 0 else f(g[0]), o['e']+.15 if a == len(parts)-1 else f(g[-1]+1), ' '.join(ws[i] for i in g)])
    for a, b in zip(out, out[1:]):
        if 0 < b[0]-a[1] < .5: a[1] = b[0]
        a[1] = min(a[1], b[0])
    return out
CH = chunks()
def captions(c, T):
    for a, b, s in CH:
        if a <= T < b:
            k = clamp((T-a)/.12); font(c, SANS, 35); w = tw(c, s)
            rr(c, W/2-w/2-22, 634-42, w+44, 57, 10); sc(c, (0, 0, 0), .55*k); c.fill()
            c.move_to(W/2-w/2, 634); c.text_path(s); sc(c, (0, 0, 0), k); c.set_line_width(6); c.set_line_join(1); c.stroke_preserve(); sc(c, (1, 1, 1), k); c.fill(); return
