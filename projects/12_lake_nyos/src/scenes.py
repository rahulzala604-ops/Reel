"""One function per scene: fn(c, T, t, k)  T = film time, t = scene time, k = 0..1 through the scene."""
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
NY, MO_, WU = (10.30, 6.44), (10.59, 5.58), (10.07, 6.38)
AF = Map(-22, 58, 5); CM = Map(6.2, 15.8, 6.1)
# ==================== COLD OPEN
def village_night(c, T, t, k):
    cam(c, 1.02+.07*k, 640, 400); village(c, T, 1, smoke_=True); c.identity_matrix(); c.scale(1.5, 1.5); vig(c, .7); typed(c, T, .9, 70, 80, '21 AUGUST 1986', 34); typed(c, T, cue(0, 'saadhe'), 70, 134, 'RAAT 9:30', 26); dim(c, 1-ez(t/2.2))
def where(c, T, t, k):
    a = ez((t-.2)/2.6); m = AF if a < .55 else CM; c.save()
    if m is AF: z = 1+4.2*ez(a/.55); x, y = AF.xy(*NY); AF.cam(c, z, lerp(640, x, ez(a/.4)), lerp(360, y, ez(a/.4))); AF.draw(c); hilite(c, AF, ('120',), r(T, 5.3, .7), z)
    else: z = 1+.9*ez((a-.55)/.45)+.1*k; x, y = CM.xy(*NY); CM.cam(c, z, x+60, y); CM.draw(c); hilite(c, CM, ('120',), 1, z); CM.city(c, T, cue(1, 'nyos')-.3, *NY, 'NYOS', z, sub='chhota sa gaon')
    c.restore(); vig(c, .6); big(c, T, cue(1, 'paschim'), 'PASCHIM AFRICA', 120, 44, CREAM, cue(1, 'pahaadon')); big(c, T, cue(1, 'pahaadon')+.3, 'CAMEROON', 120, 56, GOLD)
def inside(c, T, lamp=1, cold=0):
    """inside a hut"""
    a = lerp3((.42, .27, .17), (.12, .16, .23), cold); grad(c, [(0, '1c120d' if cold < .5 else '0b111b'), (1, '1c120d' if cold < .5 else '0b111b')]); g = cairo.RadialGradient(640, 330, 60, 640, 330, 760); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *(v*.28 for v in a)); c.set_source(g); c.rectangle(0, 0, W, 520); c.fill()
    for i in range(9):
        for j in range(16): c.rectangle(j*84+(i % 2)*42-30, i*58, 80, 54)
    sc(c, (0, 0, 0), .10); c.set_line_width(3); c.stroke(); g = cairo.LinearGradient(0, 520, 0, H); g.add_color_stop_rgb(0, *(v*.62 for v in a)); g.add_color_stop_rgb(1, *(v*.2 for v in a)); c.set_source(g); c.rectangle(0, 520, W, 200); c.fill()
def lamp(c, x, y, k, T, on=1):
    with at(c, x, y, k):
        glow(c, 0, -34, 330, WARM, .50*on*(1+.05*math.sin(T*9))); rr(c, -17, -14, 34, 16, 4); fs(c, hx('5b5148'), 2.2); poly(c, [(-13, -14), (-17, -46), (-9, -62), (9, -62), (17, -46), (13, -14)]); sc(c, (1, .85, .55), .18+.35*on); c.fill_preserve(); sc(c, (.8, .8, .8), .7); c.set_line_width(2); c.stroke()
        if on > .05: h = 24*on*(1+.12*math.sin(T*11)); c.move_to(-6, -18); c.curve_to(-9, -18-h*.6, 0, -18-h*.7, 0, -20-h); c.curve_to(3, -18-h*.6, 9, -18-h*.5, 6, -18); sc(c, (1, .86, .42)); c.fill()
        rr(c, -8, -70, 16, 9, 3); fs(c, hx('5b5148'), 2)
def huts(c, T, t, k):
    b, d = cue(3)-.15, cue(4)-.12
    if T < b:
        cam(c, 1.04+.05*k*3, 640, 380); inside(c, T); person2(c, 380, 585, 1.25, T, robe='a24d33', veil='d99a3d', arm=(.8, .5)); person2(c, 560, 592, 1.0, T, robe='3f6d5a', legs='5a4a38', child=True, seed=2, arm=(.6, .7)); person2(c, 905, 585, 1.32, T, robe='3c4f7d', legs='3a352f', face=-1, seed=4, arm=(.7, .5)); ell(c, 690, 590, 74, 16); fs(c, hx('5a3520'), 2.5); ell(c, 690, 584, 50, 9); sc(c, hx('e8cf8e')); c.fill(); lamp(c, 760, 560, 1.1, T)
    elif T < d:
        u = T-b; g0 = cue(3, 'gadgadahat'); sh = 5*r(T, g0, .5)*(1-r(T, d-1.4, 1)); c.save(); cam(c, 1.08+.03*u, 640+math.sin(T*47)*sh, 380+math.cos(T*53)*sh); lakeview(c, T)
        for i in range(5):
            v = (T-g0-i*.55)
            if 0 < v < 2.6: ell(c, 640, 520, 60+v*230, (60+v*230)*.19); sc(c, (.8, .9, 1), .55*(1-v/2.6)); c.set_line_width(3); c.stroke()
        c.restore(); vig(c, .7); t1 = cue(3, 'pandrahbees'); n = int(clamp((T-t1)/1.5)*20)
        if T > t1: big(c, T, t1, f'{n} SECOND', 190, 76, CREAM)
    else:
        op = r(T, cue(4, 'darwaza'), .9)*(1-r(T, cue(4, 'wapas')+.6, .8)); inside(c, T, 1, .35); x0, y0, w, h = 500, 110, 280, 460; c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.save(); c.translate(x0-420, 60); c.scale(.9, .9); nightsky(c, T, None); ridge(c, 360, '101d31', 8, 44, trees=50); ridge(c, 520, '0b1422', 12, 14); c.restore(); c.restore()
        pw = r(T, cue(4, 'jhaankte')-.7, .7)*(1-r(T, cue(4, 'wapas')-.1, .8)); person2(c, lerp(900, 630, pw), 580, 1.5, T, sil='07090d', legs='07090d')
        c.rectangle(x0-14, y0-14, w+28, h+14); sc(c, hx('2c1b11')); c.set_line_width(20); c.stroke(); dw = w*(1-.86*op)
        poly(c, [(x0, y0), (x0+dw, y0+14*op), (x0+dw, y0+h+16*op), (x0, y0+h)]); fs(c, hx('4d301d'), 3); [(c.move_to(x0+dw*i/5, y0+3*op*i), c.line_to(x0+dw*i/5, y0+h+3*op*i)) for i in range(1, 5)]; sc(c, (0, 0, 0), .4); c.set_line_width(3); c.stroke(); glow(c, 200, 420, 380, WARM, .28); vig(c, .7)
        if T > cue(4, 'andhera'): big(c, T, cue(4, 'andhera'), 'KUCH NAHI DIKHTA', 90, 46, COLD, cue(4, 'wapas'))
def morning(c, T, t, k):
    b, d, e, f = [cue(i)-.12 for i in (6, 7, 8, 9)]
    if T < b: cam(c, 1.02+.025*t, 640, 400); village(c, T, 0, False, 1, fogf=1500, fa=.62, fh=100); c.identity_matrix(); c.scale(1.5, 1.5); vig(c, .45); typed(c, T, cue(5)+.3, 70, 80, '22 AUGUST 1986 - SUBAH', 28); big(c, T, cue(5, 'koi'), 'KOI UTHTA NAHI', 210, 72, (1, 1, 1))
    elif T < d:
        grad(c, [(0, '05070b'), (1, '101824')]); q = r(T, b+.1, 1.5); n = int(1746*q)
        for i in range(1746): x, y = 58+(i % 97)*12.1, 86+(i//97)*27; 
        c.new_path(); m = int(1746*q)
        for i in range(m): x, y = 62+(i % 97)*12.05, 78+(i//97)*27; c.new_sub_path(); c.arc(x, y, 2.6, 0, 6.3); c.rectangle(x-2.4, y+3.6, 4.8, 9)
        sc(c, COLD, .42); c.fill(); glow(c, 640, 330, 420, (.02, .03, .05), .95); big(c, T, b, f'{n:,}', 370, 190, (1, 1, 1), f=SERIF); big(c, T, b+.5, 'LOG', 450, 48, RED)
    elif T < e:
        ts = [cue(7)-.1, cue(7, 'rasoi'), cue(7, 'raaston')]; i = sum(T >= x for x in ts)-1; inside(c, T, 0, 1) if i < 2 else None
        if i == 0: cam(c, 1.1, 660, 400); hand(c, 800, 560, 1.35, .04); lying(c, 640, 520, 1.9, '6d3f3a'); glow(c, 1050, 160, 420, (.6, .75, 1), .22)
        elif i == 1: rr(c, 180, 430, 900, 24, 5); fs(c, hx('4a3a30'), 2.5); ell(c, 640, 548, 80, 46, .5); fs(c, hx('33363c'), 3); ell(c, 712, 584, 26, 44, .5); fs(c, hx('15171b'), 3); [(ell(c, 800+j*26, 590+(j % 3)*9, 9, 5), sc(c, hx('b8a77a')), c.fill()) for j in range(9)]; lamp(c, 330, 430, 1.3, T, 0); glow(c, 1050, 160, 420, (.6, .75, 1), .2)
        else: grad(c, [(0, '8d9fb2'), (.5, 'cfcabf'), (1, 'a9a492')]); ridge(c, 330, '7f8f92', 3, 50); poly(c, [(560, 400), (700, 400), (1080, 740), (180, 740)]); g = cairo.LinearGradient(0, 400, 0, 740); g.add_color_stop_rgb(0, .55, .50, .42); g.add_color_stop_rgb(1, .40, .33, .26); c.set_source(g); c.fill(); hut(c, 270, 500, .9, 0, False); hut(c, 1040, 510, 1.0, 0, False); [(ell(c, 640+j*40, 545+j*9, 21, 9, .3+j*.9), fs(c, hx('5a2f22'), 2.5)) for j in (0, 1)]; gfog(c, T, 620, 130, 1500, a=.55)
        vig(c, .6); big(c, T, ts[i], ('BISTARON PAR', 'RASOI ME', 'RAASTON PAR')[i], 150, 60, (1, 1, 1))
    elif T < f:
        board(c, 2); person(c, 330, 575, 1.95, 0, sil='2d3a4a', legs='2d3a4a'); y = 330-150+((T-e)*150) % 420; c.rectangle(210, y, 240, 3); sc(c, COLD, .8); c.fill(); glow(c, 330, y, 120, COLD, .16)
        for i, (w_, s) in enumerate((('kharonch', 'KHARONCH'), ('nishaan', 'NISHAAN'), ('sangharsh', 'SANGHARSH'))):
            t0 = cue(8, w_); 
            if T > t0: text(c, s, 600, 230+i*105, 46, CREAM, an='l', a=r(T, t0, .3)); text(c, '0', 1100, 236+i*105, 72, RED, SERIF, a=r(T, t0+.2, .2)); c.rectangle(600, 254+i*105, 530*r(T, t0, .5), 2); sc(c, (1, 1, 1), .3); c.fill()
    else:
        grad(c, [(0, '8fa3b8'), (.5, 'd0c8b8'), (1, 'a7a492')]); ridge(c, 300, '8b9a9c', 3, 60, T*4); ridge(c, 440, '6d7f70', 12, 20, T*8); q = random.Random(4)
        for i in range(17): x, y = 80+(i*173) % 1200, 455+(i % 5)*34; cow(c, x-T*2 % 40, y, .55+.13*(i % 5), '2f3432', True, True)
        gfog(c, T, 640, 150, 1500, a=.6); vig(c, .5); big(c, T, cue(9), 'HAZARON JAANWAR', 170, 64, (1, 1, 1))
def flies(c, T, t, k):
    grad(c, [(0, '0a0e15'), (1, '1b2634')]); glow(c, 640, 300, 500, (.35, .48, .66), .35); c.rectangle(0, 510, W, 220); sc(c, (.07, .09, .12)); c.fill(); d = cue(10, 'kyunki'); q = random.Random(3)
    for i in range(7):
        x0, fall = 160+i*160, d+.25+i*.17; u = clamp((T-fall)/.7)
        x, y = x0+math.sin(T*2.6+i*2)*60*(1-u), 250+math.sin(T*3.3+i)*70+i % 3*20; y = lerp(y, 520+(i % 3)*18, u*u); fly(c, x, y, 1.5+.5*(i % 3 == 1), T, u >= 1, .3*math.sin(T*4+i)*(1-u))
    vig(c, .7); big(c, T, cue(10, 'makkhiyan'), 'EK BHI MAKKHI NAHI', 150, 60, (1, 1, 1), d-.1); big(c, T, cue(10, 'makkhiyan', 1), 'MAKKHIYAN BHI MAR CHUKI THI', 150, 58, RED)
def bombcard(c, T, t, k):
    b = cue(12)-.15; board(c, 1)
    if T < b:
        def d(c): 
            for i in range(10): rr(c, -300, -90+i*25, 600-(i*97 % 160), 9, 3)
            sc(c, INK, .28); c.fill()
        paper(c, T, 0, 640, 330, 760, 470, -.02, title='PATRAKAAR KI REPORT, 1986', draw=d); a = cue(11, 'yeh'); u = r(T, a, .4)
        with at(c, 640, 360, 1, -.02): rr(c, -330, -66, 660, 132, 6); sc(c, (.97, .85, .45), .95*u); c.fill(); text(c, '“…neutron bomb girne', 0, -10, 42, INK, SERIF, a=u); text(c, 'ke baad jaisa…”', 0, 42, 42, INK, SERIF, a=u)
    else:
        def bm(c): ell(c, 0, -30, 30, 62); fs(c, hx('6b7686'), 3); poly(c, [(-12, -88), (-36, -118), (36, -118), (12, -88)]); fs(c, hx('4a5362'), 3)
        def vo(c): glow(c, 0, -90, 90, (1, .45, .1), .7); poly(c, [(-105, 26), (-26, -78), (26, -78), (105, 26)]); fs(c, hx('5d4a40'), 3); poly(c, [(-26, -78), (26, -78), (12, -38), (-4, -10), (-10, -44)]); sc(c, (1, .5, .15)); c.fill(); [(ell(c, math.sin(T+i)*14, -100-i*13, 14+i*4, 11+i*2), sc(c, (.6, .6, .62), .6), c.fill()) for i in range(3)]
        def ha(c): ell(c, 0, -40, 62, 62); sc(c, RED); c.set_line_width(7); c.stroke(); [(c.move_to(*p), c.line_to(*q)) for p, q in (((-84, -40), (-30, -40)), ((30, -40), (84, -40)), ((0, -124), (0, -70)), ((0, -10), (0, 44)))]; c.stroke(); ell(c, 0, -40, 8, 8); c.fill()
        for i, (w_, s, f, n) in enumerate((('bomb', 'BOMB', bm, 0), ('jwalamukhi', 'JWALAMUKHI', vo, 0), ('hamla', 'HAMLA', ha, 0))): t0 = cue(12, w_)-.2; card(c, T, t0, 270+i*370, 310, 320, 330, s, draw=f); cross(c, T, t0+.75, 270+i*370, 290, 100)
def d3_night(c, T, t, k):
    dim(c, .16); big(c, T, cue(13, 'ek')-.05, 'EK JHEEL NE', 250, 110, (1, 1, 1), cue(13, 'bina')-.1); big(c, T, cue(13, 'bina'), 'BINA CHHUYE', 250, 96, COLD, cue(13, 'bina', 1)-.1); big(c, T, cue(13, 'bina', 1), 'BINA AWAAZ KIYE', 250, 96, COLD)
KV = [(29.22, -1.68), (29.30, -1.80), (29.36, -1.98), (29.33, -2.12), (29.30, -2.30), (29.17, -2.40), (29.02, -2.46), (28.93, -2.52), (28.85, -2.50), (28.88, -2.36), (28.82, -2.24), (28.86, -2.08), (28.93, -1.92), (29.00, -1.76), (29.05, -1.62), (29.13, -1.60)]
IJ = [(29.02, -1.98), (29.08, -2.06), (29.09, -2.20), (29.04, -2.30), (28.99, -2.18), (28.98, -2.05)]
def smooth(c, p):
    n = len(p); m = lambda a, b: ((a[0]+b[0])/2, (a[1]+b[1])/2); s = m(p[-1], p[0]); c.new_sub_path(); c.move_to(*s)
    for i in range(n): a = p[i]; b = m(a, p[(i+1) % n]); x, y = c.get_current_point(); c.curve_to(x+(a[0]-x)*2/3, y+(a[1]-y)*2/3, b[0]+(a[0]-b[0])*2/3, b[1]+(a[1]-b[1])*2/3, *b)
    c.close_path()
def kivu(c, x, y, s, col=('1f5f9e', '0b2748'), rot=0, glowa=.3):
    q = lambda L: [(x+(a-29.09)*s, y-(b+2.06)*s) for a, b in L]
    if glowa: glow(c, x, y, s*.62, (.3, .6, 1), glowa)
    smooth(c, q(KV)); g = cairo.LinearGradient(0, y-s*.45, 0, y+s*.45); g.add_color_stop_rgb(0, *hx(col[0])[:3]); g.add_color_stop_rgb(1, *hx(col[1])[:3]); c.set_source(g); c.fill_preserve(); sc(c, (.75, .88, 1), .8); c.set_line_width(2.4); c.stroke(); smooth(c, q(IJ)); sc(c, (.16, .22, .20)); c.fill()
def two_lakes(c, T, t, k):
    board(c, 0); a = cue(14, 'dharti'); b = cue(14, 'isse'); d = cue(14, 'jiske'); e = cue(15)-.1; big(c, T, cue(14, 'chalis')-.1, '40 SAAL BAAD', 330, 120, CREAM, a-.1, f=SERIF)
    if T > a:
        u = r(T, a, .8); c.push_group(); kivu(c, 760, 310, 560); c.pop_group_to_source(); c.paint_with_alpha(u); q = pop(T, a+.2)
        if q > 0: text(c, '?', 760, 370, 170*q, (1, 1, 1), SERIF, a=.9*(1-r(T, b, .4)))
        g = pop(T, b)
        if g > 0: 
            ell(c, 300, 330, 8*g, 6*g); sc(c, (.35, .7, 1)); c.fill(); circle(c, T, b+.2, 300, 330, 34, 28); text(c, 'Lake Nyos', 300, 395, 26, CREAM, SERIF, a=g); tag(c, T, cue(14, 'do'), 760, 300, '2,000 GUNA BADI')
        if T > d:
            for i in range(40): q = pop(T, d+i*.035); an = i/40*6.28; 
            for i in range(44):
                an = i/44*6.283; q = pop(T, d+i*.03); x, y = 760+300*math.cos(an)*.72, 310+250*math.sin(an)
                if q > 0: ell(c, x, y-7*q, 5*q, 5*q); sc(c, WARM); c.fill(); rr(c, x-6*q, y, 12*q, 14*q, 5*q); c.fill()
            tag(c, T, cue(14, 'bees'), 760, 120, '20 LAKH LOG', 'kinaaron par rehte hain', .02)
        if T > e: q = r(T, e, .4); c.push_group(); meter(c, 1150, 500, 360, .30+.32*ez((T-e)/2), 'GAS'); c.pop_group_to_source(); c.paint_with_alpha(q)
def question(c, T, t, k):
    b, d = cue(17)-.1, cue(17, 'chetaavni')
    if T < b:
        c.save(); cam(c, 1.1+.02*t, 640, 340); lakeview(c, T); c.restore(); dim(c, .45); big(c, T, cue(16), 'WOH JHEEL KAUN SI HAI?', 270, 66, (1, 1, 1)); big(c, T, cue(16, 'us'), 'US RAAT HUA KYA THA?', 380, 66, COLD)
    else:
        board(c, 1); u = r(T, cue(17, 'do'), .5); paper(c, T, b, 640, 320, 430, 520, -.05, 15, 'REPORT', (.88, .84, .75)); q = r(T, d, .3)
        if q: tag(c, T, d, 640, 190, 'CHETAAVNI', '2 saal pehle: August 1984', .03)
        stamp(c, T, cue(17, 'kisi'), 650, 400, 'KISI NE NAHI SUNA', -.13, 50)
def title(c, T, t, k):
    c.save(); cam(c, 1.02+.05*k, 640, 380); lakeview(c, T, 'dusk'); c.restore(); dim(c, .38); vig(c, .5); a = ez((t-.2)/.6); text(c, 'B A N D   D A R W A Z A', 640, 190, 24, GOLD, a=a); 
    with at(c, 640, 330, .96+.05*k): text(c, 'LAKE NYOS', 0, 0, 142, (1, 1, 1), SERIF, a=a, shadow=5)
    c.rectangle(640-250*a, 364, 500*a, 4); sc(c, RED); c.fill(); text(c, 'Bina chhuye. Bina awaaz.', 640, 418, 34, CREAM, SERIF, it=True, a=ez((t-.8)/.6))
# ==================== CHAPTER 1
def d3_day(c, T, t, k): tag(c, T, cue(19, 'lake')-.1, 640, 120, 'LAKE NYOS', 'uttar-paschim Cameroon'); chapter(c, T, T-t+.02, 1, 'Swarg jaisi jheel', 1.9)
def crater(c, T, t, k):
    b = cue(20, 'yeh', 1)-.1
    if T < b: real(c, T, T-t-.2, 'landsat', 'NASA Landsat 8, 2014', z=(1.05, 1.35)); return
    grad(c, [(0, '6fa9cf'), (.7, 'dfe6da'), (1, 'dfe6da')]); ridge(c, 470, '8fa694', 5, 40); ho = r(T, cue(20, 'uske')-.3, .8); f = r(T, cue(20, 'bhara')-.2, 1.1)
    poly(c, [(-120, 740), (120, 575), (430, 230), (500, 205), (780, 205), (850, 230), (1160, 575), (1400, 740), (1400, 800), (-120, 800)]); g = cairo.LinearGradient(120, 0, 1160, 0); g.add_color_stop_rgb(0, .47, .40, .31); g.add_color_stop_rgb(1, .27, .23, .21); c.set_source(g); c.fill_preserve(); sc(c, INK); c.set_line_width(3); c.stroke(); [(c.move_to(430-i*42, 260+i*50), c.line_to(400-i*40, 330+i*44)) for i in range(6)]; [(c.move_to(850+i*42, 260+i*50), c.line_to(880+i*40, 330+i*44)) for i in range(6)]; sc(c, INK, .3); c.stroke()
    def bw(): c.new_sub_path(); c.move_to(500, 203); c.curve_to(530, 470, 750, 470, 780, 203); c.close_path()
    if ho > 0:
        c.save(); c.rectangle(0, 200, W, 290*ho); c.clip(); bw(); sc(c, (.13, .11, .11)); c.fill(); bw(); c.clip(); yy = 440-190*f; g = cairo.LinearGradient(0, 240, 0, 440); g.add_color_stop_rgb(0, .15, .52, .82); g.add_color_stop_rgb(1, .03, .14, .32); c.set_source(g); c.rectangle(0, yy+3*math.sin(T*2), W, 300); c.fill(); c.restore()
    tag(c, T, cue(20, 'jwalamukhi'), 330, 110, 'PURANA JWALAMUKHI'); tag(c, T, cue(20, 'crater'), 900, 120, 'CRATER', 'munh me bhara paani', .02)
def young(c, T, t, k):
    board(c, 2); x0, x1 = 130, 1150; u = r(T, cue(21), 1.5); c.rectangle(x0, 330, (x1-x0)*u, 16); g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgb(0, .75, .32, .12); g.add_color_stop_rgb(.5, .25, .45, .55); g.add_color_stop_rgb(1, .35, .62, .35); c.set_source(g); c.fill(); text(c, 'DHARTI: 4.5 ARAB SAAL', x0, 300, 30, CREAM, an='l', a=u)
    for i in range(10): c.rectangle(x0+i*(x1-x0)/9, 346, 2, 14*u)
    sc(c, CREAM); c.fill(); a = cue(21, 'sirf'); arrow(c, T, a, (1090, 190), (x1-2, 318), RED, 6); tag(c, T, a+.2, 960, 160, 'KUCH SAU SAAL', 'Nyos ka crater (vaigyanikon ka anumaan)'); b = cue(21, 'abhi')
    if T > b: q = pop(T, b); text(c, '“abhi kal ki bani hui”', 640, 480, 50*max(q, .01), GOLD, SERIF, it=True)
def depth(c, T, t, k):
    section(c, T, sky='day', y0=150, d=350); u = r(T, T-t+.1, 1.2); c.move_to(640, 152); c.line_to(640, 152+346*u); sc(c, (1, 1, 1)); c.set_line_width(4); c.stroke(); [(c.move_to(628, 152+i*346/4), c.line_to(652, 152+i*346/4)) for i in range(5) if i/4 <= u]; c.stroke(); text(c, f'{int(208*u)} METER', 672, 345, 64, (1, 1, 1), an='l', shadow=3); text(c, '= kareeb 3 Qutub Minar', 675, 385, 25, CREAM, an='l', a=r(T, T-t+.9), shadow=2)
def bluewater(c, T, t, k): real(c, T, T-t-.2, 'canoe1992', 'Lake Nyos, 1992  ·  Bill Evans / USGS', crop=(0, .08, .97, .94), z=(1, 1.05)); 
VL = dict(NYOS=(430, 330), KAM=(545, 455), CHA=(745, 235), SUBUM=(915, 420))
def valley(c, T, night=0):
    """hand-drawn relief map of the lake and the four villages"""
    a = lerp3((.36, .45, .26), (.10, .16, .20), night); grad(c, [(0, '000000'), (1, '000000')]); sc(c, a); c.paint(); q = random.Random(11)
    for i in range(64):
        x, y, s = q.random()*W, q.random()*H, 60+q.random()*130; g = cairo.RadialGradient(x-s*.3, y-s*.3, 2, x, y, s); g.add_color_stop_rgba(0, *(min(1, v*1.5) for v in a), .55); g.add_color_stop_rgba(.7, *(v*.62 for v in a), .28); g.add_color_stop_rgba(1, *a, 0); c.set_source(g); c.arc(x, y, s, 0, 6.3); c.fill()
    for p in VALLEY: c.move_to(*p[0]); [c.curve_to(*a_, *b_, *d_) for a_, b_, d_ in [p[1:4]]]; sc(c, tuple(min(1, v*1.35) for v in a), .55); c.set_line_width(46); c.set_line_cap(1); c.stroke_preserve(); sc(c, (.25, .5, .7), .7); c.set_line_width(4); c.stroke()
    smooth(c, [(250, 190), (300, 176), (330, 215), (326, 270), (300, 306), (256, 290), (236, 240)]); sc(c, lerp3((.12, .45, .78), (.10, .25, .50), night)); c.fill_preserve(); sc(c, (.85, .95, 1)); c.set_line_width(2.5); c.stroke(); text(c, 'Lake Nyos', 285, 160, 24, (1, 1, 1), SERIF, shadow=2)
VALLEY = [((315, 285), (380, 320), (420, 330), (470, 380)), ((470, 380), (560, 500), (640, 300), (745, 260)), ((470, 380), (600, 520), (760, 440), (930, 440)), ((930, 440), (1040, 440), (1090, 330), (1200, 300))]
def vhut(c, x, y, k, lit=1): poly(c, [(x-13*k, y), (x-13*k, y-14*k), (x+13*k, y-14*k), (x+13*k, y)]); fs(c, lerp3((.3, .3, .34), (.95, .72, .4), lit), 1.6); poly(c, [(x-19*k, y-12*k), (x, y-32*k), (x+19*k, y-12*k)]); fs(c, hx('6d5230'), 1.6)
def villages(c, T, t, k):
    cam(c, 1.02+.04*k, 600, 340); valley(c, T)
    for n, (x, y) in VL.items():
        t0 = cue(24, n.lower())-.05; q = pop(T, t0)
        if q > 0: [vhut(c, x+dx, y+dy, 1.15*q) for dx, dy in ((-24, 0), (4, -12), (28, 6))]; text(c, n, x, y+36, 28*q, (1, 1, 1), SERIF, shadow=2)
    c.identity_matrix(); c.scale(1.5, 1.5); vig(c, .45); text(c, 'Naksha andaaze se bana hai, paimaane par nahi', W-36, 46, 16, (1, 1, 1), bold=False, an='r', a=.75)
def dayvillage(c, T, t, k):
    b = cue(26)-.1; e = cue(25, 'bachche')-.1
    if T < e:
        cam(c, 1.03+.02*t, 640, 390); village(c, T, .3, False, smoke_=True); [(c.move_to(-20, 640+i*22), c.curve_to(400, 610+i*24, 800, 650+i*22, 1300, 620+i*26)) for i in range(4)]; sc(c, (.25, .3, .12), .6); c.set_line_width(5); c.stroke(); u = math.sin(T*3); person2(c, 470, 600, 1.0, T, robe='8a4a2c', legs='4a4438', arm=(1.0+.45*u, .5)); x, y = 470+60, 600-150-20*u; c.move_to(x, y); c.line_to(x+44, y+110+16*u); sc(c, hx('4a3019')); c.set_line_width(6); c.stroke(); cow(c, 860-t*8, 600, 1.05, '7a5636', t=T); cow(c, 1010-t*7, 588, .85, 'c9b79a', t=T+2); person2(c, 1130-t*8, 596, .9, T, robe='34567a', legs='4b4238', seed=3, face=-1)
    elif T < b:
        cam(c, 1.05, 640, 380); lakeview(c, T, 'day'); c.rectangle(-300, 545, W+600, 300); sc(c, hx('6f8f45')); c.fill()
        for i, (x, col) in enumerate(((430, 'b5482f'), (600, 'd79a35'), (790, '3b7a6a'))): person2(c, x+math.sin(T*2+i)*26, 590-abs(math.sin(T*5+i*1.3))*30, .74, T, robe=col, legs='5a4a38', child=True, seed=i, arm=(1.6+.8*math.sin(T*6+i), .3), arm2=(1.4, .4))
    else:
        cam(c, 1.02+.02*(T-b), 640, 360); lakeview(c, T, 'dusk'); c.rectangle(-300, 560, W+600, 300); sc(c, hx('1c1a22')); c.fill()
        for i in range(5): a = r(T, b+.1+i*.35, .4); x = 220+i*210; c.push_group(); person(c, x, 570, .7+.11*i, T, sil='14121a', seed=i, child=i == 0, legs='14121a' if i % 2 == 0 else None); c.pop_group_to_source(); c.paint_with_alpha(a)
        big(c, T, cue(26, 'hamesha'), 'HAMESHA SHAANT', 150, 56, (1, 1, 1))
def cutaway(c, T, t, k):
    a, b, d, e = cue(27, 'do'), cue(28)-.1, cue(29)-.1, cue(29, 'saal'); u = r(T, cue(27)+.3, 5); v = r(T, b, 1.6); co = r(T, d, 6)*.5
    c.save(); z = 1.75-.35*u-.4*v; cam(c, z, 640, lerp(lerp(190, 420, u), 390, v)); section(c, T, co2=co, magma=v, sky='day' if T < b else 'x', y0=150, d=350 if 1 else 0); c.restore(); vig(c, .5)
    if T < b: tag(c, T, a, 1020, 150, '200 METER NEECHE'); 
    tag(c, T, cue(28, 'magma')-.1, 300, 500, 'MAGMA', 'pighli hui chattaan'); tag(c, T, cue(28, 'carbon')-.1, 980, 420, 'CARBON DIOXIDE', 'CO2', .03)
    if T > e: y = int(clamp((T-e)/1.6)*60); big(c, T, e-.1, f'SAAL {y} … {y+1} … {y+2}', 110, 46, GOLD)
def layers(c, T, t, k):
    b, d = cue(31)-.1, cue(32)-.1; L = r(T, cue(30, 'paani'), 1.6)
    section(c, T, layers=L, co2=.5+.4*r(T, d, 6), sky='x', y0=130, d=385); vig(c, .4)
    t0 = cue(30, 'paani')
    if T < b+.2:
        for s, x in ((1, 440), (-1, 840)): arrow(c, T, t0+.4, (x, 220 if s > 0 else 390), (x, 390 if s > 0 else 220), (1, 1, 1), 9); 
        cross(c, T, cue(30, 'milta')+.1, 640, 305, 60)
    elif T < d:
        tag(c, T, cue(31), 640, 175, 'SATAH KA PAANI', None, 0, (.70, .88, 1)); tag(c, T, cue(31, 'gehrai'), 640, 462, 'GEHRAI KA PAANI', None, 0, (.76, .86, .62)); tag(c, T, cue(31, 'parten'), 1090, 310, 'PARTEN', 'saalon tak alag', .03)
    else:
        q = r(T, cue(32, 'bahar'), .5)
        for i in range(6): x = 430+i*84; u = (T*.5+i*.17) % 1; arrow(c, T, d, (x, 440-60*u), (x, 392-60*u), (.85, 1, .65), 6)
        c.rectangle(360, 318, 560*q, 9); sc(c, RED); c.fill(); tag(c, T, cue(32, 'nikal'), 640, 250, 'GAS BAAHAR NAHI NIKAL PAATI', None, 0); 
        if T > cue(32, 'jama'): big(c, T, cue(32, 'jama'), 'JAMA HOTI RAHI', 100, 48, GOLD)
def litre(c, T, t, k):
    board(c, 0); a, b = T-t+.15, cue(33, 'paanch')-.1; q = pop(T, a)
    if q > 0:
        with at(c, 330, 470, q): rr(c, -70, -250, 140, 250, 22); sc(c, (.12, .42, .70), .9); c.fill_preserve(); sc(c, (.85, .95, 1)); c.set_line_width(4); c.stroke(); rr(c, -40, -290, 80, 40, 8); fs(c, hx('d8dee6'), 3); text(c, '1 L', 0, -105, 62)
        text(c, 'PAANI', 330, 520, 32, CREAM, a=q)
    for i in range(5):
        q = pop(T, b+i*.16)
        if q > 0: x = 560+i*142; y = 330+math.sin(T*1.6+i)*8; glow(c, x, y, 110, (.7, .95, .5), .25); ell(c, x, y, 62*q, 70*q); sc(c, (.62, .82, .42), .55); c.fill_preserve(); sc(c, (.92, 1, .8)); c.set_line_width(3); c.stroke(); text(c, '1 L', x, y+14, 38*q)
    text(c, 'GAS (CO2)', 844, 470, 32, CREAM, a=r(T, b+.8))
    if T > cue(33, 'dabi'): text(c, 'Teh ke 1 litre paani me 5 litre tak gas', 844, 520, 24, GOLD, a=r(T, cue(33, 'dabi')))
def bottle(c, T, t, k):
    b, d, e = cue(35)-.1, cue(35, 'gaon')-.1, cue(35, 'use')-.05; board(c, 2)
    if T < b: glow(c, 640, 330, 380, (.5, .8, .6), .25); bottle_draw(c, 640, 560, 1.75+.04*t, T, press=.9); tag(c, T, cue(34, 'soda'), 960, 220, 'BAND SODA BOTTLE'); tag(c, T, cue(34, 'dabi'), 320, 330, 'DABI HUI GAS', None, .03)
    else:
        u = r(T, b, .8); sh = r(T, cue(35, 'jhatka')-.2, .4); c.save(); c.translate(260*u, 0); section(c, T, co2=.95, sky='night', y0=170, d=340); c.restore(); c.rectangle(0, 0, 400, H); sc(c, (.06, .08, .11), .94*u); c.fill(); bottle_draw(c, lerp(640, 200, u), 540, lerp(1.9, 1.5, u), T, press=1, shake=sh); text(c, '=', 372, 360, 90, CREAM, a=u)
        tag(c, T, cue(35, 'do'), 900, 330, '200 METER GEHRI'); 
        if T > d: q = pop(T, d); [vhut(c, 560+x, 137, 1.6*q, 1) for x in (-50, 0, 46)]; tag(c, T, d+.1, 560, 60, 'EK GAON', None, .02)
        if sh: [scrawl(c, T, e+.4+i*.12, [(900+math.cos(a)*70, 330+math.sin(a)*70+110), (900+math.cos(a+.15)*150, 440+math.sin(a)*120)], .3, 6) for i, a in enumerate((-2.6, -1.9, -1.2, -.5))]; big(c, T, cue(35, 'phod')-.1, 'EK CHHOTA JHATKA', 92, 50, RED, x=930)
def sleeping(c, T, t, k):
    b = cue(37)-.1; d = cue(37, 'do')-.1
    if T < b: cam(c, 1.05+.02*t, 640, 400); village(c, T, 1, smoke_=True)
    else:
        board(c, 1); u = ez((T-cue(37, 'ek'))/2.2); y = 1986 if T < d else 1985 if T < d+.45 else 1984; paper(c, T, b, 640, 310, 440, 400, -.03, col=(.93, .90, .82)); 
        with at(c, 640, 310, 1, -.03): c.rectangle(-220, -200, 440, 84); sc(c, RED); c.fill(); text(c, 'AUGUST', 0, -142, 46); text(c, str(y), 0, 90, 170, INK, SERIF)
        big(c, T, cue(37, 'chetaavni'), 'EK KHAAMOSH CHETAAVNI', 74, 40, GOLD, d-.1)
# ==================== CHAPTER 2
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
def monoun_map(c, T, t, k):
    z = 1.7+.5*ez(t/9); a, b = CM.xy(*NY), CM.xy(*MO_); m = ((a[0]+b[0])/2+40, (a[1]+b[1])/2); c.save(); CM.cam(c, z, *m); CM.draw(c); hilite(c, CM, ('120',), 1, z)
    pts = [CM.xy(9.17, 4.2), CM.xy(9.7, 5.0), CM.xy(*MO_), CM.xy(*NY), CM.xy(11.4, 7.2)]; u = r(T, cue(38, 'isi'), 1.4); scrawl(c, T, cue(38, 'isi'), pts, 1.4, 15/z, (.95, .42, .18, .5)); [glow(c, *p, 34/z*1.6, (1, .4, .1), .5*u) for p in pts]
    CM.city(c, T, cue(38, 'nyos'), *NY, 'LAKE NYOS', z); CM.city(c, T, cue(38, 'lake')-.1, *MO_, 'LAKE MONOUN', z, dx=16, dy=24); s0 = cue(38, 'sau')-.1; scrawl(c, T, s0, [a, b], .6, 5/z, (1, 1, 1)); c.restore(); vig(c, .5)
    big(c, T, cue(38)+.2, '15 AUGUST 1984', 90, 58, CREAM, t1=s0); big(c, T, s0, '~100 KM', 90, 64, (1, 1, 1)); 
    if T > cue(38, 'jwalamukhi') and T < cue(38, 'nyos')+1.4: tag(c, T, cue(38, 'jwalamukhi'), 260, 480, 'JWALAMUKHI PATTI')
    chapter(c, T, T-t+.02, 2, 'Do saal pehle ki chetaavni', 2.0)
def monoun_road(c, T, t, k):
    c.save(); cam(c, 1.02+.05*k, 640, 380); grad(c, [(0, '2a3448'), (.5, '7d8798'), (.62, 'b4ad9f'), (1, '8f8a80')]); ridge(c, 320, '56637a', 7, 50); ridge(c, 400, '3d4a55', 9, 30, trees=60); poly(c, [(590, 400), (690, 400), (1180, 760), (100, 760)]); g = cairo.LinearGradient(0, 400, 0, 740); g.add_color_stop_rgb(0, .42, .40, .38); g.add_color_stop_rgb(1, .24, .22, .22); c.set_source(g); c.fill(); [(c.move_to(640, 420+i*46), c.line_to(640, 440+i*50)) for i in range(6)]; sc(c, (.85, .82, .7), .5); c.set_line_width(5); c.stroke()
    with at(c, 430, 575, 1.1, -.22): [(ell(c, x, 0, 44, 15), sc(c, (.08, .08, .1)), c.set_line_width(6), c.stroke()) for x in (-62, 62)]; c.move_to(-62, 0); c.line_to(-10, -26); c.line_to(46, -22); c.line_to(62, 0); c.move_to(-10, -26); c.line_to(6, 2); c.line_to(46, -22); sc(c, hx('7a2e26')); c.set_line_width(6); c.stroke()
    [(ell(c, 800+j*42, 560+j*8, 22, 9, .4+j), fs(c, hx('5a2f22'), 2.5)) for j in (0, 1)]; gfog(c, T, 640, 190, 1500, a=.62); c.restore(); vig(c, .65); b = cue(39, 'saintees')-.1
    if T > b: big(c, T, b, '37', 260, 210, (1, 1, 1), f=SERIF); big(c, T, b+.3, 'LOG', 320, 44, RED)
    big(c, T, cue(39, 'koi'), 'KOI ZAKHM NAHI', 390, 44, CREAM); big(c, T, cue(39, 'koi', 1), 'KOI WAJAH NAHI', 450, 44, CREAM)
def ignored(c, T, t, k):
    c.save(); cam(c, 1.02+.05*k, 640, 340); board(c, 1); news(c, T, 0, 560, 320, 620, 540, ['Cameroon: jheel ke', 'paas 37 mautein'], 'Kaaran agyaat', -.04); c.restore(); tag(c, T, cue(40, 'gas'), 1010, 200, 'GAS HAMLA?', None, .05); tag(c, T, cue(40, 'kuch', 1), 1030, 330, 'KUCH AUR?', None, -.04); stamp(c, T, cue(40, 'dhyaan'), 560, 430, 'KISI NE DHYAAN NAHI DIYA', -.1, 40); text(c, 'Akhbaar ka panna prateekatmak hai', W-36, 46, 16, (1, 1, 1), bold=False, an='r', a=.7)
def sigurdsson(c, T, t, k):
    b = cue(42)-.15; w = cue(41, 'wahan')-.2
    if T < w:
        m = Map(-34, 46, 32); c.save(); m.cam(c, 1.03+.02*t, 640, 360); m.draw(c); hilite(c, m, ('352',), r(T, cue(41, 'iceland'), .4)); hilite(c, m, ('120',), 1); m.city(c, T, cue(41, 'iceland'), -19, 64.9, 'ICELAND'); m.city(c, T, T-t+.1, *MO_, 'LAKE MONOUN'); m.route(c, T, cue(41, 'visheshagya'), 1.5, [(-19, 64.9), MO_], bend=.15); c.restore(); vig(c, .5)
    elif T < b:
        c.save(); cam(c, 1.04+.02*(T-w), 640, 380); lakeview(c, T, 'dusk'); c.rectangle(-300, 560, W+600, 300); sc(c, hx('1c1a22')); c.fill(); person(c, 420, 590, 1.6, T, robe='7b6a4c', legs='43474f', skin='e2b795', arm=(.5, .7), talk=T > cue(41, 'unhone')); c.restore(); tag(c, T, w+.2, 860, 230, 'HARALDUR SIGURDSSON', 'jwalamukhi visheshagya, Iceland'); symb(c, T, w)
        big(c, T, cue(41, 'paagalpan'), '“paagalpan”', 370, 54, GOLD, x=860, f=SERIF)
    else: c.save(); cam(c, 1.1, 640, 360); lakeview(c, T); c.restore(); dim(c, .55); big(c, T, b, '“In logon ko', 270, 74, (1, 1, 1), f=SERIF); big(c, T, cue(42, 'jheel')-.1, 'jheel ne maara hai.”', 370, 86, RED, f=SERIF)
def sidecut(c, T, t, k):
    a, b = cue(43, 'ek'), cue(43, 'sadak'); u = r(T, a, 1); section(c, T, co2=.95*(1-.6*r(T, a, 3)), bub=u, sky='night', y0=250, d=290, top=(.10, .36, .62)); f = 640+560*r(T, a+.6, 2.6)
    for i in range(int(34*u)): q = random.Random(i); v = (T*.55+q.random()) % 1; x = 640+(q.random()-.5)*(120+300*v); y = 250-170*v*(1.3-v)*2.2*u; glow(c, x, y, 34+44*v, (.88, .94, 1), .32*(1-v))
    if T > a: gfog(c, T, 262, 105, f, 640-(f-640), a=.75)
    [person(c, x, 218, .42, T, sil='05080d', seed=i, legs='05080d') for i, x in enumerate((1090, 1130, 1185))]; c.rectangle(1020, 214, 300, 6); sc(c, (.5, .5, .52)); c.fill(); vig(c, .5); tag(c, T, cue(43, 'gas'), 640, 440, 'GAS EK SAATH BAAHAR', None, 0); tag(c, T, b, 1120, 330, 'SADAK', None, .03)
def drawer(c, op):
    board(c, 2)
    for i in range(3): rr(c, 260, -60+i*250, 760, 236, 8); sc(c, hx('46525c')); c.fill_preserve(); sc(c, (0, 0, 0), .5); c.set_line_width(4); c.stroke(); rr(c, 560, -60+i*250+60, 160, 46, 6); sc(c, hx('d9d2bd')); c.fill(); rr(c, 580, -60+i*250+142, 120, 20, 9); sc(c, hx('9aa5ae')); c.fill()
    text(c, 'A - M', 640, 34, 24, INK)
def filed(c, T, t, k):
    u = r(T, cue(44, 'filon')-.7, 1.4); drawer(c, 1); o = 150*(1-u); poly(c, [(260, 190), (1020, 190), (1060, 190+o), (220, 190+o)]); sc(c, (.03, .04, .05)); c.fill(); c.save(); c.rectangle(0, 0, W, 190+o); c.clip()
    paper(c, T, 0, 640, lerp(210, 420, u), 430, 420, -.03+.02*u, 14, 'SIGURDSSON REPORT, 1984', (.90, .86, .74)); c.restore(); rr(c, 220+40*u, 190+o, 840-80*u, 236+40*(1-u), 8); sc(c, hx('54616c')); c.fill_preserve(); sc(c, (0, 0, 0), .5); c.set_line_width(4); c.stroke(); rr(c, 540, 250+o, 200, 56, 6); sc(c, hx('d9d2bd')); c.fill(); text(c, 'MONOUN', 640, 288+o, 30, INK); rr(c, 570, 340+o, 140, 22, 10); sc(c, hx('9aa5ae')); c.fill(); vig(c, .6); big(c, T, cue(44, 'pehli'), 'APNI TARAH KI PEHLI GHATNA', 90, 44, (1, 1, 1), cue(44, 'sigurdsson'))
def filling(c, T, t, k): section(c, T, co2=.72+.28*k, sky='night', y0=170, d=340); meter(c, 1130, 500, 330, .74+.2*k, 'GAS'); vig(c, .4); big(c, T, cue(45, 'nyos', 1), 'NYOS BHARTI RAHI', 95, 54, (1, 1, 1)); tag(c, T, cue(45, 'do'), 190, 330, '+2 SAAL')
def calendar(c, T, t, k):
    board(c, 1); glow(c, 640, 300, 500, (.6, .3, .1), .2)
    with at(c, 640, 318, 1+.04*k, -.02): rr(c, -215+8, -235+12, 430, 480, 8); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -215, -235, 430, 480, 8); sc(c, (.94, .91, .83)); c.fill(); rr(c, -215, -235, 430, 96, 8); sc(c, RED); c.fill(); text(c, 'AUGUST 1986', 0, -170, 46); text(c, '21', 0, 130, 270, INK, SERIF); text(c, 'VEERVAAR (GURUVAAR)', 0, 200, 28, (.35, .3, .27), a=r(T, cue(46, 'veervaar'), .3))
def evening(c, T, t, k):
    b = cue(47, 'diye')-.1
    if T < b: c.save(); cam(c, 1.03+.03*k, 640, 400); village(c, T, .5, False, smoke_=True); person2(c, 480, 600, .95, T, robe='b0522f', veil='e0a53f', arm=(.7, .6)); [cow(c, 820+i*110-t*14, 596-i*5, .85, ('7a5636', 'c9b79a', '4d392c')[i], t=T+i) for i in range(3)]; c.restore(); vig(c, .4)
    else: c.save(); cam(c, 1.05, 640, 400); village(c, T, lambda i: r(T, b+.1+i*.16, .3), smoke_=True); c.restore(); vig(c, .6)
def rumble(c, T, t, k):
    g = cue(48, 'gadgadahat')-.1; b = cue(48, 'pandrahbees')-.1; d = cue(48, 'jaise')-.1; sh = 5*r(T, g, .4)
    c.save(); cam(c, 1.1+.04*k, 640+math.sin(T*47)*sh, 370+math.cos(T*53)*sh); lakeview(c, T); c.restore(); vig(c, .65)
    if T < g:
        with at(c, 640, 280, 1.0): ell(c, 0, 0, 170, 170); sc(c, (.05, .07, .11), .9); c.fill_preserve(); sc(c, CREAM); c.set_line_width(7); c.stroke(); [(c.move_to(math.sin(i*math.pi/6)*142, -math.cos(i*math.pi/6)*142), c.line_to(math.sin(i*math.pi/6)*158, -math.cos(i*math.pi/6)*158)) for i in range(12)]; c.stroke(); s = T % 60; [(c.move_to(0, 0), c.line_to(math.sin(a)*L, -math.cos(a)*L), sc(c, col), c.set_line_width(w), c.set_line_cap(1), c.stroke()) for a, L, w, col in ((math.radians(285), 82, 11, CREAM), (math.radians(180), 128, 7, CREAM), (int(s)*math.pi/30, 134, 3, RED))]; ell(c, 0, 0, 9, 9); sc(c, RED); c.fill()
        text(c, 'RAAT 9:30', 640, 510, 34, CREAM, shadow=2)
    else:
        rr(c, 140, 170, 1000, 270, 12); sc(c, (.03, .05, .08), .82); c.fill(); c.save(); c.rectangle(150, 170, 980*clamp((T-g)/3.4), 270); c.clip(); c.move_to(150, 305)
        for i in range(700): x = 150+i*1.4; e = ez((i-60)/120)*(1-ez((i-480)/160)); c.line_to(x, 305+e*105*math.sin(i*.9)*math.sin(i*.37+1)*(.6+.4*math.sin(i*2.3)))
        sc(c, RED); c.set_line_width(3); c.set_line_join(1); c.stroke(); c.restore(); text(c, 'GADGADAHAT', 170, 208, 24, COLD, an='l'); text(c, 'awaaz ka chitran', 1112, 208, 16, (1, 1, 1), bold=False, an='r', a=.7); big(c, T, b, '15-20 SECOND', 120, 70, (1, 1, 1))
def whitecloud(c, T, t, k):
    b = cue(49, 'jheel'); c.save(); cam(c, 1.04+.05*k, 640, 340); nightsky(c, T, (1040, 110)); u = r(T, b, 2.6)
    if u: 
        for i in range(46): q = random.Random(i); v = (T*.09+q.random()) % 1; glow(c, 640+(q.random()-.5)*(130+190*v), 400-270*v*u, 60+50*v, (.86, .92, 1), .24*u*(1-v*.8)*min(1, v*8))
    ridge(c, 380, '16263f', 3, 40); ridge(c, 440, '0f1a2c', 8, 30, trees=60); ridge(c, 560, '0a111d', 12, 12); [person(c, x, 600, q, T, sil='04070c', seed=i, legs=None if i == 1 else '04070c', arm=(.2, .1) if i else (2.1, .2)) for i, (x, q) in enumerate(((330, 1.0), (430, .92), (930, 1.05)))]; c.restore(); vig(c, .6); big(c, T, cue(49, 'safed'), 'SAFED BAADAL?', 110, 56, (1, 1, 1))
def d3_erupt(c, T, t, k):
    a, b, d = cue(51, 'kareeb')-.1, cue(51, 'pachchees')-.1, cue(52)-.1; big(c, T, cue(50, 'tasveer'), 'SABOOTON SE BANI TASVEER', 100, 46, CREAM, cue(51)-.2)
    if a < T < b+3.4: 
        u = r(T, a, .8); x = 880; c.move_to(x, 470); c.line_to(x, 470-340*u); c.move_to(x-12, 470); c.line_to(x+12, 470); c.move_to(x-12, 470-340*u); c.line_to(x+12, 470-340*u); sc(c, (1, 1, 1)); c.set_line_width(4); c.stroke(); text(c, '~100 METER', x+24, 250, 44, (1, 1, 1), an='l', a=u, shadow=3); text(c, 'paani aur jhaag ka khamba', x+24, 284, 20, COLD, bold=False, an='l', a=u, shadow=2)
    if b < T < d-.1: tag(c, T, b, 290, 420, '25 METER OONCHI LEHAR', 'ek kinaare par, kam se kam')
    big(c, T, cue(52)-.05, 'JHEEL ULAT CHUKI THI', 130, 64, (1, 1, 1)); big(c, T, cue(52, 'bottle')-.05, 'BOTTLE PHAT CHUKI THI', 210, 64, RED)
def valley_fog(c, T, t, k):
    b = cue(54)-.1; d = cue(54, 'use', 1)-.1
    if T < b:
        c.save(); cam(c, 1.03+.03*t/7, 640, 390); nightsky(c, T, (1040, 100)); ridge(c, 330, '16263f', 3, 60); poly(c, [(-60, 330), (200, 350), (420, 470), (720, 545), (1400, 560), (1400, 800), (-60, 800)]); sc(c, hx('0f1b2c')); c.fill(); [hut(c, x, y, q, 1) for x, y, q in ((830, 560, .6), (960, 566, .7), (1110, 566, .62))]; f = -100+920*ez((T-cue(53)+.3)/7)
        for i in range(64):
            q = random.Random(i); x = -60+i*17+math.sin(T*.5+i)*14; y = 338+max(0, x-180)*.5 if x < 420 else 458+(x-420)*.25 if x < 720 else 540; a = clamp((f-x)/160)*.30*(.6+.4*q.random())
            with at(c, x, y-6-q.random()*34, 1, 0, .42): glow(c, 0, 0, 95+60*q.random(), (.76, .85, .97), a)
        c.restore(); vig(c, .6); a = cue(53, 'pachaas')-.1
        if T > a: u = r(T, a, .5); c.move_to(300, 405); c.line_to(300, 405-100*u); c.move_to(288, 405); c.line_to(312, 405); c.move_to(288, 405-100*u); c.line_to(312, 405-100*u); sc(c, (1, 1, 1)); c.set_line_width(4); c.stroke(); text(c, '~50 METER MOTA', 322, 350, 34, (1, 1, 1), an='l', a=u, shadow=3)
        tag(c, T, cue(53, 'bhaari'), 900, 330, 'HAWA SE BHAARI', None, .03)
    else:
        c.save(); cam(c, 1.03+.02*(T-b), 640, 400); village(c, T, 1, fogf=-100+1100*ez((T-b)/6.5), fa=.5*(1-.55*r(T, d, 1.2)), fh=95); c.restore(); vig(c, .7)
        if T > d: q = r(T, d, .4); ell(c, 640, 190, 120, 62); sc(c, (1, 1, 1), .9*q); c.set_line_width(7); c.stroke(); ell(c, 640, 190, 38, 38); c.stroke(); scrawl(c, T, cue(54, 'nahi', 1)-.1, [(510, 260), (770, 120)], .25, 10); big(c, T, d+.2, 'ADRISHYA', 340, 60, COLD)
# ==================== CHAPTER 3
def co2card(c, T, t, k):
    board(c, 0); mol = lambda x, y, q: [(ell(c, x+dx*q, y, rr_*q, rr_*q), fs(c, hx(col), 3)) for dx, rr_, col in ((-62, 36, 'c8423a'), (62, 36, 'c8423a'), (0, 42, '3c444e'))]; mol(300, 250+6*math.sin(T*1.5), 1.35); text(c, 'CO2', 300, 400, 72, (1, 1, 1)); text(c, 'Carbon dioxide', 300, 440, 26, COLD, bold=False)
    for i, (w_, n, s, v) in enumerate((('rang', 0, 'RANG', 'nahi'), ('gandh', 0, 'GANDH', 'nahi'), ('hawa', 0, 'HAWA SE', 'BHAARI'))):
        t0 = cue(55, w_, n)-.1; q = r(T, t0, .3)
        if q: rr(c, 600, 150+i*125, 540, 100, 10); sc(c, (.1, .15, .2), .9*q); c.fill(); text(c, s, 630, 215+i*125, 44, CREAM, an='l', a=q); text(c, v, 1110, 215+i*125, 44, RED if i == 2 else COLD, an='r', a=q)
    chapter(c, T, T-t+.02, 3, 'Woh raat', 1.9)
def d3_flow(c, T, t, k): tag(c, T, cue(56, 'zameen')-.1, 330, 130, 'ZAMEEN SE CHIPKA HUA', None, -.02); tag(c, T, cue(56, 'bees')-.1, 930, 130, '20-50 KM/GHANTA', 'ghaatiyon ke raaste', .02)
def lampsout(c, T, t, k):
    b = cue(58)-.1; o = [T-t+1.6+i*1.15 for i in (0, 1, 2, 3, 4, 5)]; c.save(); cam(c, 1.03+.05*k, 640, 400); village(c, T, lambda i: 1-r(T, o[i], .7), fogf=-250+1500*ez(t/8), fa=.6, fh=110); c.restore(); vig(c, .7); dim(c, .4*r(T, cue(58, 'phir'), 2))
    big(c, T, cue(57, 'pata'), 'PATA HI NAHI CHALA', 130, 54, CREAM, b); big(c, T, cue(58, 'behoshi')-.1, 'GEHRI BEHOSHI', 130, 60, COLD, cue(58, 'phir')-.1); big(c, T, cue(58, 'phir'), 'PHIR KABHI NAHI UTHTA', 130, 60, (1, 1, 1))
def wave_(c, T, x, y, w, a=1):
    for i in range(60): h = 6+38*abs(math.sin(i*.7+T*5)*math.sin(i*.23+T*2.1)); c.rectangle(x+i*w/60, y-h/2, w/60*.55, h)
    sc(c, COLD, .8*a); c.fill()
def witness(c, T, t, k):
    b, d, e = cue(60)-.1, cue(61)-.1, cue(62)-.1; w = cue(61, 've')-.1; j = cue(62, 'jab')-.1
    if T < b: board(c, 0); glow(c, 420, 300, 420, (.4, .55, .8), .22); person(c, 420, 640, 2.0, T, sil='05080d', legs='05080d'); tag(c, T, cue(59, 'joseph'), 880, 220, 'JOSEPH NKWAIN', 'Subum gaon, zinda bache'); wave_(c, T, 700, 380, 360, r(T, cue(59, 'unki'), .4)); text(c, 'GAWAAHI RECORD PAR HAI', 880, 450, 26, CREAM, a=r(T, cue(59, 'gawaahi'), .4)); symb(c, T, b-7)
    elif T < d:   # waking up: seen through the eyes
        o = .85*ez((T-b-.5)/1.3)-.22*math.sin((T-b)*2.2)**2; inside(c, T, 0, .9); c.save(); cam(c, 1.12, 640+math.sin(T*.9)*22, 360+math.sin(T*1.3)*14); rr(c, 820, 130, 170, 170, 4); sc(c, (.10, .17, .30)); c.fill_preserve(); sc(c, hx('2c1b11')); c.set_line_width(12); c.stroke(); lying(c, 420, 540, 1.3, '5b6b45'); gfog(c, T, 640, 190, 1500, a=.45); c.restore(); h = 360*(1-clamp(o))
        for s in (0, 1): y = 0 if s == 0 else H; dy = h if s == 0 else -h; c.move_to(-10, y); c.line_to(W+10, y); c.line_to(W+10, y+dy*.8); c.curve_to(W*.7, y+dy*1.45, W*.3, y+dy*1.45, -10, y+dy*.8); c.close_path(); sc(c, (.01, .01, .02)); c.fill()
        vig(c, .8); big(c, T, cue(60, 'bol')-.1, 'BOL NAHI PAA RAHE THE', 150, 54, (1, 1, 1))
    elif T < e:
        fl = r(T, cue(61, 'gir')-.2, .9); c.save(); c.translate(640, 400); c.rotate(.9*fl); c.scale(1.12, 1.12); c.translate(-640, -400+120*fl); inside(c, T, 0, .9); c.save(); c.translate(0, 0); lying(c, 820, 520, 1.35, '8a4a5a'); c.restore(); u = r(T, w, 1.6); hand(c, lerp(120, 430, u), lerp(700, 560, u), 2.0, -1.2, '4b5a72'); gfog(c, T, 640, 170, 1500, a=.42); c.restore(); vig(c, .8); dim(c, .75*r(T, cue(61, 'pade')-.1, .6)); symb(c, T, d)
        if T < w: big(c, T, cue(61, 'beti'), 'PAAS ME BETI', 130, 50, CREAM, w-.2)
    else:
        inside(c, T, 0, .55); u = clamp((T-e)/4); x = lerp(300, 620, u); poly(c, [(150, 90), (290, 90), (x+300, 640), (x-60, 640)]); sc(c, (1, .93, .75), .20); c.fill(); rr(c, 140, 80, 160, 130, 4); sc(c, (1, .95, .8), .85); c.fill(); c.move_to(220, 80); c.line_to(220, 210); sc(c, hx('2c1b11')); c.set_line_width(8); c.stroke(); ell(c, 330, 590, 330, 62); fs(c, hx('3b4658'), 2.6); hand(c, 850, 575, 1.7, -1.5, '4b5a72', 170); vig(c, .7); big(c, T, cue(62, 'subah')-.1, 'SUBAH 9 BAJE', 130, 56, CREAM, j); 
        if T > j: dim(c, .5*r(T, j, .8)); lying(c, 900, 440, 1.0, '8a4a5a') if 0 else None; big(c, T, cue(62, 'beti')-.05, 'BETI NAHI RAHI', 300, 62, (1, 1, 1), f=SERIF)
def closed_doors(c, T, n=4):
    grad(c, [(0, '8494a6'), (.55, 'b9b6ad'), (1, '8f8b7f')]); ridge(c, 300, '7a8790', 3, 40)
    for i in range(n): hut(c, 170+i*310, 520+(i % 2)*30, 1.35, 0, False)
    gfog(c, T, 650, 120, 1500, a=.45)
def padosi(c, T, t, k): c.save(); cam(c, 1.05, 560+160*k, 380); closed_doors(c, T, 5); c.restore(); vig(c, .7); big(c, T, cue(63, 'sab'), 'SAB', 160, 90, (1, 1, 1), f=SERIF)
def motorcycle(c, T, t, k):
    b = cue(64, 'poore')-.1
    grad(c, [(0, '8fa3b8'), (.5, 'd3c9b6'), (1, '8a8674')]); o = t*150; ridge(c, 300, '8b9a9c', 3, 60, o*.15); ridge(c, 400, '6f8278', 8, 40, o*.35, trees=0)
    for i in range(12): x = (i*230-o*.8) % 2400-300; (hut(c, x, 505, .62, 0, False) if i % 3 else cow(c, x, 512, .7, '2f3432', True, True))
    c.rectangle(0, 520, W, 220); sc(c, hx('6b5f50')); c.fill(); [(c.rectangle((i*150-o*2.2) % 1500-120, 600, 70, 5)) for i in range(10)]; sc(c, (1, 1, 1), .16); c.fill(); gfog(c, T, 600, 90, 1500, a=.35, sp=-60)
    y = 576+math.sin(T*17)*1.6
    with at(c, 520, y, 1.25):
        for x in (-58, 62): ell(c, x, -24, 27, 27); sc(c, (.07, .07, .09)); c.set_line_width(9); c.stroke(); [(c.move_to(x, -24), c.line_to(x+math.cos(T*14+a)*23, -24+math.sin(T*14+a)*23)) for a in (0, 1.57, 3.14, 4.71)]; sc(c, (.5, .5, .5)); c.set_line_width(2); c.stroke()
        poly(c, [(-50, -48), (-8, -56), (26, -66), (44, -54), (20, -30), (-20, -28)]); fs(c, hx('8a2f28'), 2.6); c.move_to(62, -24); c.line_to(40, -82); c.line_to(24, -88); sc(c, (.2, .2, .22)); c.set_line_width(6); c.stroke(); rr(c, -54, -62, 56, 12, 6); fs(c, hx('1f1f24'), 2)
        q = hx('1a2230'); c.move_to(-22, -62); c.line_to(16, -52); c.line_to(8, -22); sc(c, q); c.set_line_width(16); c.set_line_cap(1); c.set_line_join(1); c.stroke(); c.move_to(-20, -66); c.line_to(-4, -116); c.set_line_width(28); c.stroke(); c.move_to(-4, -112); c.line_to(18, -86); c.line_to(30, -90); c.set_line_width(11); c.stroke(); ell(c, 4, -142, 17, 19); sc(c, q); c.fill()
    vig(c, .5); symb(c, T, T-t)
    if T < b: tag(c, T, cue(64, 'wum')-.1, 960, 170, 'WUM SHAHAR KI TARAF', None, .02)
    else: big(c, T, b, 'POORE RAASTE…', 140, 50, CREAM, cue(64, 'unhe')-.1); big(c, T, cue(64, 'unhe'), 'EK BHI ZINDA CHEEZ NAHI', 140, 62, (1, 1, 1))
def flyquote(c, T, t, k):
    board(c, 2); glow(c, 270, 330, 360, (.4, .55, .8), .22); person(c, 270, 660, 1.9, T, sil='05080d', legs='05080d', seed=3); tag(c, T, cue(65, 'ephraim'), 270, 520, 'EPHRAIM CHE', 'zinda bache'); symb(c, T, T-t); a = cue(65, 'us')-.1; text(c, 'Smithsonian Magazine ko, saalon baad', 850, 130, 22, COLD, bold=False, a=r(T, cue(65, 'magazine'), .4))
    big(c, T, a, '“Us din laashon par', 240, 48, (1, 1, 1), x=850, f=SERIF); big(c, T, cue(65, 'makkhiyan')-.1, 'makkhiyan nahi thi…', 305, 48, (1, 1, 1), x=850, f=SERIF); big(c, T, cue(65, 'makkhiyan', 1)-.1, 'makkhiyan bhi mar', 385, 48, GOLD, x=850, f=SERIF); big(c, T, cue(65, 'mar')-.05, 'chuki thi.”', 450, 48, GOLD, x=850, f=SERIF); d = cue(65, 'mar'); u = clamp((T-d)/.7); fly(c, 540, lerp(90, 556, u*u), 1.6, T, u >= 1)
def count(c, T, t, k):
    board(c, 0); L = [(cue(66, 'ek')-.1, 1746, 'INSAAN', '1,746'), (cue(66, 'saadhe')-.1, 3500, 'JAANWAR', '3,500'), (cue(67)-.05, 845, 'LOG ASPATAAL PAHUNCHE', '~845'), (cue(67, 'chaar')-.1, 4000, 'LOG GHAR CHHOD GAYE', '~4,000')]
    for i, (t0, n, s, f) in enumerate(L):
        x, y = 340+(i % 2)*600, 170+(i//2)*225; q = pop(T, t0)
        if q > 0: u = r(T, t0, 1.1); card(c, T, t0, x, y, 560, 200, None, (.10, .13, .17)); text(c, f if u >= 1 else f'{int(n*u):,}', x, y+26, 92, RED if i == 0 else (1, 1, 1), SERIF); text(c, s, x, y+72, 26, CREAM)
    a = cue(66, 'ek', 1)
    if T > a and T < cue(67)-.1: big(c, T, a, 'EK HI RAAT ME', 440, 64, GOLD)
def empty4(c, T, t, k):
    c.save(); cam(c, 1.05+.03*k, 640, 340); valley(c, T, .75)
    for n, (x, y) in VL.items(): t0 = cue(68, n.lower())-.05; u = r(T, t0, .5); [vhut(c, x+dx, y+dy, 1.15, 1-u) for dx, dy in ((-24, 0), (4, -12), (28, 6))]; text(c, n, x, y+36, 28, lerp3((1, .8, .4), (.6, .63, .66), u), SERIF, shadow=2)
    c.restore(); vig(c, .65); big(c, T, cue(68, 'khaali')-.1, 'KHAALI', 115, 76, (1, 1, 1))
def suspects(c, T, t, k):
    board(c, 1); u = r(T, cue(69, 'hamla')-1.1, .9); c.save(); cam(c, lerp(1.22+.02*t, 1, u), 640-0*u, 335); news(c, T, T-t+.05, lerp(640, 300, u), 310, 430, 440, ['Ek raat me', '1,746 mautein'], 'Duniya hairaan', -.05, 'AUGUST 1986'); c.restore()
    L = [(cue(69, 'hamla')-.1, 'HAMLA?', 160), (cue(69, 'rasaayanik')-.1, 'RASAAYANIK HATHIYAR?', 290), (cue(69, 'ya')-.1, 'JWALAMUKHI?', 420)]
    for i, (t0, s, y) in enumerate(L): string(c, T, t0, (500, 250+i*30), (720, y), .3); tag(c, T, t0+.2, 910, y, s, None, (-.02, .02, -.01)[i])
    vig(c, .4)
def coldred(c, T, t, k):
    b = cue(70, 'uska')-.1; d = cue(71)-.15; a = cue(70, 'thanda')-.2
    if T < b:
        c.save(); cam(c, 1.04+.01*t, 640, 360); lakeview(c, T, 'day'); c.restore(); dim(c, .18); u = r(T, cue(70, 'pehla'), 1.6); y = 170
        with at(c, 640, 310, 1.15): rr(c, -24, -190, 48, 300, 24); sc(c, (.95, .97, 1), .95); c.fill_preserve(); sc(c, INK); c.set_line_width(4); c.stroke(); ell(c, 0, 118, 44, 44); fs(c, (.95, .97, 1), 4); ell(c, 0, 118, 33, 33); sc(c, (.25, .55, .9)); c.fill(); h = lerp(200, 70, u); c.rectangle(-9, 118-h, 18, h); c.fill(); [(c.move_to(24, -160+i*30), c.line_to(42, -160+i*30)) for i in range(8)]; sc(c, INK); c.set_line_width(3); c.stroke()
        tag(c, T, a, 940, 260, 'PAANI THANDA THA', 'jwalamukhi hota to garam hota')
    elif T < d: section(c, T, sky='day', red=r(T, b, 1.2), y0=170, d=340); vig(c, .4); big(c, T, b+.2, 'RANG BADAL CHUKA THA', 95, 52, INK)
    else: real(c, T, d, 'lakeview', 'Lake Nyos, 1986  ·  Jack Lockwood / USGS', z=(1.02, 1.09)); big(c, T, cue(71, 'laal')-.1, 'LAAL', 175, 120, (1, .35, .25))
def d3_red(c, T, t, k): tag(c, T, cue(72, 'gehrai'), 300, 130, 'GEHRAI KA NAMOONA', None, -.02); symb(c, T, .1); big(c, T, cue(72, 'kisi')-.1, '…?', 220, 120, (1, 1, 1), x=1010)
# ==================== CHAPTER 4
def teams(c, T, t, k):
    m = Map(-105, 45, 32); c.save(); m.cam(c, 1.05+.01*t, 620, 350); m.draw(c); hilite(c, m, ('120',), 1)
    for w_, lo, la, n, dx, dy, an in (('america', -77, 39, 'USGS, AMERICA', -14, -14, 'l'), ('france', 2.4, 48.8, 'FRANCE', 16, 4, 'l'), ('sigurdsson', -19, 64.9, 'ICELAND', 14, 4, 'l')): m.route(c, T, cue(73, w_), 1.1, [(lo, la), NY], bend=-.15 if lo < -50 else .1); m.city(c, T, cue(73, w_)-.1, lo, la, n, 1, dx, dy, an)
    m.city(c, T, T-t+.2, *NY, 'NYOS', 1, 16, 8); c.restore(); vig(c, .55); tag(c, T, cue(73, 'george'), 330, 470, 'GEORGE KLING', 'yuva vaigyanik'); tag(c, T, cue(73, 'monoun'), 1010, 170, 'SIGURDSSON', 'jo Monoun dekh chuke the', .03); chapter(c, T, T-t+.02, 4, 'Jab jheel ne gawaahi di', 2.0)
def lab(c, T):
    grad(c, [(0, '16222e'), (.6, '2b3f50'), (1, '0f1820')]); [(rr(c, 60+i*250, 60, 200, 14, 3), sc(c, (.85, .95, 1), .5), c.fill()) for i in range(5)]; glow(c, 640, 60, 700, (.6, .8, 1), .25)
    for i in range(6): x = 120+i*210; rr(c, x, 210, 60, 100, 8); sc(c, (.6, .8, .9), .12); c.fill_preserve(); sc(c, (.8, .92, 1), .28); c.set_line_width(2); c.stroke()
    c.rectangle(0, 310, W, 8); sc(c, (.6, .7, .78), .35); c.fill(); c.rectangle(0, 540, W, 200); sc(c, hx('1b2832')); c.fill(); c.rectangle(0, 536, W, 8); sc(c, hx('6d8494')); c.fill()
def fizz(c, T, t, k):
    b = cue(75)-.1; p = cue(74, 'phat')-.25
    if T < b:
        c.save(); sh = 6*r(T, p, .1)*(1-r(T, p+.8, .7)); cam(c, 1.03+.02*t/4, 640+math.sin(T*50)*sh, 380+math.cos(T*47)*sh); lab(c, T); f = r(T, p, .25); bottle_draw(c, 330, 540, 1.45, T, press=.5+.5*r(T, p-3, 3), fizz=f, cap=T < p, col=(.62, .50, .40)); person(c, 1060, 640, 1.5, T, robe='dfe6ea', legs='34404c', skin='e2b795', face=-1, arm=(.6, .9), talk=T < p)
        if T > p and T < p+.7: ell(c, 330+200*(T-p), 160-500*(T-p)+500*(T-p)**2, 24, 12, T*9); fs(c, hx('c23a34'), 2.5)
        c.restore(); vig(c, .5); symb(c, T, T-t); a = cue(74, 'jab')-.1; big(c, T, a, '“Namoone gas se', 200, 46, (1, 1, 1), x=690, f=SERIF); big(c, T, p, 'PHAT PADE”', 275, 72, RED, x=690, f=SERIF); text(c, 'George Kling, BBC ko', 690, 130, 22, COLD, bold=False, a=r(T, cue(74, 'bbc'), .3))
    else: board(c, 0); bottle_draw(c, 400, 520, 1.45, T, press=1); text(c, '=', 640, 350, 110, CREAM); c.save(); rr(c, 760, 150, 400, 330, 14); c.clip(); c.translate(960-640*.55, 90); c.scale(.55, .55); section(c, T, co2=.95, sky='night', y0=170, d=420); c.restore(); rr(c, 760, 150, 400, 330, 14); sc(c, CREAM, .7); c.set_line_width(3); c.stroke(); vig(c, .4)
def rust(c, T, t, k):
    b = cue(76, 'kyunki')-.1; d = cue(76, 'hawa')-.1; e = cue(76, 'zang')-.1
    if T < b: real(c, T, T-t-.2, 'lake1986', 'Lake Nyos, 1986  ·  Jack Lockwood / USGS', z=(1.02, 1.09)); big(c, T, cue(76, 'laal'), 'LAAL KYUN?', 150, 70, (1, 1, 1)); return
    section(c, T, sky='day', y0=230, d=310, red=r(T, e, .9)); u = r(T, b+.3, 1.8)
    for i in range(26): q = random.Random(i); x = 640+(q.random()-.5)*(230+260*u); y = lerp(500-q.random()*70, 262+q.random()*60, u)+math.sin(T*2+i)*4; ell(c, x, y, 13, 13); fs(c, lerp3((.55, .60, .66), (.80, .33, .13), r(T, e, .6)), 2); text(c, 'Fe', x, y+5, 13, (1, 1, 1))
    if T > d-.2:
        for i in range(12): v = ((T-d)*.8+i/12) % 1; x = 380+i*48; ell(c, x, 90+130*v, 11, 11); sc(c, (.95, .98, 1), .9*(1-v)); c.fill(); text(c, 'O2', x, 95+130*v, 11, (.2, .3, .4), a=1-v)
    vig(c, .4); tag(c, T, cue(76, 'loha')-.1, 190, 420, 'LOHA', 'gehrai ke paani me ghula'); tag(c, T, d, 1080, 120, 'HAWA', None, .03); tag(c, T, e, 1090, 420, 'ZANG', 'laal-bhoora rang', -.03)
def journal(c, T, t0, name, ti, yr, col, rot=-.03, x=400, y=320):
    def d(c):
        c.rectangle(-220, -280, 440, 92); sc(c, col); c.fill(); text(c, name, 0, -220, 38, (1, 1, 1), SERIF); [text(c, s, 0, -140+i*34, 25, INK, SERIF) for i, s in enumerate(ti)]; text(c, yr, 0, -140+len(ti)*34, 18, (.35, .3, .25), SERIF, it=True)
        for i in range(15): q = random.Random(i); rr(c, -190, 0+i*17, 380-q.random()*60*(i % 4 == 3), 6, 2)
        sc(c, INK, .3); c.fill()
    paper(c, T, t0, x, y, 440, 560, rot, col=(.95, .94, .90), draw=d)
def bmj(c, T, t, k):
    board(c, 0); journal(c, T, T-t+.1, 'BMJ', ['Lake Nyos disaster,', 'Cameroon, 1986'], 'Baxter et al., 1989', hx('2a5d8f'), x=lerp(640, 400, r(T, cue(77, 'dam')-1.0, .8))); L = [(cue(77, 'dam')-.1, 'MAUT KA KAARAN', 'DAM GHUTNA', RED), (cue(78, 'kisi')-.1, 'CHEMICAL SE JALNA', 'NAHI', COLD), (cue(78, 'dabaav')-.1, 'NISHAAN', 'DABAAV KE GHAAV', CREAM), (cue(78, 'zeher')-.1, 'ZEHER KA SABOOT', 'NAHI MILA', COLD)]
    for i, (t0, a, b, col) in enumerate(L):
        q = r(T, t0, .3); y = 120+i*118
        if q: rr(c, 690, y-14, 510*q, 100, 10); sc(c, (.08, .12, .17), .92); c.fill(); c.rectangle(690, y-14, 7, 100); sc(c, RED); c.fill(); text(c, a, 720, y+18, 21, GREY, an='l', a=q); text(c, b, 720, y+64, 38, col, an='l', a=q)
def smell(c, T, t, k):
    b = cue(80)-.1; e = cue(80, 'vaigyanikon')-.15; g = cue(80, 'dimaag')-.1
    if T < b:
        c.save(); cam(c, 1.03+.02*k, 640, 360); board(c, 2); glow(c, 330, 280, 360, (.8, .7, .2), .12); person(c, 330, 640, 1.9, T, sil='05080d', legs='05080d'); c.restore(); symb(c, T, T-t)
        for i in range(26): q = random.Random(i); v = (T*.12+q.random()) % 1; glow(c, 420+260*(1-v), 260+math.sin(v*9+i)*50, 26, (.85, .80, .25), .28*math.sin(v*3.1)*r(T, cue(79, 'baarood'), 1))
        tag(c, T, cue(79, 'baarood')-.1, 850, 180, 'BAAROOD KI GANDH'); tag(c, T, cue(79, 'sade')-.1, 890, 290, 'SADE ANDON KI GANDH', None, .02); tag(c, T, cue(79, 'sulphur')-.1, 860, 420, 'SULPHUR WALI GAS?', 'shak', -.02, (.98, .86, .45))
    elif T < e:
        lab(c, T)
        for i, (x, s, ok, w_) in enumerate(((420, 'CO2', 1, 'co2'), (860, 'SULPHUR GAS', 0, 'alawa'))):
            t0 = cue(80, w_)-.1; bottle_draw(c, x, 520, 1.05, T, press=.7 if ok else 0, col=(.50, .72, .55) if ok else (.45, .52, .60)); tag(c, T, t0, x, 130, s, None, 0)
            if ok: scrawl(c, T, t0+.4, [(x+70, 330), (x+100, 370), (x+165, 270)], .35, 14, (.35, .85, .45))
            else: cross(c, T, t0+.4, x+120, 320, 44)
        vig(c, .45)
    else:
        board(c, 0); c.push_group(); person(c, 640, 1330, 4.6, T, sil='2c4460'); c.pop_group_to_source(); c.paint(); 
        for i in range(9): a = i*.7+T*.6; glow(c, 640+math.cos(a)*62, 10+math.sin(a*1.3)*34+0, 60, (.6, .8, 1), .0)
        q = r(T, g, .5); c.save(); c.translate(640, 215); c.scale(1.35, 1.35); [(ell(c, x, y, rx, ry), sc(c, (.88, .62, .66), q), c.fill_preserve(), sc(c, (.45, .22, .28), q), c.set_line_width(3), c.stroke()) for x, y, rx, ry in ((-36, 4, 44, 36), (36, 4, 44, 36), (-18, -20, 40, 28), (20, -20, 40, 28), (0, 22, 46, 24))]; c.restore()
        [glow(c, 640+math.cos(T*3+i)*70, 215+math.sin(T*4+i*2)*50, 44, (1, .9, .4), .35*q*(.5+.5*math.sin(T*7+i*2))) for i in range(5)]
        text(c, 'Kam maatra me CO2', 1010, 230, 28, CREAM, a=r(T, cue(80, 'kam', 0), .4)); big(c, T, cue(80, 'gandh')-.1, 'GANDH KA BHRAM', 290, 44, GOLD, x=1010); text(c, 'Vaigyanikon ki raay', 270, 230, 28, CREAM, a=r(T, e+.3, .4)); vig(c, .5)
def science(c, T, t, k):
    board(c, 1); journal(c, T, T-t+.1, 'SCIENCE', ['The 1986 Lake Nyos Gas', 'Disaster in Cameroon'], 'Kling et al., 1987', hx('9c2b2b'), x=lerp(640, 400, r(T, cue(81, 'koi')-1.0, .8))); 
    for i, (w_, s, n) in enumerate((('koi', 'JWALAMUKHI VISPHOT', 0), ('koi', 'HAMLA', 1))): t0 = cue(81, w_, n)-.1; tag(c, T, t0, 930, 210+i*170, s, None, 0); scrawl(c, T, t0+.7, [(930-190, 210+i*170), (930+190, 214+i*170)], .3, 9)
def limnic(c, T, t, k):
    a = cue(82, 'jheel')-.1; u = r(T, a, 1.4); c.save(); c.translate(640, 330); c.scale(.98, .98); c.translate(-640, -330); section(c, T, co2=.9*(1-u), bub=.9*u, sky='night', y0=200, d=330); c.restore(); c.save(); c.translate(640, 345); c.rotate(T*1.1*u); [(c.new_sub_path(), c.arc(0, 0, 105, g, g+2.4), sc(c, (1, 1, 1), .9*u), c.set_line_width(12), c.stroke(), poly(c, [(105*math.cos(g+2.7), 105*math.sin(g+2.7)), (128*math.cos(g+2.36), 128*math.sin(g+2.36)), (82*math.cos(g+2.36), 82*math.sin(g+2.36))]), c.fill()) for g in (0, math.pi)]; c.restore(); vig(c, .5)
    big(c, T, cue(82, 'limnic')-.1, 'LIMNIC ERUPTION', 110, 86, (1, 1, 1), f=SERIF); text(c, 'jheel ka khud ulat jaana', 640, 152, 26, COLD, a=r(T, a, .4), shadow=2); tag(c, T, cue(82, 'doosri')-.1, 1080, 420, 'ITIHAAS ME SIRF DOOSRI', None, .03)
def who(c, T, t, k):
    b = cue(83, 'us')-.1; board(c, 2); glow(c, 640, 330, 420, (.4, .6, .8), .2); bottle_draw(c, 640, 560, 1.4, T, press=1, shake=r(T, cue(83, 'jhatka')-.2, .2)*.8)
    big(c, T, cue(83, 'ek')-.1, 'EK SAWAAL BAAKI HAI', 110, 52, CREAM, b, x=640) if T < b else None
    if T > b: [text(c, '?', x, y+math.sin(T*1.4+i)*10, s, (1, 1, 1), SERIF, a=.55*r(T, b+i*.12, .4)) for i, (x, y, s) in enumerate(((250, 300, 190), (1010, 260, 230), (400, 480, 120), (900, 500, 130)))]; big(c, T, cue(83, 'jhatka')-.1, 'JHATKA KISNE DIYA?', 100, 58, RED) if 0 else None
def landslide(c, T, t, k):
    section(c, T, co2=.95, sky='night', y0=210, d=330, bub=.5*r(T, cue(84, 'giri'), .6)); poly(c, [(-20, 40), (120, 70), (220, 130), (290, 176), (250, 190), (-20, 190)]); sc(c, hx('4a3d33')); c.fill(); s0 = cue(84, 'koi')-.1
    for i in range(12): q = random.Random(i); v = clamp((T-s0-i*.05)/1.5); x = lerp(200+q.random()*70, 400+q.random()*130, v**.8); y = lerp(120+q.random()*30, 210, clamp(v*1.8))+(max(0, v-.55)*380); s = 10+q.random()*22; poly(c, [(x+s*math.cos(j*1.05+i), y+s*(.7+.3*q.random())*math.sin(j*1.05+i)) for j in range(6)]); fs(c, hx('7b6a5c'), 2.4)
    vig(c, .45); tag(c, T, cue(84, 'bhooskhalan')-.1, 840, 110, 'BHOOSKHALAN?', 'zyadatar vaigyanik isi ko maante hain', .01)
def otherways(c, T, t, k):
    L = [T-t-.2, cue(85, 'kuch', 1)-.1, cue(86)-.1]; i = sum(T >= x for x in L)-1
    section(c, T, co2=.95 if i < 2 else 1, sky='night', y0=210, d=330, bub=(.5*r(T, L[0]+1, .8) if i == 0 else .9*r(T, cue(86, 'zaroorat'), .8) if i == 2 else 0), magma=.7 if i == 0 else 0)
    if i == 0: [glow(c, 640+(j-1)*70, 530, 90+30*math.sin(T*9+j*2), (1, .5, .15), .6*r(T, L[0]+.8, .5)) for j in range(3)]
    if i == 1:
        for j in range(90): q = random.Random(j); v = (T*1.6+q.random()) % 1; x = q.random()*1400-60; c.move_to(x, v*210); c.line_to(x-6, v*210+20)
        sc(c, (.7, .82, 1), .6); c.set_line_width(2.4); c.stroke()
    if i == 2: meter(c, 1130, 530, 330, min(1, .86+.14*r(T, L[2], 2)), 'GAS')
    vig(c, .45); s = (('TEH ME CHHOTE VISPHOT?', None), ('US DIN KI BAARISH?', None), ('BOTTLE KHUD BHAR GAYI?', 'kisi jhatke ki zaroorat hi nahi'))[i]; tag(c, T, L[i]+.35, 640, 105, *s, 0)
def agyaat(c, T, t, k):
    grad(c, [(0, '020305'), (1, '070b12')]); glow(c, 640, 330, 480, (.10, .17, .28), .5); a = cue(87, 'trigger')-.1; big(c, T, a, 'TRIGGER', 280, 60, GREY); b = cue(87, 'agyaat')-.1
    if T > b: stamp(c, T, b, 640, 400, 'AAJ BHI AGYAAT', -.05, 66)
def ignored37(c, T, t, k):
    b = cue(89)-.1; d = cue(89, 'lekin')-.1
    if T < b:
        board(c, 1); u = r(T, T-t, .5); paper(c, T, T-t+.05, 400, 330, 420, 480, -.04, 13, 'MONOUN, 1984', (.90, .86, .74)); stamp(c, T, cue(88, 'chetaavni')+.2, 400, 330, 'CHETAAVNI', -.14, 50); big(c, T, cue(88, 'saintees')-.1, '37', 300, 200, (1, 1, 1), x=920, f=SERIF); big(c, T, cue(88, 'laashen')-.1, 'LAASHEN', 370, 46, RED, x=920); big(c, T, cue(88, 'do')-.1, '2 SAAL PEHLE', 460, 52, GOLD, x=920)
    else:
        section(c, T, co2=.95, sky='day', y0=190, d=350); u = r(T, cue(89)+1.4, 2.4); q = 1-r(T, d, .8)
        if q > 0: rr(c, 570, 172, 140, 24, 8); sc(c, (1, 1, 1), .75*q); c.fill(); c.save(); c.set_dash([10, 8]); c.move_to(640, 190); c.line_to(640, 190+330*u); sc(c, (1, 1, 1), .85*q); c.set_line_width(4); c.stroke(); c.restore(); ell(c, 640, 190+330*u, 13, 20); sc(c, (1, .85, .3), q); c.fill()
        vig(c, .45); tag(c, T, b+.2, 260, 110, 'AGAR…', 'us report ko gambheerta se lete') if T < d else None; dim(c, .5*r(T, d, .8)); big(c, T, cue(89, 'der')-.6, 'BAHUT DER HO CHUKI THI', 330, 70, (1, 1, 1))
def refill(c, T, t, k):
    b = cue(90, 'gas')-.1; section(c, T, co2=.35+.45*r(T, b, 4), sky='night', y0=180, d=350); vig(c, .45); meter(c, 1130, 520, 330, .38+.44*r(T, b, 4.5), 'GAS'); big(c, T, cue(90, 'jheel')-.1, 'JHEEL KHAALI NAHI HUI THI', 100, 52, (1, 1, 1), b); big(c, T, b, 'GAS PHIR BHAR RAHI THI', 100, 52, GOLD, cue(90, 'yaani')-.1); big(c, T, cue(90, 'yaani')-.05, 'PHIR PHAT SAKTI THI', 100, 60, RED)
def empty_how(c, T, t, k):
    board(c, 0); glow(c, 640, 330, 420, (.4, .6, .8), .2); bottle_draw(c, 640, 560, 1.75, T, press=1); tag(c, T, cue(91, 'do')-.1, 960, 220, '200 METER', None, .03); tag(c, T, cue(91, 'bina')-.1, 300, 260, 'BINA PHODE', None, -.03); tag(c, T, cue(91, 'khaali')-.1, 980, 380, 'KHAALI KAISE KAREIN?', None, .02)
# ==================== CHAPTER 5
def pipes(c, T, n=1, depth_=1, jet=1, y0=250, d=300):
    """degassing pipes with a self-running fountain"""
    for i in range(n):
        x = 640+(0, -150, 150)[i]; q = depth_ if i == 0 else 1; L = (d-16-(0 if i == 0 else 62))*q; c.rectangle(x-7, y0-6, 14, L); sc(c, (.92, .90, .80)); c.fill_preserve(); sc(c, INK); c.set_line_width(2); c.stroke(); rr(c, x-52, y0-14, 104, 18, 6); fs(c, hx('d9a441'), 2.4); [(rr(c, x-44+j*30, y0-30, 8, 18, 2), fs(c, hx('e9c46a'), 1.6)) for j in range(4)]
        if jet > 0:
            for j in range(16): v = (T*.9+j/16) % 1; ell(c, x, y0+L-20-v*(L-14), 2.5+3.4*v, 2.5+3.4*v); sc(c, (.8, 1, .7), .95*jet); c.fill()
            for j in range(70): r_ = random.Random(j+i*99); v = (T*.85+r_.random()) % 1; vx = (r_.random()-.5)*70; h = (175 if i == 0 else 125)*jet; ell(c, x+vx*v*1.5, y0-24-h*4*v*(1-v), 4+6*v, 4+6*v); sc(c, (.94, .98, 1), .62*(1-v*.7)*jet); c.fill()
def raft(c, T, t, k):
    b = cue(93)-.1; d = cue(93, 'pipe')-.7
    if T < b: grad(c, [(0, '0a1522'), (1, '14283a')]); u = r(T, T-t+.8, 1); c.rectangle(633, 0, 14, 720*u); sc(c, (.92, .90, .80)); c.fill(); big(c, T, cue(92, 'pipe')-.1, 'EK PIPE', 330, 100, (1, 1, 1)); chapter(c, T, T-t+.02, 5, 'Aaj, aur woh doosri jheel', 1.15); return
    if T < d: real(c, T, b, 'raft2001', 'Lake Nyos, 2001  ·  Bill Evans / USGS', z=(1.0, 1.05)); return
    u = r(T, d, 2); section(c, T, co2=.9, sky='day', y0=250, d=300); pipes(c, T, 1, u, 0); vig(c, .35); text(c, f'{int(200*u)} METER', 700, 470, 40, (1, 1, 1), an='l', shadow=3)
def fountain(c, T, t, k):
    a = cue(94, 'satah')-.15; b = cue(94, 'jo')-.1
    if T < a or T > b: jet = 1 if T > a else r(T, T-t+.8, 1.5); section(c, T, co2=.85, sky='day', y0=250, d=300); pipes(c, T, 1, 1, jet if T > a else jet*.35); vig(c, .35)
    if T < a: tag(c, T, cue(94, 'kheenchta')-.4, 880, 440, 'GAS-BHARA PAANI UPAR', None, .02)
    elif T < b: real(c, T, a, 'vent', 'Lake Nyos, 2006  ·  Bill Evans / USGS', crop=(0, .14, .99, .97), z=(1.0, 1.08))
    else: tag(c, T, cue(94, 'bijli')-.1, 260, 90, 'BIJLI: NAHI', None, -.02); tag(c, T, cue(94, 'machine')-.1, 1020, 90, 'MACHINE: NAHI', None, .02); tag(c, T, cue(94, 'dhakelti')-.4, 640, 440, 'GAS KHUD DHAKELTI HAI', None, 0)
def three_pipes(c, T, t, k):
    b = cue(96)-.1; e = cue(96, 'ek')-.15; n = 1 if T < cue(95, 'do')-.1 else 3; section(c, T, co2=.85-.45*r(T, T-t, 9), sky='day', y0=250, d=300); pipes(c, T, n if T < e else 3, 1, 1); vig(c, .35)
    big(c, T, T-t+.1, '2011: DO AUR PIPE', 585, 44, (1, 1, 1), b) if 0 else tag(c, T, T-t+.15, 200, 90, '2011', 'do aur pipe', -.02)
    tag(c, T, b, 1060, 90, '2019 KI JAANCH', 'ab haalat sthir hai', .02)
    if T > e: q = r(T, e, .4); rr(c, 300, 430, 680, 96, 12); sc(c, (.03, .06, .09), .86*q); c.fill(); text(c, '1 PIPE SE NIKALTI GAS  =  JHEEL ME BHARTI GAS', 640, 488, 25, CREAM, a=q)
def d3_blue(c, T, t, k): big(c, T, cue(97, 'phir', 1)-.05, 'PHIR SHAANT', 110, 56, (1, 1, 1))
def tent(c, x, y, k, col): 
    with at(c, x, y, k): poly(c, [(-70, 0), (-46, -70), (54, -70), (80, 0)]); fs(c, hx(col), 2.4); poly(c, [(-70, 0), (-46, -70), (-22, 0)]); fs(c, tuple(v*.75 for v in hx(col)[:3]), 2.4); poly(c, [(-54, 0), (-46, -50), (-36, 0)]); sc(c, INK); c.fill()
def camps(c, T, t, k):
    b = cue(98, 'bahut')-.1; d = cue(98, 'aur')-.1
    if T < b: c.save(); cam(c, 1.03+.02*t, 640, 390); grad(c, [(0, 'c9a878'), (.5, 'ecd9b4'), (1, 'b59a6a')]); ridge(c, 350, 'b39a72', 4, 40); ridge(c, 460, 'a58a5c', 12, 10); [tent(c, 80+(i % 6)*230+(i//6)*90, 480+(i//6)*52, .8+.16*(i//6), ('d9d6c8', 'a9b8a4', 'c8b48c')[i % 3]) for i in range(18)]; [person2(c, 420+i*170, 604, .8, T, robe=('8a4a2c', '34567a', 'b5862f')[i], legs=None if i == 1 else '4b4238', seed=i, sad=True) for i in range(3)]; c.restore(); vig(c, .45); tag(c, T, T-t+.4, 640, 100, 'DOOR KE SHIVIR', None, 0)
    elif T < d: c.save(); cam(c, 1.04, 640, 380); closed_doors(c, T, 4); c.restore(); vig(c, .65); big(c, T, cue(98, 'kabhi')-.1, 'KABHI LAUTE HI NAHI', 130, 54, (1, 1, 1))
    else:
        c.save(); cam(c, 1.03+.03*(T-d)/6, 640, 380); village(c, T, 0, False); [person(c, 250+i*95+(T-d)*26, 600, .8 if i != 2 else .6, T, sil='20180f', seed=i, legs='20180f' if i % 2 else None, child=i == 2) for i in range(4)]; c.restore(); vig(c, .4); tag(c, T, cue(98, 'tees')-.1, 900, 110, '~30 SAAL BAAD TAK', 'log laut-te rahe', .02)
def candle(c, x, y, k, T, s=0):
    with at(c, x, y, k): glow(c, 0, -62, 130, WARM, .30*(1+.12*math.sin(T*7+s))); rr(c, -9, -44, 18, 44, 4); sc(c, hx('f0e6cf')); c.fill(); h = 22*(1+.15*math.sin(T*9+s)); c.move_to(-5, -46); c.curve_to(-8, -46-h*.5, 0, -46-h*.7, 0, -48-h); c.curve_to(2, -46-h*.6, 8, -46-h*.5, 5, -46); sc(c, (1, .84, .42)); c.fill()
def candles(c, T, t, k):
    c.save(); cam(c, 1.03+.04*k, 640, 400); lakeview(c, T); c.rectangle(-300, 500, W+600, 300); sc(c, hx('070a10')); c.fill()
    for i in range(34): q = random.Random(i); a = r(T, T-t+i*.03, .3); y = 520+(i % 4)*38; candle(c, 30+(i*131) % 1250, y, (.6+.28*(i % 4))*max(a, .01), T, i)
    c.restore(); vig(c, .55); big(c, T, cue(99, 'august')-.3, '21 AUGUST', 130, 66, (1, 1, 1), f=SERIF)
def ask2(c, T, t, k): board(c, 0); c.push_group(); kivu(c, 640, 310, 560+14*t); c.pop_group_to_source(); c.paint_with_alpha(.35+.65*r(T, cue(100, 'woh'), 1)); text(c, '?', 640, 380, 230, (1, 1, 1), SERIF, a=.9); big(c, T, cue(100, 'woh')-.1, 'DOOSRI JHEEL KAUN SI?', 90, 54, CREAM)
KM = Map(24, 34.5, -2.05)
def kivu_map(c, T, t, k):
    a = ez((t-.1)/2.4)
    if a < .5: z = 1+5.5*ez(a/.5); x, y = AF.xy(29.1, -2.05); c.save(); AF.cam(c, z, lerp(640, x, ez(a/.35)), lerp(360, y, ez(a/.35))); AF.draw(c); hilite(c, AF, ('646', '180'), r(T, T-t+.3, .5), z); c.restore()
    else:
        z = 1.25+.9*ez((a-.5)/.5)+.02*t; x, y = KM.xy(29.1, -2.05); c.save(); KM.cam(c, z, x+20, y); KM.draw(c); b = cue(101, 'rwanda')-.1; hilite(c, KM, ('646',), max(.25, r(T, b, .4)), z, (.45, .80, .55)); hilite(c, KM, ('180',), max(.25, r(T, cue(101, 'congo')-.1, .4)), z, (.93, .62, .30)); kivu(c, x, y, KM.k, glowa=.3); c.restore(); X = lambda lo, la: (640+(KM.xy(lo, la)[0]-x-20)*z, 360+(KM.xy(lo, la)[1]-y)*z)
        text(c, 'RWANDA', *X(30.0, -2.0), 38, (1, 1, 1), a=r(T, b, .3), shadow=3); text(c, 'CONGO', *X(27.9, -2.0), 38, (1, 1, 1), a=r(T, cue(101, 'congo')-.1, .3), shadow=3)
    vig(c, .5); big(c, T, cue(101, 'lake')-.1, 'LAKE KIVU', 100, 72, (1, 1, 1), f=SERIF); tag(c, T, cue(101, 'do')-.1, 1010, 480, '2,000 GUNA BADI', 'Nyos se', .02)
def goma(c, T, t, k):
    b = cue(102, 'uske')-.15
    if T < b: section(c, T, co2=.8, sky='night', y0=190, d=350); q = r(T, cue(102, 'methane')-.1, .5); [(ell(c, 400+(i*97) % 480+math.sin(T+i)*5, 330+(i*53) % 130, 4.5, 4.5), sc(c, (1, .62, .25), .95*q), c.fill()) for i in range(44)] if q else None; vig(c, .45); tag(c, T, cue(102, 'carbon')-.1, 640, 500, 'CARBON DIOXIDE', None, 0, (.80, .92, .62)); tag(c, T, cue(102, 'methane')-.1, 640, 290, 'METHANE', None, 0, (1, .76, .45))
    elif os.path.exists(P+'/images/goma.jpg'): real(c, T, b, 'goma', 'Goma aur Lake Kivu, 2013  ·  MONUSCO / Tony Tumba  ·  CC BY-SA 2.0', z=(1.02, 1.09)); big(c, T, cue(102, 'bees')-.1, '20 LAKH LOG', 150, 76, (1, 1, 1))
    else: c.save(); cam(c, 1.03+.02*(T-b), 640, 380); shorecity(c, T); c.restore(); vig(c, .5); big(c, T, cue(102, 'bees')-.1, '20 LAKH LOG', 140, 76, (1, 1, 1)); symb(c, T, b)
def shorecity(c, T, night=0):
    if night: nightsky(c, T, (1040, 100))
    else: grad(c, [(0, '4b5b8c'), (.4, 'e0a26a'), (.6, 'f6d09a'), (1, 'f6d09a')])
    poly(c, [(300, 440), (560, 190), (610, 180), (650, 192), (960, 440)]); sc(c, hx('1a2740' if night else '7a6a78')); c.fill(); ridge(c, 380, '16233a' if night else '8a7a70', 4, 26)
    for i in range(130):
        q = random.Random(i); x = -40+(i*71) % 1360; y = 392+(i % 6)*13; w, h = 22+q.random()*26, 14+q.random()*(30 if i % 9 else 56); c.rectangle(x, y-h, w, h+4); sc(c, hx(('1c2738', '202c40', '18222f')[i % 3] if night else ('d8c3a0', 'c79a72', 'a88a74', 'e6d8bd')[i % 4])); c.fill(); c.rectangle(x, y-h-3, w, 4); sc(c, hx('0f1826' if night else '9a4f3a')); c.fill()
        for j in range(3): c.rectangle(x+4+j*8, y-h+5, 4, 5)
        sc(c, (1, .8, .42), .9 if night and i % 3 else .0 if night else .0); c.fill()
    water(c, 468, '1a3a66' if night else '6b86a8', '08152b' if night else '2c4a72', T)
    if night:
        for i in range(60): q = random.Random(i); x = q.random()*W; c.rectangle(x+math.sin(T*2+i)*3, 474, 4, 20+q.random()*70); sc(c, (1, .75, .4), .20); c.fill()
def timeline(c, T, t, k):
    board(c, 2); u = r(T, cue(103, 'mitti')-.3, .7); c.save(); rr(c, 250, 90, 190, 470, 30); c.clip(); g = [(0x6a, 0x58, 0x44), (0x5a, 0x4c, 0x3e), (0x74, 0x62, 0x4c)]
    for i in range(24): c.rectangle(240, 90+i*20, 220, 21); sc(c, tuple(v/255 for v in g[i % 3])); c.fill()
    for i in range(5):
        a = r(T, cue(103, 'gas')+i*.3, .3); y = 150+i*88; c.rectangle(240, y, 220, 15); sc(c, (.90, .88, .78), a); c.fill()
    c.restore(); rr(c, 250, 90, 190, 470, 30); sc(c, (.85, .92, 1), .8); c.set_line_width(4); c.stroke(); text(c, 'KIVU KI TEH KI MITTI', 345, 66, 22, CREAM, a=u)
    for i in range(4):
        a = r(T, cue(103, 'har')-.2+i*.22, .3); y = 158+i*88
        if a: c.move_to(462, y); c.line_to(488, y); c.line_to(488, y+88); c.line_to(462, y+88); sc(c, GOLD, a); c.set_line_width(3); c.stroke(); text(c, '~1,000 saal', 506, y+52, 26, GOLD, an='l', a=a)
    tag(c, T, cue(103, 'saboot')-.1, 930, 210, 'SABOOT', 'purani gas nikaasi ke nishaan', .02); tag(c, T, cue(103, 'har')-.1, 930, 380, 'KAREEB HAR 1,000 SAAL', None, -.01)
def flat(c, T, t, k):
    board(c, 0); x0, y0, x1 = 200, 500, 1080; c.move_to(x0, 160); c.line_to(x0, y0); c.line_to(x1, y0); sc(c, CREAM); c.set_line_width(4); c.stroke(); text(c, 'KHATRA', x0-12, 146, 24, CREAM); text(c, 'SAMAY', x1, y0+36, 24, CREAM); a = cue(104, 'adhyayan'); scrawl(c, T, a, [(x0+i*8.4, 350+3*math.sin(i*.4)) for i in range(100)], 3.6, 8, (.45, .85, .55)); tag(c, T, T-t+.4, 640, 100, '2020 KA ADHYAYAN', None, 0); tag(c, T, cue(104, 'badh')-.1, 860, 270, 'BADH NAHI RAHA', None, .02, (.80, .94, .80)); text(c, 'Sanketik graph', 1100, 560, 15, (1, 1, 1), bold=False, a=.6)
def quiet(c, T, t, k): c.save(); cam(c, 1.03+.05*k, 640, 400); shorecity(c, T, 1); c.restore(); vig(c, .65); big(c, T, cue(105, 'dabi')-.05, 'DABI HUI.', 130, 60, (1, 1, 1), x=480); big(c, T, cue(105, 'chupchaap')-.05, 'CHUPCHAAP.', 130, 60, COLD, x=830)
def two_dates(c, T, t, k):
    grad(c, [(0, '05080e'), (1, '0f1b2b')]); c.rectangle(140, 330, 1000*r(T, T-t+.1, 1.2), 5); sc(c, GREY); c.fill()
    for w_, x, y, n in (('1984', 340, '1984', 'MONOUN'), ('1986', 640, '1986', 'NYOS')): q = pop(T, cue(106, w_)-.1); (ell(c, x, 332, 15*q, 15*q), sc(c, RED), c.fill(), text(c, y, x, 280, 84*q, (1, 1, 1), SERIF), text(c, n, x, 396, 34*q, CREAM)) if q > 0 else None
    a = cue(106, 'dono')-.1; q = pop(T, a)
    if q > 0: ell(c, 940, 332, 15, 15); sc(c, GOLD, .5+.5*math.sin(T*4)); c.fill(); text(c, '?', 940, 290, 120*q, GOLD, SERIF)
    big(c, T, cue(106, 'der')-.1, 'DER SE SAMJHA', 500, 56, RED)
def d3_day2(c, T, t, k): big(c, T, cue(107, 'woh')-.05, 'WOH KOI RAAKSHAS NAHI THI', 110, 54, (1, 1, 1))
def cap(c, T, t, k):
    b = cue(108, 'kisi')-.1; board(c, 0); u = r(T, b-.2, 1.1); z = 1+1.5*u; c.save(); cam(c, z, 640, lerp(360, 165, u)); glow(c, 640, 320, 420, (.4, .65, .8), .25); bottle_draw(c, 640, 560, 1.6, T, press=.5+.5*r(T, T-t, 3), fill=.7+.18*r(T, T-t, 3.4)); c.restore(); vig(c, .55); big(c, T, cue(108, 'dhakkan')-.1, 'DHAKKAN', 240, 64, CREAM, x=980)
def lastq(c, T, t, k):
    c.save(); cam(c, 1.02+.05*k, 640, 380); lakeview(c, T); c.restore(); dim(c, .42); vig(c, .5); b = cue(109, 'kya')-.1; big(c, T, cue(109, 'agli')-.2, 'AGLI BOTTLE KAHAN HAI?', 300, 54, GREY, b-.35); big(c, T, b, 'KYA IS BAAR HUM', 280, 66, (1, 1, 1), f=SERIF); big(c, T, cue(109, 'samay')-.1, 'SAMAY PAR DEKHENGE?', 370, 74, GOLD, f=SERIF)
def fir(c, x, y, h, col):
    sc(c, col); c.rectangle(x-h*.025, y-h*.1, h*.05, h*.14); c.fill()
    for j in range(4): poly(c, [(x-h*.19*(1-j*.2), y-h*(.05+j*.22)), (x, y-h*(.45+j*.19)), (x+h*.19*(1-j*.2), y-h*(.05+j*.22))]); c.fill()
def forest(c, T, t, k):
    b = cue(110, '1967')-.1; d = cue(110, 'jiske')-.15
    if T < b: m = Map(-125, 45, 32); c.save(); m.cam(c, 1.05, 620, 340); m.draw(c); hilite(c, m, ('124',), r(T, cue(110, 'canada')-.3, .4)); m.route(c, T, cue(110, 'africa')-.1, 1.7, [NY, (-95.3, 49.8)], bend=-.2); m.city(c, T, cue(110, 'canada')-.2, -95.3, 49.8, 'CANADA', 1, 16, 34); c.restore(); vig(c, .5); return
    if T < d:
        c.save(); cam(c, 1.03+.03*(T-b), 640, 380); grad(c, [(0, 'd98f4e'), (.55, 'f3cf94'), (1, 'c89a5c')]); glow(c, 860, 250, 300, (1, .95, .75), .6)
        for l, (col, n, y, h) in enumerate((('9a7a52', 26, 440, 190), ('5f5a3c', 20, 500, 270), ('2c3424', 14, 580, 400))):
            q = random.Random(l+3)
            for i in range(n):
                x = -40+i*1360/n+q.random()*40; hh = h*(.75+.5*q.random())
                if l == 2 and 430 < x < 850: continue
                fir(c, x, y+8, hh, hx(col))
            sc(c, hx(col)); c.rectangle(-100, y-6, W+300, 300); c.fill()
        person(c, 640, 600, 1.0, T, sil='14180f', legs='14180f'); c.restore(); vig(c, .5); big(c, T, b+.05, '1967', 170, 120, (1, 1, 1), f=SERIF); return
    board(c, 1); poly(c, [(430, 90), (850, 90), (900, 580), (380, 580)]); fs(c, hx('b9ad96'), 3); [(c.move_to(640, 92), c.line_to(640, 578))]; sc(c, INK, .3); c.set_line_width(3); c.stroke()
    for i in range(16): x, y = 545+(i % 4)*64, 250+(i//4)*62; q = pop(T, d+.3+i*.07); (glow(c, x, y, 34, (.4, .12, .05), .6*min(1, q)), ell(c, x, y, 13*q, 13*q), sc(c, (.25, .09, .05)), c.fill()) if q > 0 else None
    vig(c, .5); symb(c, T, d); circle(c, T, cue(110, 'jale')-.1, 641, 343, 150, 145, 4)
def unsolved(c, T, t, k): c.save(); cam(c, 1+.05*k, 640, 330); board(c, 1); paper(c, T, T-t+.05, 640, 320, 700, 470, -.02, 15, 'SARKAARI FILE, 1967', (.84, .76, .58)); c.restore(); stamp(c, T, cue(111, 'unsolved')-.12, 640, 360, 'UNSOLVED', -.12, 96)
def next(c, T, t, k):
    grad(c, [(0, '080b0c'), (1, '1a1f18')]); q = random.Random(5)
    for i in range(24): x = -30+i*56+q.random()*20; hh = 260+q.random()*240; fir(c, x, 725, hh, hx('0b100d'))
    glow(c, 640, 250, 420, (.9, .45, .15), .22+.05*math.sin(T*2)); a = r(T, cue(112, 'falcon')-.2, .5); b = cue(112, 'agle')-.1; e = 1-r(T, 809.0, 1.3)
    with at(c, 640, 290, .96+.012*t): text(c, 'FALCON LAKE', 0, 0, 120, (1, 1, 1), SERIF, a=a*e, shadow=5)
    text(c, 'AGLE EPISODE ME', 640, 370, 36, GOLD, a=r(T, b, .4)*e); text(c, 'B A N D   D A R W A Z A', 640, 470, 24, CREAM, a=r(T, b+.7, .5)*e); dim(c, 1-e)
