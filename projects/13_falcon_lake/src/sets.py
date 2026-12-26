"""Shared sets and props (from the Lake Nyos film) + the new ones for Falcon Lake."""
from kd import *
import kd
COLD = (.62, .78, .95); WARM = (1, .70, .32); GREY = (.62, .66, .70)
# ---------- shared sets
_bd = {}
def board(c, seed=0):
    """dark investigation board"""
    if seed not in _bd:
        n = np.random.default_rng(seed); a = .5+.16*noise(900, 1600, (10, 40, 120), seed); g = n.normal(0, 1, (900, 1600)); base = np.array([[.10, .15, .19], [.16, .13, .11], [.09, .11, .15]][seed % 3])
        b = np.clip((.78+.4*a+.03*g)[..., None]*base*255, 0, 255).astype(np.uint8); b = np.dstack([b[..., 2], b[..., 1], b[..., 0], np.full(b.shape[:2], 255, np.uint8)]).copy(); _bd[seed] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, 1600, 900), b)
    c.save(); c.translate(-160, -90); c.set_source_surface(_bd[seed][0]); c.paint(); c.restore(); vig(c, .5)
_fg = {}
def fogtex(seed=1):
    if seed not in _fg:
        n = noise(320, 2600, (30, 80, 190), seed); y = np.linspace(0, 1, 320)[:, None]; a = np.clip(.62+.30*n, 0, 1)*np.clip((y-.05)/.55, 0, 1)**1.3*np.clip((1-y)/.16, 0, 1); a = (a*255).astype(np.uint8); b = np.dstack([a]*4).copy(); _fg[seed] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 2600, 320), b)
    return _fg[seed][0]
def gfog(c, T, y, h, front=99999, back=-99999, a=.6, col=(.72, .80, .90), soft=260, sp=22):
    """low ground fog of height h whose foot is y; it covers x from back to front"""
    if a <= 0: return
    c.push_group()
    for s, v in ((1, sp), (2, -sp*.6)):
        tx = fogtex(s); k = h/320; o = (T*v+s*400) % 700; c.save(); c.translate(-300-o*.7+(200 if v < 0 else 0), y-h); c.scale(max(k, .8), k); sc(c, col, a); c.mask_surface(tx, 0, 0); c.restore()
    c.pop_group_to_source(); g = cairo.LinearGradient(front-soft, 0, front, 0)
    if back > -9999: g = cairo.LinearGradient(back, 0, front, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.2, 0, 0, 0, 1); g.add_color_stop_rgba(.75, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    else: g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.mask(g)
def ridge(c, y, col, seed, amp=60, off=0, rim=None, trees=0):
    q = random.Random(seed); p = [q.random()*6 for _ in range(4)]; f = lambda x: y+amp*(math.sin((x+off)*.0036+p[0])+.45*math.sin((x+off)*.0097+p[1])+.16*math.sin((x+off)*.027+p[2])+.06*math.sin((x+off)*.071+p[3]))
    pts = [(x, f(x)) for x in range(-300, W+301, 12)]
    if trees:
        for i in range(trees):
            x = q.uniform(-280, W+280); h = q.uniform(13, 30); poly(c, [(x-h*.3, f(x)+3), (x, f(x)-h), (x+h*.3, f(x)+3)])
        sc(c, hx(col)); c.fill()
    poly(c, [(-300, H+300)]+pts+[(W+300, H+300)]); a = hx(col); g = cairo.LinearGradient(0, y-amp*1.6, 0, y+300); u = rim or tuple(min(1, v*1.45) for v in a[:3]); g.add_color_stop_rgb(0, *u[:3]); g.add_color_stop_rgb(.45, *a[:3]); g.add_color_stop_rgb(1, *(v*.7 for v in a[:3])); c.set_source(g); c.fill(); return f
_st = [(random.Random(i).random()*1500-100, random.Random(i+999).random()**1.4*380, random.Random(i+77).random()) for i in range(190)]
def nightsky(c, T, moon=(1010, 120), top='050a17', bot='22365c'):
    grad(c, [(0, top), (.62, bot), (1, '2c4166')])
    for x, y, q in _st: ell(c, x, y, .7+q*1.0, .7+q*1.0); sc(c, (.85, .92, 1), (.25+.6*q)*(.7+.3*math.sin(T*2+q*40))); c.fill()
    if moon: glow(c, *moon, 210, (.6, .75, 1), .34); ell(c, *moon, 30, 30); sc(c, (.90, .94, 1)); c.fill(); ell(c, moon[0]-9, moon[1]-5, 6, 6); ell(c, moon[0]+9, moon[1]+9, 4, 4); sc(c, (.75, .82, .92)); c.fill()
def hut(c, x, y, k=1, lit=1, night=True, T=0, smoke_=False, door=True):
    with at(c, x, y, k):
        wall = lerp3((.60, .40, .25), (.20, .18, .20), .85 if night else 0); th = lerp3((.72, .56, .32), (.20, .19, .24), .85 if night else 0)
        if smoke_:
            for i in range(7): u = (T*.13+i/7) % 1; ell(c, 14+math.sin(u*5+i)*12+u*34, -148-u*130, 8+26*u, 8+22*u); sc(c, (.8, .8, .82), .26*(1-u)*min(1, u*6)); c.fill()
        ell(c, 0, 2, 98, 10); sc(c, (0, 0, 0), .32); c.fill()
        poly(c, [(-68, -78), (68, -78), (62, 0), (-62, 0)]); g = cairo.LinearGradient(-68, 0, 68, 0); g.add_color_stop_rgb(0, *(v*1.12 for v in wall)); g.add_color_stop_rgb(1, *(v*.7 for v in wall)); c.set_source(g); c.fill_preserve(); sc(c, (.04, .04, .06)); c.set_line_width(2.4); c.stroke()
        for i in range(5): c.move_to(-66+i*3, -66+i*15); c.line_to(-40+i*21, -66+i*15); sc(c, (0, 0, 0), .16); c.set_line_width(2); c.stroke()
        if door: poly(c, [(-16, 0), (-15, -54), (15, -54), (16, 0)]); sc(c, (.10, .08, .08)); c.fill()
        for wx in (-42, 40):
            rr(c, wx-11, -58, 22, 22, 3); sc(c, lerp3((.05, .06, .09), (1, .76, .36), lit)); c.fill_preserve(); sc(c, (.05, .04, .05)); c.set_line_width(2.4); c.stroke(); c.move_to(wx, -58); c.line_to(wx, -36); c.stroke()
            glow(c, wx, -47, 74, WARM, .42*lit*(1.0 if night else .3))
        if lit and door: glow(c, 0, -10, 60, WARM, .22*lit*(1 if night else 0)); 
        poly(c, [(-92, -70), (-6, -152), (6, -152), (92, -70), (60, -78), (30, -72), (0, -79), (-30, -72), (-60, -78)]); g = cairo.LinearGradient(-92, 0, 92, 0); g.add_color_stop_rgb(0, *(v*1.2 for v in th)); g.add_color_stop_rgb(1, *(v*.68 for v in th)); c.set_source(g); c.fill_preserve(); sc(c, (.04, .04, .06)); c.set_line_width(2.4); c.stroke()
        for i in range(-6, 7): c.move_to(i*1.2, -146); c.line_to(i*13, -78); 
        sc(c, (0, 0, 0), .17); c.set_line_width(1.6); c.stroke()
def lerp3(a, b, k): return tuple(lerp(u, v, k) for u, v in zip(a, b))
HUTS = [(150, 520, .74), (330, 560, 1.0), (560, 505, .66), (760, 575, 1.12), (985, 520, .78), (1150, 565, .98)]
def village(c, T, lit=1, night=True, dawn=0, smoke_=False, off=0, fogf=None, fa=.6, fh=110):
    """the village set; lit = number or fn(i) -> 0..1"""
    if night: nightsky(c, T); ridge(c, 330, '16263f', 3, 60, off*.2); ridge(c, 420, '101d31', 8, 44, off*.4, trees=60)
    elif dawn: grad(c, [(0, '8fa3b8'), (.45, 'd6cdbf'), (.7, 'e9d9bd'), (1, 'b9b39e')]); glow(c, 930, 330, 330, (1, .93, .75), .7); ridge(c, 330, '8b9a9c', 3, 60, off*.2); ridge(c, 420, '6f8278', 8, 44, off*.4, trees=60)
    else: grad(c, [(0, 'e88f4a'), (.4, 'f6c275'), (.7, 'f9dda0'), (1, 'c98d4e')]); glow(c, 260, 300, 380, (1, .9, .6), .85); ell(c, 260, 300, 38, 38); sc(c, (1, .96, .82)); c.fill(); ridge(c, 330, 'a9764f', 3, 60, off*.2); ridge(c, 420, '7d6a3c', 8, 44, off*.4, trees=60)
    ridge(c, 505, '18273a' if night else '66796a' if dawn else '6a7a38', 12, 14, off*.7); order = sorted(range(6), key=lambda i: HUTS[i][1])
    for j, i in enumerate(order):
        x, y, q = HUTS[i]; hut(c, x-off, y, q, lit(i) if callable(lit) else lit, night, T+i, smoke_)
        if fogf is not None and j == 2: gfog(c, T, y+44, fh, fogf-60, a=fa*.8)
    if fogf is not None: gfog(c, T, 640, fh*1.35, fogf, a=fa)
def water(c, y, col1, col2, T, y1=H, a=.22):
    g = cairo.LinearGradient(0, y, 0, y1); g.add_color_stop_rgba(0, *hx(col1)); g.add_color_stop_rgba(1, *hx(col2)); c.set_source(g); c.rectangle(-300, y, W+600, y1-y); c.fill(); q = random.Random(3)
    for i in range(44): u = i/44; yy = y+6+(y1-y)*u**1.5; x = q.random()*1500-120+math.sin(T*.7+i)*22; w = 18+70*u*q.random()+10; c.move_to(x, yy); c.line_to(x+w, yy); sc(c, (1, 1, 1), a*(.4+.6*abs(math.sin(T*.9+i*1.7)))); c.set_line_width(1+1.6*u); c.stroke()
def lakeview(c, T, mood='night', rise=0, off=0):
    """crater lake seen from the shore"""
    N = dict(night=(None, '1a2b48', '13213a', '16305a', '0a1730'), day=([(0, '5fa8d8'), (.6, 'd9ece6'), (1, 'fff')], '7da06a', '55813f', '2f86c4', '0f4a86'), red=([(0, '8b98a0'), (.6, 'd9cfbd'), (1, 'ccc0a8')], '8b9a78', '5f7a4a', 'b2583a', '6e2a1c'), dusk=([(0, '3a3f63'), (.45, 'd98a5a'), (.62, 'f4c587'), (1, 'f4c587')], '6b5560', '43414c', 'b07a62', '39405e'))[mood]
    if N[0]: grad(c, [(o, h if len(h) == 6 else 'e8eee6') for o, h in N[0]]) 
    else: nightsky(c, T, (930, 105))
    ridge(c, 330, N[1], 5, 70, off*.3); ridge(c, 395, N[2], 9, 46, off*.5, trees=70); water(c, 428, N[3], N[4], T)
    if mood == 'night':
        for i in range(16): c.rectangle(930-26-i*2.4+math.sin(T*2+i)*7, 436+i*13, 52+i*4.8, 3); sc(c, (.8, .88, 1), .32*(1-i/17)); c.fill()
def person2(c, x, y, k, t, **q): q.setdefault('skin', '6b4329'); person(c, x, y, k, t, **q)
def lying(c, x, y, k, col, night=True):
    """someone under a blanket: only the shape and a hand"""
    with at(c, x, y, k):
        rr(c, -150, -20, 300, 26, 5); fs(c, hx('6b4a30'), 2.4); [(c.rectangle(s*138-6, 4, 12, 34), fs(c, hx('523621'), 2.2)) for s in (-1, 1)]; rr(c, -146, -46, 66, 28, 12); fs(c, hx('d6cbb4'), 2.4)
        ell(c, -100, -56, 25, 21); fs(c, hx('241a15'), 2.4)
        c.move_to(-84, -20); c.curve_to(-84, -78, -30, -84, 10, -66); c.curve_to(60, -62, 110, -58, 146, -40); c.line_to(148, -18); c.close_path(); fs(c, hx(col), 2.6); [(c.move_to(-50+i*46, -72+i*5), c.curve_to(-46+i*46, -50, -56+i*46, -36, -46+i*46, -20)) for i in range(4)]; sc(c, INK, .3); c.set_line_width(2.4); c.stroke()
def hand(c, x, y, k, rot=0, sleeve=None, L=300):
    with at(c, x, y, k, rot):
        if sleeve: rr(c, -19, -60-L, 38, L+8, 12); fs(c, hx(sleeve), 2.6)
        rr(c, -12, -78, 24, 84, 10); fs(c, hx('6b4329'), 2.4)
        for i in range(4): rr(c, -14+i*7.4, 2, 7, 25-abs(i-1.5)*3, 3.4); fs(c, hx('6b4329'), 1.8)
        rr(c, -20, -8, 8, 22, 4); fs(c, hx('6b4329'), 1.8)
def cow(c, x, y, k, col='5a4334', down=False, sil=False, t=0):
    with at(c, x, y, k):
        q = hx(col); lw = 0 if sil else 2.4
        if down: ell(c, 0, -17, 62, 22); fs(c, q, lw); ell(c, -72, -10, 22, 13, .2); fs(c, q, lw); [(rr(c, 6+i*18, -8, 40, 8, 4), fs(c, q, lw)) for i in (0, 1)]; c.move_to(-82, -20); c.curve_to(-96, -30, -92, -40, -86, -42)
        else:
            for px in (-40, -26, 30, 44): rr(c, px-5, -40, 10, 40, 4); fs(c, q, lw)
            rr(c, -56, -82, 114, 48, 20); fs(c, q, lw); nod = 6*math.sin(t*.8); poly(c, [(-50, -80), (-86, -92+nod), (-100, -72+nod), (-88, -62+nod), (-52, -56)]); fs(c, q, lw); c.move_to(-84, -92+nod); c.curve_to(-98, -104+nod, -94, -116+nod, -86, -118+nod)
        sc(c, (.9, .86, .74) if not sil else q); c.set_line_width(4); c.stroke()
# ---------- titles and labels
def symb(c, T, t0, s='Prateekatmak chitra (animation)'): 
    a = r(T, t0)*.8; font(c, SANS, 16, False); w = tw(c, s); rr(c, W-w-54, 26, w+28, 30, 15); sc(c, (0, 0, 0), .5*a); c.fill(); text(c, s, W-40, 46, 16, (1, 1, 1), bold=False, an='r', a=a)
def big(c, T, t0, s, y=H/2, size=84, col=(1, 1, 1), t1=1e9, x=W/2, f=SANS):
    a = r(T, t0, .35)*(1-r(T, t1, .35))
    if a > 0:
        with at(c, x, y, .94+.06*r(T, t0, .5)+.006*(T-t0)): text(c, s, 0, 0, size, col, f, a=a, shadow=4)
def chapter(c, T, t0, n, s, d=2.5):
    """full black chapter card that clears after d seconds"""
    u = T-t0
    if u > d+.6: return
    a = 1-ez((u-d)/.6); sc(c, (.02, .03, .045), a); c.paint(); glow(c, W/2, H/2-10, 420, (.18, .34, .55), .30*a)
    b = a*ez(u/.4); text(c, f'A D H Y A A Y   {n}', W/2, 300, 24, COLD, a=b); text(c, s, W/2, 388, 78, (1, 1, 1), SERIF, a=b, shadow=3); w = 210*ez((u-.2)/.7); c.rectangle(W/2-w, 424, 2*w, 3); sc(c, RED, a); c.fill()
def real(c, T, t0, name, credit, crop=None, z=(1.03, 1.12), pan=(0, 0), what='ASLI PHOTO', t1=1e9):
    """real photograph, full frame, blurred sides if it is not wide"""
    if T < t0 or T > t1: return
    s, iw, ih, _ = img(name, crop); u = min(1, (T-t0)/6); a = clamp((T-t0)/.25); zz = lerp(*z, u); c.push_group(); key = ('bl', name, crop)
    if iw/ih < 1.4:
        if key not in kd._im:
            import cv2; b = kd._im[(name, crop, 0)][3]; h2 = int(iw*9/16); q = b[(ih-h2)//2:(ih+h2)//2] if h2 < ih else b; q = cv2.GaussianBlur(cv2.resize(q, (320, 180), interpolation=cv2.INTER_AREA), (0, 0), 9); q = (q*.42).astype(np.uint8); q = cv2.resize(q, (1280, 720), interpolation=cv2.INTER_CUBIC).copy(); kd._im[key] = (cairo.ImageSurface.create_for_data(q, cairo.FORMAT_RGB24, 1280, 720), q)
        c.set_source_surface(kd._im[key][0]); c.paint(); w = min(1120, 510*iw/ih)
        with at(c, W/2+pan[0]*u, 320, zz*.985): hh = w*ih/iw; c.rectangle(-w/2-9, -hh/2-9, w+18, hh+18); sc(c, (.95, .93, .88)); c.fill(); pic(c, name, 0, 0, w, crop)
    else:
        k = max(W/iw, H/ih)
        with at(c, W/2+pan[0]*u, H/2+pan[1]*u, zz): pic(c, name, 0, 0, iw*k, crop)
    c.pop_group_to_source(); c.paint_with_alpha(a); vig(c, .45*a)
    s = f'{what}  ·  {credit}'; font(c, SANS, 18); w = tw(c, s); u = ez((T-t0-.2)/.4); c.rectangle(34, 30, (w+34)*u, 38); sc(c, (.04, .05, .07), .82); c.fill(); c.rectangle(34, 30, 6, 38*u); sc(c, RED); c.fill(); text(c, s, 54, 55, 18, CREAM, an='l', a=u)
# ---------- lake cross-section
def bowl(x, d=350, w=330): 
    u = abs(x-W/2)/w; return max(0, 1-u**2.6)*d if u < 1 else 0
def section(c, T, fill=1, co2=0, layers=0, top=(.10, .42, .72), sky='night', magma=0, rise=0, flip=0, red=0, y0=150, d=350, bub=0, rock=True):
    """lake cut open. y0 = water surface, d = depth in units, co2 0..1 = gas stored in the deep layer"""
    if sky == 'night': grad(c, [(0, '070d1b'), (.3, '1c2d4d')])
    elif sky == 'day': grad(c, [(0, '6fb0d8'), (.22, 'd3e6e2')])
    else: grad(c, [(0, '0b1119'), (1, '101a24')])
    pts = [(-440, y0-34)]+[(x, y0-34 if abs(x-W/2) > 395 else y0-96*math.exp(-((abs(x-W/2)-372)/26)**2)*0-(34*ez((abs(x-W/2)-330)/65)) if abs(x-W/2) >= 330 else y0+bowl(x, d)) for x in range(0, W+1, 8)]+[(W+440, y0-34)]
    c.push_group(); poly(c, pts+[(W+440, H+40), (-440, H+40)]); g = cairo.LinearGradient(0, y0, 0, H); g.add_color_stop_rgb(0, .34, .28, .22); g.add_color_stop_rgb(.5, .22, .18, .17); g.add_color_stop_rgb(1, .12, .10, .11); c.set_source(g); c.fill()
    q = random.Random(2)
    for i in range(70): x, y = q.random()*W, y0+20+q.random()*560; ell(c, x, y, 10+q.random()*34, 2+q.random()*3, q.random()*.4-.2); sc(c, (0, 0, 0) if i % 2 else (.6, .5, .4), .13); c.fill()
    c.pop_group_to_source(); c.paint()
    wy = y0+(1-fill)*d; c.save(); poly(c, [(x, y0+bowl(x, d)) for x in range(W//2-330, W//2+331, 6)]); c.clip(); g = cairo.LinearGradient(0, y0, 0, y0+d); t2 = lerp3(top, (.70, .27, .14), red); g.add_color_stop_rgb(0, *t2); g.add_color_stop_rgb(.35, *lerp3((.06, .25, .50), (.42, .17, .13), red)); g.add_color_stop_rgb(1, *lerp3((.02, .08, .20), (.10, .07, .12), red)); c.set_source(g); c.rectangle(0, wy, W, H); c.fill()
    if co2 > 0:
        g = cairo.LinearGradient(0, y0+d*(1-.62*co2), 0, y0+d); g.add_color_stop_rgba(0, .62, .85, .55, 0); g.add_color_stop_rgba(1, .72, .92, .50, .60*min(1, co2*1.4)); c.set_source(g); c.rectangle(0, y0, W, d); c.fill(); q = random.Random(9)
        for i in range(int(150*co2)): x = W/2+(q.random()-.5)*600; y = y0+d*(1-q.random()*.6*co2); ell(c, x+math.sin(T*.8+i)*4, y+math.sin(T*1.1+i*2)*4, 2.4+q.random()*2.6, 2.4+q.random()*2.6); sc(c, (.9, 1, .75), .75); c.fill()
    if bub > 0:
        for i in range(int(90*bub)): q = random.Random(i); u = (T*(.16+.2*q.random())+q.random()) % 1; x = W/2+(q.random()-.5)*(120+300*u)+math.sin(u*14+i)*9; s = 2.5+9*u; ell(c, x, y0+d*(1-u), s, s); sc(c, (.9, .97, 1), .75); c.set_line_width(2); c.stroke()
    if layers:
        for i in range(1, 6): yy = y0+d*i/6; c.move_to(0, yy); [c.line_to(x, yy+3*math.sin(x*.03+T*1.1+i)) for x in range(0, W+1, 14)]; sc(c, (.8, .92, 1), .5*clamp(layers*6-i)); c.set_line_width(2); c.set_dash([12, 8]); c.stroke(); c.set_dash([])
    c.restore(); c.move_to(W/2-330*(1 if fill == 1 else max(.05, (1-(1-fill))**.4)), wy); c.line_to(W/2+330*(1 if fill == 1 else max(.05, fill**.4)), wy); sc(c, (.8, .92, 1), .8); c.set_line_width(2.4); c.stroke()
    if magma:
        glow(c, W/2, H+20, 460, (1, .35, .1), .62*magma); c.move_to(W/2-300, H+30); c.curve_to(W/2-140, H-70, W/2+130, H-64, W/2+300, H+30); sc(c, (1, .47, .15), magma); c.fill()
        for i in range(int(40*magma)): q = random.Random(i); u = (T*.13+q.random()) % 1; x = W/2+(q.random()-.5)*160+math.sin(u*9+i)*14; ell(c, x, H-40-u*(H-40-y0-d), 3.4, 3.4); sc(c, (.9, 1, .75), .85*min(1, u*8, (1-u)*8)); c.fill()
def meter(c, x, y, h, v, label, col=(.55, .80, .40), w=42):
    rr(c, x-w/2, y-h, w, h, 8); sc(c, (.05, .07, .10), .85); c.fill_preserve(); sc(c, (.8, .86, .92)); c.set_line_width(2.6); c.stroke(); c.save(); rr(c, x-w/2+4, y-h+4, w-8, h-8, 5); c.clip(); q = lerp3(col, (.9, .25, .18), ez((v-.55)/.45)); c.rectangle(x-w/2, y-h*v, w, h); sc(c, q); c.fill(); c.restore()
    for i in range(1, 5): c.move_to(x+w/2, y-h*i/5); c.line_to(x+w/2+9, y-h*i/5); sc(c, (.8, .86, .92)); c.set_line_width(2); c.stroke()
    text(c, label, x, y+30, 20, CREAM, shadow=2)
def arrow(c, T, t0, a, b, col=(1, 1, 1), lw=6, d=.4):
    k = r(T, t0, d)
    if k <= 0: return
    e = (lerp(a[0], b[0], k), lerp(a[1], b[1], k)); g = math.atan2(b[1]-a[1], b[0]-a[0]); c.move_to(*a); c.line_to(*e); sc(c, col); c.set_line_width(lw); c.set_line_cap(1); c.stroke(); poly(c, [(e[0]+math.cos(g)*lw*2.4, e[1]+math.sin(g)*lw*2.4), (e[0]+math.cos(g+2.3)*lw*2.2, e[1]+math.sin(g+2.3)*lw*2.2), (e[0]+math.cos(g-2.3)*lw*2.2, e[1]+math.sin(g-2.3)*lw*2.2)]); c.fill()
def cross(c, T, t0, x, y, q=48): scrawl(c, T, t0, [(x-q, y-q), (x+q, y+q)], .18, 11); scrawl(c, T, t0+.16, [(x+q, y-q), (x-q, y+q)], .18, 11)
def card(c, T, t0, x, y, w, h, title=None, col=(.11, .16, .21), draw=None, sub=None, a=1):
    k = pop(T, t0)
    if k <= 0: return
    with at(c, x, y, k):
        rr(c, -w/2+6, -h/2+9, w, h, 12); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -w/2, -h/2, w, h, 12); sc(c, col); c.fill_preserve(); sc(c, (.75, .82, .88), .55); c.set_line_width(2.4); c.stroke()
        if draw: draw(c)
        if title: text(c, title, 0, h/2-(44 if sub else 22), 27, (1, 1, 1))
        if sub: text(c, sub, 0, h/2-18, 18, COLD, bold=False)
def bottle_draw(c, x, y, k, T, fill=.82, fizz=0, col=(.55, .78, .62), cap=True, shake=0, rot=0, press=0):
    """glass soda bottle, foot at y; fizz 0..1, press = bubbles stored"""
    with at(c, x+math.sin(T*38)*9*shake, y, k, rot+math.sin(T*33)*.05*shake):
        def sh(): c.new_sub_path(); c.move_to(-46, 0); c.line_to(-46, -150); c.curve_to(-46, -205, -17, -205, -17, -262); c.line_to(17, -262); c.curve_to(17, -205, 46, -205, 46, -150); c.line_to(46, 0); c.close_path()
        sh(); sc(c, (.75, .9, .95), .20); c.fill(); c.save(); sh(); c.clip(); c.rectangle(-60, -262*fill, 120, 300); g = cairo.LinearGradient(0, -262, 0, 0); g.add_color_stop_rgba(0, *(min(1, v*1.25) for v in col), .92); g.add_color_stop_rgba(1, *(v*.55 for v in col), .95); c.set_source(g); c.fill(); q = random.Random(4)
        for i in range(int(12+80*max(fizz, press))): u = (T*(.25+q.random()*.5)*(1 if fizz else .12)+q.random()) % 1; ell(c, (q.random()-.5)*80*(1-.62*max(0, u-.6)/.4), -u*250*fill, 1.8+q.random()*3.4, 1.8+q.random()*3.4); sc(c, (1, 1, 1), .8); c.fill()
        rr(c, -36, -140, 9, 120, 4); sc(c, (1, 1, 1), .38); c.fill(); c.restore(); sh(); sc(c, (.92, .97, 1), .9); c.set_line_width(3); c.stroke()
        if fizz > .5:
            for i in range(60): q = random.Random(i); u = (T*1.5+q.random()) % 1; an = -math.pi/2+(q.random()-.5)*.8; v = (260+260*q.random())*fizz; ell(c, math.cos(an)*v*u, -262+math.sin(an)*v*u+260*u*u, 6+13*u, 6+13*u); sc(c, (1, 1, 1), .85*(1-u)); c.fill()
        if cap: rr(c, -22, -280, 44, 22, 4); fs(c, hx('c23a34'), 2.6); [(c.move_to(-16+i*8, -278), c.line_to(-16+i*8, -260)) for i in range(5)]; sc(c, (1, 1, 1), .4); c.set_line_width(2); c.stroke()
def fly(c, x, y, k, T, dead=False, rot=0):
    with at(c, x, y, k, rot, -k if dead else k):
        w = .3 if dead else .9+.5*math.sin(T*70)
        for s in (-1, 1): ell(c, -8, -10, 22, 8*w, s*.5+.5); sc(c, (.8, .88, .95), .45); c.fill()
        ell(c, 0, 0, 16, 10); sc(c, (.10, .11, .13)); c.fill(); ell(c, 16, -1, 8, 8); c.fill(); ell(c, 20, -3, 4, 4.6); sc(c, (.55, .16, .12)); c.fill(); [(c.move_to(-6+i*7, 6), c.line_to(-10+i*9, 18)) for i in range(3)]; sc(c, (.08, .08, .1)); c.set_line_width(2); c.stroke()
_ct = {}
def country(m, ids):
    if (m.key, ids) not in _ct:
        d = json.load(open(P+'/build/countries-50m.json')); s, o = d['transform']['scale'], d['transform']['translate']; out = []
        for g in d['objects']['countries']['geometries']:
            if str(g.get('id')) in ids:
                for pg in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
                    q = []
                    for i in pg[0]:
                        a = d['arcs'][i if i >= 0 else ~i]; x = y = 0; p = []
                        for dx, dy in a: x += dx; y += dy; p.append((x*s[0]+o[0], y*s[1]+o[1]))
                        q += p if i >= 0 else p[::-1]
                    out.append([m.xy(*z) for z in q])
        _ct[(m.key, ids)] = out
    return _ct[(m.key, ids)]
def hilite(c, m, ids, a, z=1, col=(.93, .70, .30)):
    if a <= 0: return
    for p in country(m, ids): poly(c, p)
    sc(c, col, .34*a); c.fill_preserve(); sc(c, col, a); c.set_line_width(2.6/z); c.set_line_join(1); c.stroke()
def fir(c, x, y, h, col):
    sc(c, col); c.rectangle(x-h*.025, y-h*.1, h*.05, h*.14); c.fill()
    for j in range(4): poly(c, [(x-h*.19*(1-j*.2), y-h*(.05+j*.22)), (x, y-h*(.45+j*.19)), (x+h*.19*(1-j*.2), y-h*(.05+j*.22))]); c.fill()
def news(c, T, t0, x, y, w, h, head, sub, rot=0, date='AUGUST 1984', hl=None):
    """old newspaper cutting"""
    def d(c):
        text(c, 'S A M A C H A R', 0, -h/2+40, 20, INK, SERIF); c.rectangle(-w/2+24, -h/2+52, w-48, 2); sc(c, INK, .7); c.fill(); text(c, date, 0, -h/2+72, 14, INK, SERIF, bold=False); 
        for i, s in enumerate(head): text(c, s, 0, -h/2+122+i*46, 41, INK, SERIF)
        y0 = -h/2+122+len(head)*46; text(c, sub, 0, y0-6, 20, (.3, .25, .2), SERIF, it=True)
        for j in range(3):
            q = random.Random(j)
            for i in range(int((h/2-y0-30)/13)): rr(c, -w/2+28+j*(w-50)/3, y0+18+i*13, (w-50)/3-16-q.random()*24*(i % 4 == 3), 5, 2)
        sc(c, INK, .30); c.fill()
    paper(c, T, t0, x, y, w, h, rot, col=(.84, .80, .70), draw=d)
# ==================== Falcon Lake props
SKIN = 'd9a27e'
MOODS = dict(day=(('5f9fd0', 'e6ead2'), ('9ab08c', '6b8c58', '33562f'), '4d6b36'), dawn=(('46506f', 'f0b98a'), ('8a7a84', '5a5560', '242a33'), '2b3034'), dusk=(('d98f4e', 'f3cf94'), ('9a7a52', '5f5a3c', '2c3424'), '3a3d26'), night=(('050a17', '22365c'), ('1a2a48', '122038', '0a1424'), '0b1320'), cold=(('6d8296', 'cfd6d4'), ('8a9b98', '5d736b', '2c4038'), '3d5046'))
def forest(c, T, mood='day', off=0, gap=(430, 850), front=True, ground=580):
    sky, cols, gr = MOODS[mood]
    if mood == 'night': nightsky(c, T, (1010, 110))
    else: grad(c, [(0, sky[0]), (.68, sky[1]), (1, sky[1])])
    for l, (n, y, h, v) in enumerate(((26, ground-140, 190, .25), (20, ground-80, 270, .5), (14, ground, 400, 1))):
        if l == 2 and not front: break
        q = random.Random(l+3); sc(c, hx(cols[l]))
        for i in range(n):
            x = -40+i*1360/n+q.random()*40; hh = h*(.75+.5*q.random())
            if l == 2 and gap and gap[0] < x < gap[1]: continue
            x = (x-off*v+200) % 1700-200; fir(c, x, y+8, hh, hx(cols[l]))
        sc(c, hx(cols[l])); c.rectangle(-300, y-6, W+700, 400); c.fill()
    g = cairo.LinearGradient(0, ground, 0, H); g.add_color_stop_rgb(0, *hx(gr)[:3]); g.add_color_stop_rgb(1, *(v*.6 for v in hx(gr)[:3])); c.set_source(g); c.rectangle(-300, ground, W+700, 300); c.fill()
def rock(c, y=560, col='a59b92'):
    poly(c, [(-60, y+40), (90, y+4), (330, y-14), (640, y-6), (930, y-18), (1190, y+6), (1360, y+44), (1360, 800), (-60, 800)]); g = cairo.LinearGradient(0, y-10, 0, H); a = hx(col); g.add_color_stop_rgb(0, *(min(1, v*1.12) for v in a[:3])); g.add_color_stop_rgb(1, *(v*.55 for v in a[:3])); c.set_source(g); c.fill(); q = random.Random(6)
    for i in range(16): x, yy = q.random()*W, y+20+q.random()*140; c.move_to(x, yy); c.line_to(x+30+q.random()*70, yy+(q.random()-.5)*20)
    sc(c, (0, 0, 0), .16); c.set_line_width(2.5); c.stroke()
def cap(c, x, y, k, t, seed=0, face=1, burn=False, col='7b6a4a'):
    b = math.sin(t*2+seed)*1.3
    with at(c, x, y+b*k, k*face, 0, k):
        c.move_to(-29, -248); c.curve_to(-32, -284, 34, -284, 32, -248); c.close_path(); fs(c, hx(col)); rr(c, 20, -254, 34, 8, 4); fs(c, hx('5f5138'), 2.2)
        if burn: ell(c, 4, -266, 11, 7); sc(c, (.08, .05, .04)); c.fill()
def stefan(c, x, y, k, t, bare=False, hat=True, burn=False, **q):
    q.setdefault('robe', SKIN if bare else '5f7da3'); q.setdefault('legs', '4d4538'); person(c, x, y, k, t, skin=SKIN, **q)
    if hat: cap(c, x, y, k, t, q.get('seed', 0), q.get('face', 1), burn)
def shade(c, x, y, k, t=0, col='05080d', **q): person(c, x, y, k, t, sil=col, legs=col, **q)
def mountie(c, x, y, k, t, face=1, **q):
    person(c, x, y, k, t, robe='6b6547', legs='2a3350', skin='e2b795', face=face, **q); b = math.sin(t*2+q.get('seed', 0))*1.3
    with at(c, x, y+b*k, k*face, 0, k): c.move_to(-27, -252); c.curve_to(-26, -282, 32, -282, 30, -252); c.close_path(); fs(c, hx('2a3350')); c.rectangle(-28, -257, 59, 8); fs(c, hx('d9a441'), 1.6); rr(c, 12, -250, 32, 7, 3); fs(c, hx('15171c'), 1.6)
def airman(c, x, y, k, t, face=1, **q): person(c, x, y, k, t, robe='4d6a8c', legs='34495f', skin='e2b795', face=face, **q); cap(c, x, y, k, t, q.get('seed', 0), face, col='4d6a8c')
def doctor(c, x, y, k, t, face=1, **q): person(c, x, y, k, t, robe='e8eef0', legs='4a5560', skin='e2b795', face=face, **q)
def note(c, T, t0, lines, t1=1e9, y=26, lab='TATHYA'):
    """fact note: what the record says where the narration is loose"""
    a = r(T, t0, .35)*(1-r(T, t1, .3))
    if a <= 0: return
    font(c, SANS, 21, False); w = max(tw(c, s) for s in lines)+136; h = 22+27*len(lines); x = 34-40*(1-a); rr(c, x, y, w, h, 8); sc(c, (.04, .05, .07), .90*a); c.fill(); rr(c, x, y, 98, h, 8); sc(c, GOLD, a); c.fill(); text(c, lab, x+49, y+h/2+7, 19, INK, a=a)
    for i, s in enumerate(lines): text(c, s, x+114, y+31+i*27, 21, (1, 1, 1), bold=False, an='l', a=a)
def disc(c, x, y, k=1, heat=0, door=0, line=None, glow_=0, rot=0, lw=3):
    """the object, side view. line = colour -> drawn as a pencil sketch"""
    with at(c, x, y, k, rot):
        if glow_: glow(c, 0, 0, 330, (1, .3, .1), glow_)
        def dome(): c.new_sub_path(); c.move_to(-62, -34); c.curve_to(-56, -98, 56, -98, 62, -34); c.close_path()
        def body(): c.new_sub_path(); c.move_to(-190, 0); c.curve_to(-120, -34, -80, -38, 0, -38); c.curve_to(80, -38, 120, -34, 190, 0); c.curve_to(120, 30, 70, 44, 0, 44); c.curve_to(-70, 44, -120, 30, -190, 0); c.close_path()
        if line:
            for f in (dome, body): f(); sc(c, line); c.set_line_width(lw); c.stroke()
            for i in range(7): c.rectangle(-120+i*38, -18, 20, 7)
            c.stroke(); c.move_to(-188, 1); c.curve_to(-90, 14, 90, 14, 188, 1); c.stroke(); return
        a, b = lerp3((.84, .88, .92), (1, .50, .28), heat), lerp3((.42, .47, .53), (.72, .12, .05), heat)
        for f, y0, y1 in ((dome, -98, -30), (body, -38, 44)):
            f(); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); c.set_source(g); c.fill_preserve(); sc(c, INK); c.set_line_width(lw); c.stroke()
        c.move_to(-188, 1); c.curve_to(-90, 14, 90, 14, 188, 1); sc(c, INK, .6); c.stroke()
        for i in range(7): c.rectangle(-120+i*38, -18, 20, 7)
        sc(c, (.72, .42, 1)); c.fill()
        if door > 0: glow(c, 0, -62, 120*door, (.7, .4, 1), .8*door); c.rectangle(-17, -80, 34, 40*door); sc(c, (.88, .72, 1)); c.fill()
def grille(c, x, y, w, h, nx=9, ny=6, hot=0):
    rr(c, x-w/2, y-h/2, w, h, w*.03); g = cairo.LinearGradient(0, y-h/2, 0, y+h/2); g.add_color_stop_rgb(0, .66, .70, .74); g.add_color_stop_rgb(1, .40, .44, .48); c.set_source(g); c.fill_preserve(); sc(c, INK); c.set_line_width(4); c.stroke()
    for i in range(nx):
        for j in range(ny): px, py = x-w/2+w*(i+.5)/nx, y-h/2+h*(j+.5)/ny; q = w*.028; ell(c, px, py, q, q); sc(c, lerp3((.05, .05, .06), (1, .55, .15), hot)); c.fill()
IRR = [(-44, -62, 13, 10), (-12, -70, 9, 12), (28, -52, 15, 11), (52, -76, 8, 8), (-60, -22, 11, 14), (-20, -28, 17, 13), (14, -12, 10, 9), (46, -20, 14, 16), (-38, 18, 15, 10), (4, 26, 12, 14), (36, 22, 9, 8), (-8, 52, 11, 8)]
def torso(c, x, y, k, kind='irr', a=1, shirt=False, T=0):
    """chest and belly only; kind = irr (May 1967) | grid (January 1968) | None"""
    with at(c, x, y, k):
        def b(): c.new_sub_path(); c.move_to(-58, -200); c.curve_to(-120, -190, -150, -170, -156, -120); c.line_to(-112, -60); c.curve_to(-104, 20, -104, 60, -112, 130); c.line_to(112, 130); c.curve_to(104, 60, 104, 20, 112, -60); c.line_to(156, -120); c.curve_to(150, -170, 120, -190, 58, -200); c.close_path()
        b(); g = cairo.LinearGradient(-150, 0, 150, 0); q = hx('e9e4d6' if shirt else SKIN); g.add_color_stop_rgb(0, *(min(1, v*1.08) for v in q[:3])); g.add_color_stop_rgb(1, *(v*.74 for v in q[:3])); c.set_source(g); c.fill_preserve(); sc(c, INK); c.set_line_width(3); c.stroke()
        if shirt: c.move_to(-58, -200); c.curve_to(-40, -140, 40, -140, 58, -200); sc(c, INK); c.stroke()
        else: c.move_to(0, -150); c.line_to(0, -96); [(c.move_to(s*20, -128), c.curve_to(s*50, -108, s*78, -110, s*96, -128)) for s in (-1, 1)]; sc(c, INK, .22); c.set_line_width(3); c.stroke(); ell(c, 0, 88, 4, 6); sc(c, INK, .4); c.fill()
        if kind == 'irr':
            for i, (px, py, rx, ry) in enumerate(IRR): u = clamp(a*len(IRR)-i); glow(c, px, py, 26, (.8, .2, .12), .30*u); ell(c, px, py, rx*u, ry*u, i); sc(c, (.62, .20, .14), .8*u); c.fill()
        elif kind == 'grid':
            for i in range(6):
                for j in range(5): u = clamp(a*30-(i+j*6)); ell(c, -62+i*25, -64+j*27, 7.5*u, 7.5*u); sc(c, (.55, .16, .12) if not shirt else (.25, .13, .06), .85*u); c.fill()
def beer(c, x, y, k, fill=1, T=0):
    with at(c, x, y, k):
        ell(c, 52, -62, 24, 30); sc(c, (.8, .86, .9), .55); c.set_line_width(9); c.stroke(); rr(c, -42, -128, 88, 128, 8); sc(c, (.9, .95, 1), .22); c.fill_preserve(); sc(c, (.9, .95, 1), .75); c.set_line_width(3); c.stroke(); h = 100*fill; c.rectangle(-36, -6-h, 76, h); g = cairo.LinearGradient(0, -108, 0, 0); g.add_color_stop_rgb(0, .98, .74, .25); g.add_color_stop_rgb(1, .78, .45, .08); c.set_source(g); c.fill()
        if fill > .1: [(ell(c, -26+i*13, -10-h, 12, 10), sc(c, (1, .98, .92)), c.fill()) for i in range(6)]; q = random.Random(2); [(ell(c, -28+q.random()*60, -8-((T*.35+q.random()) % 1)*h*.9, 2.2, 2.2), sc(c, (1, 1, 1), .6), c.fill()) for i in range(10)]
def geiger(c, x, y, k, v, T, on=True):
    with at(c, x, y, k):
        rr(c, -120+6, -90+9, 240, 180, 14); sc(c, (0, 0, 0), .35); c.fill(); rr(c, -120, -90, 240, 180, 14); fs(c, hx('5f7a52'), 3); rr(c, -92, -66, 184, 100, 8); fs(c, hx('efe8d0'), 3); 
        for i in range(9): an = math.pi*(1.15+.7*i/8); c.move_to(math.cos(an)*76, 34+math.sin(an)*84); c.line_to(math.cos(an)*66, 34+math.sin(an)*74)
        sc(c, INK); c.set_line_width(2.4); c.stroke(); c.arc(0, 34, 70, math.pi*1.7, math.pi*1.85); sc(c, RED); c.set_line_width(7); c.stroke(); an = math.pi*(1.16+.68*clamp(v+(.03*math.sin(T*31)+.02*math.sin(T*47))*(v > .05))); c.move_to(0, 32); c.line_to(math.cos(an)*68, 34+math.sin(an)*76); sc(c, RED); c.set_line_width(4); c.stroke(); text(c, 'RADIATION', 0, 22, 14, INK); [(ell(c, s*60, 62, 11, 11), fs(c, hx('2a2f2a'), 2)) for s in (-1, 1)]
def rad(c, x, y, q, col=(.98, .80, .15), a=1):
    ell(c, x, y, q, q); sc(c, col, a); c.fill_preserve(); sc(c, INK, a); c.set_line_width(q*.07); c.stroke()
    for i in range(3): an = -math.pi/2+math.pi/3+i*2*math.pi/3; c.move_to(x, y); c.arc(x, y, q*.78, an-math.pi/6, an+math.pi/6); c.close_path(); sc(c, INK, a); c.fill()
    ell(c, x, y, q*.24, q*.24); sc(c, col, a); c.fill(); ell(c, x, y, q*.15, q*.15); sc(c, INK, a); c.fill()
def car(c, x, y, k, T=0, lights=True, flip=False):
    """1960s patrol car, side view, moving left->right"""
    with at(c, x, y, k):
        ell(c, 0, 4, 190, 11); sc(c, (0, 0, 0), .35); c.fill(); poly(c, [(-86, -74), (-56, -122), (48, -122), (88, -74)]); fs(c, hx('dfe6ea'), 3); poly(c, [(-72, -76), (-48, -113), (-6, -113), (-6, -76)]); fs(c, hx('46586a'), 2); poly(c, [(4, -76), (4, -113), (42, -113), (72, -76)]); fs(c, hx('46586a'), 2); rr(c, -182, -78, 366, 54, 14); fs(c, hx('26375a'), 3); poly(c, [(-60, -78), (62, -78), (62, -25), (-60, -25)]); fs(c, hx('e9edf0'), 2.4); c.save(); c.scale(-1 if flip else 1, 1); text(c, 'POLICE', 0, -42, 27, hx('26375a')); c.restore(); rr(c, -194, -40, 388, 13, 6); fs(c, hx('b9c2c9'), 2); ell(c, 180, -58, 8, 10); fs(c, hx('fff3c4'), 2)
        if lights: b = math.sin(T*9) > 0; rr(c, -14, -140, 28, 18, 7); fs(c, (1, .2, .15) if b else (.55, .1, .1), 2); glow(c, 0, -132, 110, (1, .2, .15), .5 if b else .1)
        for wx in (-112, 112): ell(c, wx, -22, 31, 31); fs(c, hx('16181c'), 2); ell(c, wx, -22, 14, 14); fs(c, hx('c4ccd2'), 2); an = T*9; c.move_to(wx, -22); c.line_to(wx+13*math.cos(an), -22+13*math.sin(an)); sc(c, INK); c.stroke()
def heli(c, x, y, k, T):
    with at(c, x, y, k, .06+.02*math.sin(T*1.3)):
        ell(c, -20, -4, 74, 40); fs(c, hx('c9a23a'), 3); c.move_to(20, -20); c.curve_to(56, -20, 58, 16, 24, 24); c.close_path(); fs(c, hx('8fc4de'), 2.4); poly(c, [(-86, -14), (-210, -26), (-214, -14), (-84, 10)]); fs(c, hx('c9a23a'), 3); poly(c, [(-206, -52), (-226, -56), (-218, -14), (-200, -16)]); fs(c, hx('a3352c'), 2.4); c.rectangle(-24, -58, 8, 18); fs(c, hx('3b3f46'), 2); w = 170*abs(math.cos(T*23))+14; ell(c, -20, -60, w, 4); sc(c, (.1, .1, .12), .65); c.fill(); ell(c, -213, -34, 5, 24*abs(math.sin(T*29))+4); c.fill(); [(c.move_to(px, 34), c.line_to(px+5, 52)) for px in (-46, 14)]; c.move_to(-72, 52); c.line_to(48, 52); sc(c, INK); c.set_line_width(4); c.stroke(); text(c, 'RCAF', -34, 6, 18, INK)
def folder(c, T, t0, x, y, k=1, label='CASE FILE', rot=-.02, open_=0, sub=None):
    q = pop(T, t0)
    if q <= 0: return
    with at(c, x, y, k*q, rot): rr(c, -260+8, -170+12, 520, 350, 10); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -250, -196, 190, 60, 10); fs(c, hx('b98f4f'), 3); rr(c, -260, -166, 520, 346, 10); fs(c, hx('cfa562'), 3); rr(c, -170, -96, 340, 116 if sub else 84, 5); fs(c, hx('f0e8d2'), 2.4); text(c, label, 0, -44, 34, INK, SERIF); sub and text(c, sub, 0, -6, 20, (.35, .3, .27), bold=False)
def quote(c, T, t0, lines, x=640, y=250, size=56, col=(1, 1, 1), who=None, step=.35, a1=1):
    for i, s in enumerate(lines):
        t = t0[i] if isinstance(t0, (list, tuple)) else t0+i*step
        text(c, s, x, y+i*size*1.25, size, col, SERIF, a=r(T, t, .35)*a1, shadow=3)
    if who: text(c, who, x, y+len(lines)*size*1.25+8, 24, COLD, bold=False, a=r(T, (t0[0] if isinstance(t0, (list, tuple)) else t0)+.3)*a1)
def bubble(c, T, t0, x, y, s, size=36, tail=1, t1=1e9, sub=None):
    k = pop(T, t0)*(1-r(T, t1, .2))
    if k <= 0.01: return
    with at(c, x, y, k): font(c, SANS, size); w = tw(c, s)+56; h = size*1.9+(24 if sub else 0); poly(c, [(tail*w*.18, h/2-6), (tail*w*.34, h/2-6), (tail*w*.40, h/2+34)]); sc(c, (.97, .96, .92)); c.fill(); rr(c, -w/2, -h/2, w, h, 20); sc(c, (.97, .96, .92)); c.fill(); text(c, s, 0, size*.34-(12 if sub else 0), size, INK); sub and text(c, sub, 0, h/2-14, 18, (.4, .36, .32), bold=False)
def lab(c, T, cold=1):
    grad(c, [(0, '131d28'), (.72, '24384a'), (1, '131c26')]); [(c.rectangle(60+i*300, 34, 230, 12), sc(c, (.85, .95, 1), .55), c.fill(), glow(c, 175+i*300, 40, 200, (.7, .88, 1), .12)) for i in range(4)]
    for i in range(6): rr(c, 90+i*200, 130, 110, 120, 4); sc(c, (.35, .48, .6), .22); c.fill()
    c.rectangle(0, 500, W, 230); g = cairo.LinearGradient(0, 500, 0, H); g.add_color_stop_rgb(0, .30, .38, .45); g.add_color_stop_rgb(1, .10, .14, .19); c.set_source(g); c.fill(); c.rectangle(0, 498, W, 5); sc(c, (.7, .82, .9), .6); c.fill()
def headsil(c, x, y, k, col=(.20, .32, .46)):
    with at(c, x, y, k): c.move_to(-70, 150); c.curve_to(-60, 90, -96, 60, -100, -10); c.curve_to(-104, -110, 90, -130, 96, -20); c.curve_to(98, 0, 118, 26, 122, 38); c.curve_to(118, 48, 104, 48, 104, 54); c.curve_to(106, 90, 96, 104, 56, 98); c.curve_to(48, 110, 50, 130, 56, 150); c.close_path(); sc(c, col); c.fill()
