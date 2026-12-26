"""One function per scene: fn(c, T, t, k)  T = film time, t = scene time, k = 0..1 through the scene."""
from kd import *
import kd
# ---------- shared sets
_bd = {}
def board(c, seed=1):
    """dark cork/felt investigation board"""
    if seed not in _bd:
        n = np.random.default_rng(seed); a = .5+.16*noise(900, 1600, (10, 40, 120), seed); g = n.normal(0, 1, (900, 1600))
        base = np.array([[.16, .20, .20], [.21, .15, .12], [.14, .16, .23]][seed % 3]); v = (.78+.4*a+.035*g)[..., None]*base*255; b = np.clip(v, 0, 255).astype(np.uint8); b = np.dstack([b[..., 2], b[..., 1], b[..., 0], np.full(b.shape[:2], 255, np.uint8)]).copy(); _bd[seed] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, 1600, 900), b)
    c.save(); c.translate(-160, -90); c.set_source_surface(_bd[seed][0]); c.paint(); c.restore()
def dunes(c, y, col, seed, amp=40, off=0):
    q = random.Random(seed); ph = q.random()*6; poly(c, [(-300, H+200)]+[(x, y+amp*math.sin((x+off)*.004+ph)+amp*.4*math.sin((x+off)*.011+ph*2)) for x in range(-300, W+301, 20)]+[(W+300, H+200)]); sc(c, hx(col)); c.fill()
def dome(c, x, y, w, h, col):
    c.new_sub_path(); c.move_to(x-w/2, y); c.curve_to(x-w*.72, y-h*.5, x-w*.2, y-h*.78, x, y-h); c.curve_to(x+w*.2, y-h*.78, x+w*.72, y-h*.5, x+w/2, y); c.close_path(); sc(c, col); c.fill(); c.rectangle(x-1.5, y-h-w*.22, 3, w*.24); c.fill()
def minar(c, x, y, h, col, w=16):
    c.rectangle(x-w/2, y-h, w, h); sc(c, col); c.fill(); dome(c, x, y-h, w*1.5, w*1.7, col); c.rectangle(x-w*.8, y-h*.62, w*1.6, 5); c.fill()
def city(c, y, col, off=0, k=1):
    """old Delhi / Lahore style skyline silhouette"""
    q = random.Random(5)
    for i in range(26):
        x = -160+i*64-off; h = q.uniform(40, 120)*k; c.rectangle(x, y-h, 66, h+4); sc(c, col); c.fill()
        if i % 5 == 2: dome(c, x+32, y-h, 74*k, 84*k, col)
        if i % 7 == 4: minar(c, x+20, y, 235*k, col)
        for j in range(4): c.rectangle(x+j*17, y-h-8, 9, 9)
        c.fill()
def smoke(c, x, y, t, col=(.2, .16, .13), n=9, k=1, a=.35):
    for i in range(n):
        u = (t*.16+i/n) % 1; ell(c, x+math.sin(u*5+i)*22*k+u*60*k, y-u*300*k, (18+62*u)*k, (16+52*u)*k); sc(c, col, a*(1-u)*min(1, u*6)); c.fill()
def flame(c, x, y, t, k=1):
    for s, col in ((1, 'e2632a'), (.68, 'f7a531'), (.38, 'ffe28a')):
        h = 74*k*s*(1+.16*math.sin(t*11+x)); w = 24*k*s; c.move_to(x-w, y); c.curve_to(x-w*1.2, y-h*.5, x+w*.3*math.sin(t*8), y-h*.6, x+w*.25*math.sin(t*9+x), y-h); c.curve_to(x+w*.5, y-h*.55, x+w*1.2, y-h*.4, x+w, y); c.close_path(); sc(c, hx(col)); c.fill()
def camel(c, x, y, k, t, col='6b4429', load=True):
    with at(c, x, y, k):
        q = hx(col)
        for i, px in enumerate((-42, -30, 34, 46)):
            a = math.sin(t*3.4+i*1.7)*.24; c.move_to(px, -62); c.line_to(px+math.sin(a)*30, -32); c.line_to(px+math.sin(a)*52, 0); sc(c, tuple(v*(.8 if i % 2 else 1) for v in q[:3])); c.set_line_width(9); c.set_line_cap(1); c.set_line_join(1); c.stroke()
        ell(c, 0, -80, 60, 27); sc(c, q); c.fill(); ell(c, 0, -106, 26, 24); c.fill(); c.move_to(50, -84); c.curve_to(82, -70, 82, -110, 88, -142); c.set_line_width(17); c.stroke(); ell(c, 99, -146, 21, 10, .15); c.fill()
        if load: rr(c, -34, -118, 68, 46, 9); fs(c, hx('9c2f2f'), 2); rr(c, -26, -140, 52, 30, 6); fs(c, hx('d6a23a'), 2); c.move_to(-34, -96); c.line_to(34, -96); sc(c, hx('f0d28a')); c.set_line_width(4); c.stroke()
def elephant(c, x, y, k, t, col='77716d', load=True):
    with at(c, x, y, k):
        q = hx(col); d = tuple(v*.82 for v in q[:3])
        for i, px in enumerate((-58, -34, 34, 58)): a = math.sin(t*2.6+i*1.7)*7; rr(c, px-13+a, -72, 27, 72, 8); sc(c, d if i % 2 else q); c.fill()
        ell(c, 0, -106, 84, 56); sc(c, q); c.fill(); ell(c, 86, -128, 38, 38); c.fill(); ell(c, 64, -126, 25, 35, .2); sc(c, d); c.fill()
        c.move_to(112, -122); c.curve_to(134, -92, 122, -56, 126+math.sin(t*2)*7, -32); sc(c, q); c.set_line_width(17); c.set_line_cap(1); c.stroke(); c.move_to(108, -102); c.curve_to(122, -92, 136, -92, 145, -104); sc(c, (.96, .93, .85)); c.set_line_width(8); c.stroke(); ell(c, 98, -134, 3.6, 4); sc(c, INK); c.fill()
        if load: rr(c, -46, -166, 92, 78, 8); fs(c, hx('9c2f2f'), 2); rr(c, -40, -200, 80, 38, 6); fs(c, hx('d6a23a'), 2); [(ell(c, -26+i*17, -202, 8, 8), fs(c, hx('f5d873'), 1.2)) for i in range(4)]
def horse(c, x, y, k, t, col='4b2e20', rider=None):
    with at(c, x, y, k):
        q = hx(col)
        for i, px in enumerate((-46, -36, 34, 44)): a = math.sin(t*7+i*1.6)*.5; c.move_to(px, -66); c.line_to(px+math.sin(a)*30, -36); c.line_to(px+math.sin(a*1.3-.2)*46, -2); sc(c, tuple(v*(.75 if i % 2 else 1) for v in q[:3])); c.set_line_width(9); c.set_line_cap(1); c.set_line_join(1); c.stroke()
        if rider: person(c, -2, -50, .66, t, seed=2, **rider)
        ell(c, 0, -78, 60, 24); sc(c, q); c.fill(); poly(c, [(36, -92), (70, -142), (88, -132), (62, -68)]); c.fill(); ell(c, 88, -134, 24, 10, .5); c.fill(); c.move_to(-56, -84); c.curve_to(-84, -80, -82, -50, -90, -42); c.set_line_width(10); c.stroke(); c.move_to(40, -98); c.line_to(72, -146); sc(c, INK); c.set_line_width(7); c.stroke()
        if rider: c.move_to(2, -96); c.line_to(16, -70); c.line_to(8, -44); sc(c, hx(rider['robe'])); c.set_line_width(12); c.stroke(); ell(c, 13, -42, 10, 5); sc(c, INK); c.fill()
def scroll_(c, x, y, k, draw=None, w=330, h=300):
    with at(c, x, y, k):
        rr(c, -w/2, -h/2, w, h, 4); fs(c, (.93, .86, .70), 2.5)
        for yy in (-h/2, h/2): rr(c, -w/2-18, yy-13, w+36, 26, 13); fs(c, hx('8a5a34'), 2.5)
        if draw: draw(c)
def film(c, t, T):
    """old-film treatment drawn on top"""
    q = random.Random(int(t*12)); 
    dim(c, .05+.07*q.random(), (.1, .06, .02))
    for _ in range(q.randint(0, 2)): x = q.uniform(0, W); c.move_to(x, 0); c.line_to(x+q.uniform(-4, 4), H); sc(c, (1, .96, .85), .28); c.set_line_width(1.3); c.stroke()
    for _ in range(7): ell(c, q.uniform(0, W), q.uniform(0, H), q.uniform(1, 4), q.uniform(1, 3)); sc(c, (.08, .05, .03), .6); c.fill()
    vig(c, .85)
def iris(c, k, x=W/2, y=H/2):
    if k >= 1: return
    c.save(); c.set_fill_rule(1); c.rectangle(0, 0, W, H); c.new_sub_path(); c.arc(x, y, max(780*k, .5), 0, 6.3); sc(c, (.03, .02, .02)); c.fill(); c.restore()
def intertitle(c, big, small=None):
    sc(c, (.055, .045, .04)); c.paint(); 
    for q, lw in ((46, 5), (58, 1.6)): c.rectangle(q, q, W-2*q, H-2*q); sc(c, (.86, .80, .66)); c.set_line_width(lw); c.stroke()
    for x in (58, W-58):
        for y in (58, H-58): ell(c, x, y, 9, 9); sc(c, RED); c.fill()
    text(c, big, W/2, H/2+(4 if small else 24), 92, (.93, .87, .72), SERIF); 
    if small: text(c, small, W/2, H/2+66, 32, (.80, .72, .56), SERIF, it=True, bold=False)
def rays(c, t, a, b, x=W/2, y=H/2, n=18):
    sc(c, hx(a)); c.paint()
    for i in range(n): u = i*math.tau/n+t*.05; poly(c, [(x, y), (x+1200*math.cos(u), y+1200*math.sin(u)), (x+1200*math.cos(u+math.pi/n), y+1200*math.sin(u+math.pi/n))]); sc(c, hx(b)); c.fill()
def throne2(c, x, y, k, t=0):
    with at(c, x, y, k):
        g = hx('e3ab35')
        rr(c, -92, -26, 184, 26, 4); fs(c, g); rr(c, -78, -46, 156, 22, 4); fs(c, hx('a32236'))
        for px in (-74, 74): rr(c, px-6, -168, 12, 124, 4); fs(c, hx('1f9a68'))
        rr(c, -94, -184, 188, 20, 5); fs(c, g); c.move_to(-70, -184); c.curve_to(-62, -236, 62, -236, 70, -184); c.close_path(); fs(c, g)
        for s in range(9): u = (s/8-.5)*2.5; c.move_to(0, -232); c.line_to(math.sin(u)*44, -232-math.cos(u)*44); sc(c, hx('1f8f6b')); c.set_line_width(7); c.stroke(); ell(c, math.sin(u)*46, -232-math.cos(u)*46, 6, 6); fs(c, hx('f0c24c'), 1.5)
        ell(c, 0, -236, 11, 15); fs(c, hx('2470c4'), 2); ell(c, 0, -254, 7, 8); fs(c, hx('2470c4'), 2); gem(c, 0, -258, 5, t, sparkle=False)
        for i in range(8): ell(c, -82+i*23, -174, 4.5, 4.5); fs(c, hx(['c8203a', 'f4f0e4', '1fa06a', '2a5fc0'][i % 4]), 1)
def taj(c, x, y, k):
    with at(c, x, y, k):
        w = (.95, .93, .90); s = (.80, .77, .75)
        for px in (-118, 118): c.rectangle(px-6, -170, 12, 170); fs(c, w, 1.6); dome(c, px, -170, 18, 22, w)
        rr(c, -132, -14, 264, 18, 2); fs(c, s, 1.6); rr(c, -80, -104, 160, 92, 2); fs(c, w, 1.6)
        for px in (-50, 50): dome(c, px, -104, 40, 44, w)
        dome(c, 0, -112, 96, 112, w); c.move_to(-26, -14); c.line_to(-26, -62); c.curve_to(-22, -84, 22, -84, 26, -62); c.line_to(26, -14); fs(c, s, 1.6)
        for px in (-56, 56):
            for yy in (-22, -60): c.move_to(px-10, yy); c.line_to(px-10, yy-18); c.curve_to(px-8, yy-28, px+8, yy-28, px+10, yy-18); c.line_to(px+10, yy); fs(c, s, 1.2)

# ================= SCENES =================
def claims(c, T, t, k):
    cam(c, 1.02+.06*k); board(c, 0); P4 = [(250, 190, 'INDIA', cue(2, 'india'), 'e8883a'), (1030, 190, 'PAKISTAN', cue(2, 'pakistan'), '2f7d4f'), (250, 500, 'AFGHANISTAN', cue(2, 'afghanistan'), '55606e'), (1030, 500, 'BRITAIN', cue(3, 'britain'), '2e4a8c')]
    for x, y, n, t0, col in P4: string(c, T, t0+.3, (x+(90 if x < 640 else -90), y-20), (640, 330), .45)
    glow(c, 640, 320, 260, (.6, .8, 1), .35); gem(c, 640, 320, 92*pop(T, cue(2)-.1), T)
    for i, (x, y, n, t0, col) in enumerate(P4):
        p = pop(T, t0)
        if p <= 0: continue
        with at(c, x, y, p, (-.05, .04, .04, -.05)[i]):
            rr(c, -124, -66, 256, 140, 6); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -130, -74, 260, 140, 6); fs(c, CREAM, 3); rr(c, -130, -74, 260, 38, 6); fs(c, hx(col), 3); text(c, n, 0, 14, 32, INK); text(c, 'daavedaar', 0, 45, 20, (.4, .34, .28), MONO); pin(c, 0, -70)
    if T > cue(3, 'kanooni'): stamp(c, T, cue(3, 'kanooni'), 1030, 570, 'KANOONI ?', -.09, 34)
    vig(c)
def bachcha(c, T, t, k):
    t5, t6 = TM[5]['s']-.1, TM[6]['s']-.1
    if T < t5:
        cam(c, 1.02+.05*r(T, TM[4]['s'], 8)); board(c, 1); paper(c, T, cue(4, 'kaagaz')-.2, 330, 330, 380, 440, -.05, 13, 'SANDHI 1849'); 
        if T > cue(4, 'dastakhat'): scrawl(c, T, cue(4, 'dastakhat'), [(250+i*7, 505+14*math.sin(i*1.4)*(1-i/40)) for i in range(26)], .8, 4, (.1, .15, .4))
        photo(c, T, cue(4, 'dastakhat')+.2, 'duleep', 890, 275, 265, .04, (.05, .1, .95, .9), 'Duleep Singh'); 
        q = pop(T, cue(4, 'das'))
        if q > 0: 
            with at(c, 690, 535, q, -.04): rr(c, -250, -52, 500, 96, 10); fs(c, RED, 0); text(c, 'SIRF 10 SAAL', 0, 20, 66)
    elif T < t6:
        cam(c, 1.04+.05*r(T, t5, 4)); board(c, 1); photo(c, T, t5, 'jindan', 640, 315, 360, -.02, (.12, .03, .95, .8), 'Rani Jindan')
        for i in range(7):
            a = r(T, cue(5, 'qaid')+i*.05, .2); x = 442+i*66; c.rectangle(x-7, -40, 14, 660*a); sc(c, (.10, .10, .12)); c.fill(); c.rectangle(x-5, -40, 4, 660*a); sc(c, (.45, .46, .5)); c.fill()
        vig(c, .7)
    else:
        grad(c, [(0, '0a0f1e'), (1, '241433')]); glow(c, 640, 250, 520, (.45, .65, 1), .4)
        q = random.Random(3)
        for i in range(70): ell(c, q.uniform(0, W), (q.uniform(0, H)-t*q.uniform(6, 22)) % H, 1.6, 1.6); sc(c, (1, .9, .6), .5*abs(math.sin(t+i))); c.fill()
        gem(c, 640, 210, 100*pop(T, t6, .6), T); a = r(T, t6+.5, .8)
        text(c, 'KOHINOOR', 640, 440, 128, GOLD, SERIF, a=a, shadow=5); text(c, 'KA SAFAR', 640, 508, 50, CREAM, SERIF, a=r(T, t6+1.1, .7)); w = 330*r(T, t6+.9, .9)
        for s in (-1, 1): c.move_to(640+s*130, 492); c.line_to(640+s*(130+w*.6), 492)
        sc(c, RED); c.set_line_width(4); c.stroke()
def river(c, T, t, k):
    cam(c, 1.02+.07*k, 640+30*k, 370); grad(c, [(0, '78b4d8'), (.45, 'f7dca4'), (1, 'f7dca4')]); glow(c, 960, 170, 240, (1, .93, .7), .8); ell(c, 960, 170, 44, 44); sc(c, (1, .96, .82)); c.fill()
    dunes(c, 330, 'a9a67c', 3, 34, t*3); dunes(c, 372, '7f9160', 8, 22, t*6)
    for i in range(9): x = 40+i*155-t*4; c.rectangle(x, 300, 9, 90); sc(c, hx('5b4028')); c.fill(); [(ell(c, x+4+34*math.cos(a), 298+15*math.sin(a)-6, 34, 8, a), sc(c, hx('3f6b41')), c.fill()) for a in (.3, 1.2, 2.1, 2.9, -.2)]
    c.rectangle(-200, 398, 1800, 400); sc(c, hx('4d9bb3')); c.fill()
    for i in range(34): q = random.Random(i); x = (q.uniform(-100, 1500)+t*24*q.uniform(.6, 1.4)) % 1600-160; y = q.uniform(410, 700); c.move_to(x, y); c.curve_to(x+20, y-5, x+40, y+5, x+64, y); sc(c, (1, 1, 1), .35); c.set_line_width(3); c.stroke()
    dunes(c, 560, 'd9b878', 5, 16)
    for i, (x, rb, tb) in enumerate(((250, 'b5533c', 'e8d9b8'), (560, '3f6f7f', 'd9803a'), (900, '8a6b2e', 'a83a3a'))):
        a = math.sin(t*3.2+i*2)*.16; h = person(c, x, 600, 1.12, t, rb, tb, None if i == 1 else 'S2a1c14', arm=(.62+a, -1.5), arm2=(.62-a, -1.5), seed=i); 
        with at(c, x+8, 458+6*math.sin(t*3.2+i*2)): ell(c, 0, 0, 62, 15); fs(c, hx('8a5a34')); ell(c, 0, -4, 50, 9); sc(c, hx('e4c88e')); c.fill(); [(ell(c, -30+j*12+6*math.sin(t*5+j), -4+3*math.cos(j*2), 2.6, 2), sc(c, hx('8d7444')), c.fill()) for j in range(6)]
        if i == 1 and T > cue(9, 'raja')-.3: gem(c, x+10, 446-34*r(T, cue(9, 'raja')-.3, .8), 25*pop(T, cue(9, 'raja')-.3), T)
    vig(c, .35); tag(c, T, cue(7, 'sirf')-.2, 230, 110, 'SIRF INDIA', 'duniya ke heere'); tag(c, T, cue(8), 1040, 110, '1725', 'Brazil me khadaan mili', .03)
def mystery(c, T, t, k):
    t12, t13 = TM[12]['s']-.1, TM[13]['s']-.1
    if T < t12:
        cam(c, 1.02+.05*r(T, TM[10]['s'], 9)); board(c, 2)
        paper(c, T, cue(10)-.1, 250, 270, 300, 350, -.08, 11, 'KAB ?'); paper(c, T, cue(10, 'kahan')-.1, 640, 250, 300, 350, .03, 11, 'KAHAN ?'); paper(c, T, cue(11), 1030, 280, 300, 350, .07, 11, 'KAHANIYAN')
        q = pop(T, cue(10, 'sach'), .5)
        if q > 0:
            with at(c, 640, 350, q): text(c, '?', 0, 120, 340, RED, SERIF, shadow=8)
        stamp(c, T, cue(10, 'nahi'), 640, 510, 'KOI PAKKA SABOOT NAHI', -.06, 52)
        if T > cue(11, 'krishna'): typed(c, T, cue(11, 'krishna'), 905, 330, 'Krishna ki katha', 21)
        if T > cue(11, 'shraap'): typed(c, T, cue(11, 'shraap'), 905, 380, 'Shraap ka darr', 21)
        vig(c)
    elif T < t13:
        rays(c, t, '2b3a55', '31425f'); u = T-t12
        for i, (x, col, n1, n2) in enumerate(((410, '8c2f2f', 'WILLIAM', 'DALRYMPLE'), (870, '2f5a6e', 'ANITA', 'ANAND'))):
            q = pop(T, cue(12, 'william' if i == 0 else 'anita')-.1)
            if q > 0:
                with at(c, x, 300, q, (-.05, .05)[i]): rr(c, -128, -170, 270, 350, 8); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -140, -180, 270, 350, 8); fs(c, hx(col), 3); c.rectangle(-140, -180, 20, 350); fs(c, tuple(v*.7 for v in hx(col)[:3]), 2); gem(c, 8, -80, 46, T+i, sparkle=False); text(c, n1, 6, 30, 28, CREAM, SERIF); text(c, n2, 6, 68, 34, CREAM, SERIF); text(c, 'itihaaskaar', 6, 130, 22, (1, .85, .55), SERIF, bold=False, it=True)
        stamp(c, T, cue(12, 'mithak')-.1, 640, 420, 'MITHAK', -.12, 96); vig(c)
    else:
        sc(c, (.03, .03, .05)); c.paint(); u = r(T, t13, 2.6); x = lerp(250, 760, u); glow(c, x, 320, 330, (1, .85, .5), .75)
        with at(c, 760, 320, 1): paperlit = clamp(1-abs(x-760)/330); rr(c, -120, -150, 240, 300, 4); sc(c, CREAM, .1+.9*paperlit); c.fill(); text(c, '1628', 0, 20, 82, INK, SERIF, a=.1+.9*paperlit)
        with at(c, x-60, 440, 1, .7): rr(c, -14, 30, 28, 190, 10); fs(c, hx('6b4a2e')); 
        ell(c, x, 330, 142, 142); sc(c, hx('b48a3c')); c.set_line_width(14); c.stroke(); vig(c)
def order1628(c, T, t, k):
    if T < cue(15)-.1:
        cam(c, 1+.1*r(T, TM[14]['s'], 5), 640, 330); s = pic(c, 'throne', 640, 420, 1340, (.17, .26, .83, .66)); dim(c, .22+.3*(1-r(T, TM[14]['s']+1.6, .6))); vig(c, .7); bigyear(c, T, cue(14)-.1, '1628', t1=cue(14, 'badshah'))
        tag(c, T, cue(14, 'shah'), 285, 120, 'SHAH JAHAN', 'Mughal badshah')
    else:
        rays(c, t, '3b1d4d', '472559', 640, 360); q = pop(T, cue(15)-.1)
        def d(c): text(c, 'HUKM', 0, -86, 50, hx('8c2f2f'), SERIF); [text(c, s, 0, -30+i*40, 27, INK, SERIF, a=r(T, cue(15, w), .3)) for i, (s, w) in enumerate((('Ek aisa takht,', 'takht'), ('jaisa duniya ne', 'jaisa'), ('kabhi na dekha ho', 'kabhi')))]; ell(c, 0, 108, 24, 24); fs(c, RED, 2); text(c, 'S', 0, 118, 30, CREAM, SERIF)
        x = lerp(640, 330, r(T, cue(16)-.3, .6)); scroll_(c, x, 310, q*1.12, d)
        u = clamp((T-cue(16))/1.7)
        if T > cue(16)-.1:
            with at(c, 890, 300, pop(T, cue(16)-.1)): 
                ell(c, 0, 0, 170, 170); sc(c, (0, 0, 0), .35); c.fill(); c.new_sub_path(); c.arc(0, 0, 150, -math.pi/2, -math.pi/2+math.tau*u); sc(c, GOLD); c.set_line_width(24); c.stroke(); text(c, str(max(1, math.ceil(u*7))), 0, 44, 170, (1, 1, 1), SERIF); text(c, 'SAAL', 0, 96, 36, GOLD)
        vig(c)
def scale(c, T, t, k):
    grad(c, [(0, '1d3b4a'), (1, '12222c')]); glow(c, 640, 330, 560, (.95, .8, .5), .28); u = r(T, cue(17, 'chaar')-.3, .9); a = .24*u*(1+.12*math.sin((T-cue(17, 'chaar'))*5)*math.exp(-max(0, T-cue(17, 'chaar'))*1.2))-.10*(1-r(T, cue(17, 'taj'), .5))*0
    c.rectangle(632, 150, 16, 420); fs(c, hx('b98b34')); poly(c, [(520, 590), (760, 590), (700, 560), (580, 560)]); fs(c, hx('b98b34'))
    L, R = (640-360*math.cos(a), 170-360*math.sin(a)), (640+360*math.cos(a), 170+360*math.sin(a)); c.move_to(*L); c.line_to(*R); sc(c, INK); c.set_line_width(20); c.stroke_preserve(); sc(c, hx('e0ae48')); c.set_line_width(14); c.stroke(); ell(c, 640, 166, 22, 22); fs(c, hx('e0ae48'))
    for (x, y), w in ((L, 'T'), (R, 'P')):
        y2 = y+250; [(c.move_to(x, y), c.line_to(x+s*130, y2)) for s in (-1, 1)]; sc(c, hx('caa050')); c.set_line_width(3); c.stroke()
        if w == 'T': taj(c, x, y2, .92*pop(T, cue(17, 'taj')-.2)) 
        else: throne2(c, x, y2, .8*pop(T, cue(17)-.1), T)
        c.move_to(x-140, y2); c.curve_to(x-90, y2+44, x+90, y2+44, x+140, y2); c.close_path(); fs(c, hx('b98b34'))
    q = pop(T, cue(17, 'chaar'), .5)
    if q > 0:
        with at(c, 640, 330, q*(1+.03*math.sin(T*4)), -.05): ell(c, 0, 0, 100, 100); fs(c, RED, 5, CREAM); text(c, '4x', 0, 34, 98)
    vig(c); tag(c, T, cue(17, 'taj'), 290, 470, 'TAJ MAHAL', 'kharcha: 1x'); tag(c, T, cue(18, 'kursi'), 1130, 130, 'EK KURSI', 'kharcha: 4x', .03)
def rubies(c, T, t, k):
    rays(c, t, '4a1522', '561a29'); a, b = cue(21, 'mughalon'), cue(22)-.1; x1 = lerp(0, -0, 0)
    for i, (x, col, nm, sb, t0) in enumerate(((370, (.95, .16, .22), 'TIMUR RUBY', 'laal patthar', a), (910, (.8, .92, 1), 'KOHINOOR', 'safed heera', cue(21, 'rangeen')))):
        win = r(T, cue(22, 'laal'), .5); s = pop(T, t0)*(1+(.12 if i == 0 else -.14)*win)
        if s <= 0: continue
        with at(c, x, 335, s): 
            rr(c, -170, -200, 356, 410, 16); sc(c, (0, 0, 0), .35); c.fill(); rr(c, -180, -210, 356, 410, 16); fs(c, hx('f6ecd6') if i else lerp_col((.96, .92, .84), (1, .86, .55), win), 4); gem(c, -2, -60, 88, T, col); text(c, nm if T > (cue(22, 'timur') if i == 0 else 0) else '???', -2, 108, 40, INK, SERIF); text(c, sb, -2, 148, 25, (.45, .3, .25), bold=False)
    q = pop(T, cue(22, 'keemti'))
    if q > 0 and T < cue(22, 'laal'):
        with at(c, 640, 58, q): text(c, 'Sabse keemti kaun?', 0, 10, 50, GOLD, SERIF, shadow=3)
    stamp(c, T, cue(22, 'laal')+.1, 370, 165, 'No. 1', -.14, 52); vig(c)
def lerp_col(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
def delhi(c, T, t, k):
    cam(c, 1.02+.05*k); grad(c, [(0, '35204a'), (.5, 'd8694a'), (.8, 'f7b961'), (1, 'f7b961')]); glow(c, 640, 430, 420, (1, .85, .5), .8); ell(c, 640, 400, 80, 80); sc(c, (1, .93, .72)); c.fill(); city(c, 520, hx('9a4a4a'), 40+t*2, 1.1); c.rectangle(-100, 518, 1500, 80); sc(c, hx('9a4a4a')); c.fill(); city(c, 590, hx('532a40'), t*5+90, 1.25); c.rectangle(-100, 588, 1500, 200); sc(c, hx('2b1628')); c.fill(); dim(c, .45*r(T, cue(24), .6), (.06, .03, .1))
    text(c, 'MUGHAL DILLI', 640, 150, 84, CREAM, SERIF, a=r(T, cue(23, 'mughal'), .5)*(1-r(T, cue(24)-.2, .3)), shadow=4)
    if T > cue(24)-.1:
        for i, (n, v, t0, col) in enumerate((('DILLI', 1, cue(24), 'f0b445'), ('LONDON + PARIS', .68, cue(24, 'london'), '8fb1d6'))):
            u = r(T, t0, .9); y = 200+i*150; text(c, n, 170, y-16, 32, (1, 1, 1), an='l', a=r(T, t0, .3), shadow=2); rr(c, 170, y, max(12, 900*v*u), 62, 8); fs(c, hx(col), 3)
            if i == 0 and u > .5: text(c, '20 LAKH LOG', 200, y+43, 38, INK, an='l')
            if i == 1 and u > .5: text(c, 'usse kam', 200, y+43, 34, INK, an='l')
    if T > cue(25):
        q = r(T, cue(25), .8)
        for i in range(8): x = 160+i*138; e = (.1+.9*r(T, cue(25)+i*.09, .3)); [(ell(c, x+s*17, 545, 12, 7*e, s*.25), sc(c, (1, .85, .3), e), c.fill(), ell(c, x+s*17, 545, 3, 6*e), sc(c, (0, 0, 0)), c.fill()) for s in (-1, 1)]
    vig(c)
M1 = Map(40, 92, 30); M2 = Map(44, 86, 31); M3 = Map(-46, 169, 12, 'parch'); M5 = Map(58, 104, 22.5)
DEL, KAR, LAH, KAB, MASH, SRI, BOM, ISF = (77.2, 28.65), (76.99, 29.69), (74.35, 31.55), (69.2, 34.55), (59.6, 36.3), (74.8, 34.1), (72.85, 18.95), (51.7, 32.65)
def persia(c, T, t, k):
    z = lerp(1.05, 1.75, r(T, cue(26, 'karnal')-1, 3)); x, y = M1.xy(64, 32.5); x2, y2 = M1.xy(74.5, 29.5); u = r(T, cue(26, 'karnal')-1, 3); c.save(); M1.cam(c, z, lerp(x, x2, u), lerp(y, y2, u)); M1.draw(c)
    M1.route(c, T, cue(26, 'nader'), cue(26, 'dilli')-cue(26, 'nader')+.4, [ISF, MASH, (65.7, 31.6), KAB, LAH, KAR, DEL], z, bend=.06); M1.city(c, T, cue(26, 'persia')-.1, *ISF, 'PERSIA', z); M1.city(c, T, cue(26, 'karnal')-.2, *KAR, 'KARNAL', z, an='r', dx=-16, sub='Mughal sena haari'); M1.city(c, T, cue(26, 'dilli')-.3, *DEL, 'DILLI', z, dy=26); c.restore(); vig(c)
    photo(c, T, cue(26, 'badshah'), 'nader', 1100, 250, 240, .04, (.08, 0, .95, .72), 'Nader Shah', (200, 0)); bigyear(c, T, cue(26)-.1, '1739', t1=cue(26, 'badshah')-.1)
def sack(c, T, t, k):
    ts = int(t*12)/12
    if t < 1.6: intertitle(c, 'DILLI, 1739', 'jab shehar jal utha'); film(c, t, T); iris(c, min(1, t/.4)*(1-r(t, 1.3, .3))); return
    u = t-1.6; q = random.Random(ts); c.save(); c.translate(q.uniform(-1.6, 1.6), q.uniform(-1.6, 1.6)); cam(c, 1.03+.07*k); grad(c, [(0, '6b5638'), (.6, 'cdb083'), (1, 'e2caa0')]); glow(c, 640, 480, 480, (1, .88, .6), .5); city(c, 480, hx('8f7750'), 30+ts*3, 1.05); c.rectangle(-100, 478, 1500, 100); sc(c, hx('8f7750')); c.fill(); [smoke(c, x, 420, ts+x, (.22, .17, .11), 9, 1.2, .42) for x in (210, 560, 900, 1130)]
    city(c, 575, hx('4a3a24'), 100+ts*6, 1.2); [flame(c, x, 520-(x*7 % 50), ts*1.0+x, .8) for x in (150, 420, 710, 1010)]; c.rectangle(-100, 570, 1500, 200); sc(c, hx('2e2416')); c.fill()
    for i in range(9): x = -120+i*150+ts*46; person(c, (x % 1500)-120, 640, .62, ts*2+i, sil='1c150c', robe='0', turban='0' if i % 3 else None, veil='0' if i % 3 == 0 else None, arm=(.5*math.sin(ts*6+i), .3), arm2=(.5*math.cos(ts*6+i), .3), child=i % 4 == 3)
    if T > cue(27, 'hukm')-1.2: a = r(T, cue(27, 'hukm')-1.2, .7); person(c, 1040, 700, lerp(1.2, 1.75, a), ts, sil='100b06', robe='0', turban='0', plume=True, arm=(-1.75*a, -.05), arm2=(.2, .5), face=-1)
    c.restore()
    if T > cue(28, 'hazaron')-.1: dim(c, .55*r(T, cue(28)-.1, .5)); text(c, 'HAZARON LOG', 640, 320, 96, (.95, .88, .72), SERIF, a=r(T, cue(28), .5), shadow=4); text(c, 'ginti par itihaaskaar ek mat nahi', 640, 380, 32, (.88, .78, .6), SERIF, bold=False, it=True, a=r(T, cue(28, 'kai'), .5))
    film(c, t, T); iris(c, r(u, 0, .5))
def loot(c, T, t, k):
    if T < cue(30, 'lage'):
        grad(c, [(0, '2a1a12'), (1, '4a2c18')]); glow(c, 640, 420, 560, (1, .75, .3), .55); q = random.Random(4); cam(c, 1.02+.06*t/5)
        for i in range(330): a = q.random(); y = 590-230*a+q.uniform(-6, 6); w = 520*(1-a*.86); x = 640+q.uniform(-w, w); kk = pop(T, TM[29]['s']-.2+a*1.1, .3); rad = 15*kk; ell(c, x, y, rad, rad*.72); fs(c, lerp_col((.80, .56, .16), (1, .85, .4), q.random()), 1.4)
        for i in range(26): x, y = 640+q.uniform(-400, 400), q.uniform(420, 585); gem(c, x, y, 13*pop(T, TM[29]['s']+.6+q.random(), .3), T+i, [(.9, .15, .25), (.1, .7, .45), (.75, .88, 1), (.25, .4, .9)][i % 4], sparkle=False)
        for i in range(14): x = 140+(i*197 % 1000); star(c, x, 340+(i*83 % 240), 22*max(0, math.sin(T*2.4+i*1.7))**6)
        tag(c, T, cue(29, 'khazana')-.3, 640, 110, 'MUGHAL KHAZANA', 'Dilli se Persia'); vig(c)
    else:
        rays(c, t, 'e9b860', 'eec274', 640, 760, 26)
        for i, (n, w, wd, f, kk, x) in enumerate(((700, 'HAATHI', '700', elephant, 1.05, 225), (4000, 'OONT', '4000', camel, 1.2, 640), (12000, 'GHODE', '12000', horse, 1.25, 1055))):
            t0 = cue(30, wd)-.1; q = pop(T, t0)
            if q <= 0: continue
            with at(c, x, 310, q): 
                rr(c, -178, -205, 372, 440, 14); sc(c, (0, 0, 0), .25); c.fill(); rr(c, -186, -213, 372, 440, 14); fs(c, hx('fbf3df'), 4); c.rectangle(-184, 60, 368, 6); sc(c, hx('c58a3c')); c.fill(); f(c, -14, 60, kk, T); v = int(n*r(T, t0+.1, .9)); text(c, f'{v:,}', 0, 142, 78, RED, SERIF); text(c, w, 0, 194, 34, INK)
        vig(c, .3)
def caravan(c, T, t, k):
    if T < cue(32)-.1:
        c.save(); cam(c, 1.02+.05*t/8); grad(c, [(0, '3d2a5c'), (.42, 'c4566a'), (.7, 'f6a65a'), (1, 'f6a65a')]); glow(c, 860, 360, 420, (1, .8, .45), .8); ell(c, 860, 370, 110, 110); sc(c, (1, .9, .62)); c.fill(); dunes(c, 430, 'b8604f', 3, 26, t*5); dunes(c, 485, '8a4348', 6, 22, t*10)
        x = t*34; [camel(c, -120+i*200+x-300, 548+5*math.sin(i), .8, t+i, '3f2230') for i in range(3)]; elephant(c, 480+x-300, 552, 1.0, t, '3b2434', False); throne2(c, 470+x-300, 400, .42, T); [camel(c, 740+i*200+x-300, 548+5*math.sin(i), .8, t+i+5, '3f2230') for i in range(2)]; dunes(c, 575, '4a2434', 9, 14, t*22); c.restore()
        t0 = cue(31, 'kohinoor')-.2; q = r(T, t0, .5)
        if q > 0:   # close-up: the arm band
            c.save(); c.rectangle(W*(1-q)+520*q*0+W*0, 0, W, H); c.clip(); c.save(); c.translate(W*(1-q), 0); s = pic(c, 'nader', 640, 480, 1300, (.05, .30, .98, .85)); dim(c, .12); c.restore(); c.restore()
            if q >= 1: 
                typed(c, T, t0+.5, 60, 90, 'Nader Shah, asli purani painting', 22); b = cue(31, 'baazu')-.2
                circle(c, T, b, 1004, 452, 105, 95, 3, 7); circle(c, T, b+.25, 165, 490, 105, 95, 5, 7); tag(c, T, b+.3, 640, 520, 'BAAZUBAND', 'aise hi baazu par pehna')
        vig(c, .5)
    else:
        grad(c, [(0, '0b1330'), (1, '27345f')]); q = random.Random(2); [(ell(c, q.uniform(0, W), q.uniform(0, 420), 1.6, 1.6), sc(c, (1, 1, 1), .3+.6*abs(math.sin(T+i))), c.fill()) for i in range(110)]
        cam(c, 1+.06*r(T, TM[32]['s'], 12)); m = lambda y, col, a: (poly(c, [(-60, 760), (180, y+190), (330, y+90), (470, y+130), (640, y), (800, y+120), (930, y+70), (1120, y+210), (1340, 760)]), sc(c, hx(col, a)), c.fill()); u = r(T, cue(32, 'koh')-.2, 1); glow(c, 640, 230, 520*u, (.6, .82, 1), .75*u); m(250, '16204a', 1); poly(c, [(640, 250), (560, 330), (610, 318), (640, 350), (680, 312), (722, 336)]); sc(c, (.85, .93, 1), .35+.6*u); c.fill(); gem(c, 640, 190, 62*pop(T, cue(32, 'koh')-.2, .6), T)
        person(c, 250, 610, 1.5, t, 'a5342f', 'c8403a', 'L15100c', 'c79a74', plume=True, arm=(1.0*r(T, cue(32, 'dekh'), .5)+.2, .5), arm2=(.2, .3), talk=cue(32, 'koh') < T < TM[32]['e'])
        a = r(T, cue(32, 'koh'), .5)*(1-r(T, TM[33]['s'], .3)); text(c, 'KOH-I-NOOR', 760, 440, 92, (.93, .97, 1), SERIF, a=a, shadow=4); text(c, 'Roshni ka Pahaad', 760, 500, 40, GOLD, SERIF, it=True, bold=False, a=r(T, cue(32, 'roshni'), .5)*(1-r(T, TM[33]['s'], .3)))
        stamp(c, T, cue(33, 'pakka')-.1, 790, 440, 'KISSA, SABOOT NAHI', -.07, 50); vig(c)
def blood(c, T, t, k):
    c.save(); u = r(T, TM[35]['s']-.2, 1.2); cam(c, lerp(1.28, 1.0, u)*(1+.03*k), lerp(330, 640, u), lerp(300, 350, u)); board(c, 1); a, b, d = (270, 300), (650, 290), (1010, 300)
    photo(c, T, TM[34]['s']-.1, 'nader', *a, 250, -.05, (.05, 0, .98, .75), 'Nader Shah'); t0 = cue(34, 'hatya')
    if T > t0: scrawl(c, T, t0, [(165, 170), (375, 420)], .18, 13); scrawl(c, T, t0+.18, [(375, 170), (165, 420)], .18, 13)
    typed(c, T, cue(34, '1747'), 175, 92, '1747: hatya', 26)
    if T > cue(35, 'pote')-.3:
        q = pop(T, cue(35, 'pote')-.3)
        with at(c, *b, q, .03): c.rectangle(-112, -130, 224, 290); sc(c, (.95, .92, .85)); c.fill(); c.rectangle(-100, -118, 200, 216); sc(c, hx('6d5a48')); c.fill(); c.save(); c.rectangle(-100, -118, 200, 216); c.clip(); person(c, 0, 250, 1.25, 0, sil='2a201a', robe='0', turban='0', plume=True); c.restore(); text(c, 'Pota', 0, 134, 24, INK, SERIF); pin(c, 0, -126)
        string(c, T, cue(35, 'pote')-.4, (270, 165), (650, 164), .4)
    photo(c, T, cue(35, 'ahmad')-.1, 'ahmad', *d, 250, .04, (.06, .03, .94, .8), 'Ahmad Shah Durrani'); 
    if T > cue(35, 'ahmad')-.1: string(c, T, cue(35, 'ahmad')-.2, (650, 164), (1010, 150), .4)
    if T > TM[35]['s']: g = [a, b, d]; v = r(T, cue(35, 'pote')-.2, .7); w = r(T, cue(35, 'ahmad')-.2, .7); x = lerp(lerp(a[0], b[0], v), d[0], w); gem(c, x, 535-40*math.sin(math.pi*(v if w == 0 else w)), 34, T)
    tag(c, T, cue(35, 'afghan'), 1010, 80, 'AFGHAN SAMRAJYA'); c.restore(); vig(c)
def years(c, T, t, k):
    t2 = TM[37]['s']-.1
    if T < t2:
        z = lerp(1.5, 1.8, k); x, y = M2.xy(68.5, 32.2); c.save(); M2.cam(c, z, x, y); M2.draw(c); M2.route(c, T, TM[36]['s'], 2.6, [MASH, (62.2, 34.35), (65.7, 31.6), KAB], z, 26); M2.city(c, T, TM[36]['s']+1.8, *KAB, 'KABUL', z); M2.city(c, T, 0, *DEL, 'DILLI', z, dy=26); M2.city(c, T, 0, *MASH, 'MASHHAD', z); c.restore(); vig(c); tag(c, T, cue(36, 'sattar'), 1030, 130, '~70 SAAL', 'India se bahar'); return
    ts = int(t*12)/12; q = random.Random(ts); c.save(); c.translate(q.uniform(-1.5, 1.5), q.uniform(-1.5, 1.5)); grad(c, [(0, '8a7048'), (.7, 'd9bd8c'), (1, 'a88a5a')]); c.rectangle(-20, 560, 1400, 200); sc(c, hx('4c3a22')); c.fill()
    [(c.rectangle(x-20, 90, 40, 480), sc(c, hx('6e5835')), c.fill()) for x in (90, 1190)]; c.rectangle(-20, 60, 1400, 40); c.fill()
    if T < cue(37, 'baap')-.1:
        g = math.sin(ts*5)*.16; throne2(c, 640, 560, 1.25, 0); dim(c, .12, (.4, .3, .1)); person(c, 330, 610, 1.45, ts, sil='1d150c', robe='0', turban='0', arm=(1.5+g, .1), arm2=(.3, .4)); person(c, 950, 610, 1.45, ts+1, sil='1d150c', robe='0', turban='0', arm=(1.5-g, .1), arm2=(.3, .4), face=-1)
        for s, x in ((1, 440), (-1, 840)): c.move_to(x, 360); c.curve_to(x+s*60, 350, x+s*120, 310-g*200*s, x+s*170, 240-g*260*s); sc(c, hx('1d150c')); c.set_line_width(9); c.stroke()
        if abs(g) > .1: star(c, 640, 262, 60)
    elif T < TM[38]['s']-.1: person(c, 520, 610, 1.6, ts, sil='1d150c', robe='0', turban='0', plume=True, arm=(1.2, .2), arm2=(.2, .2)); person(c, 800, 610, 1.15, ts+1, sil='1d150c', robe='0', turban='0', arm=(.3, 2.4), arm2=(.3, 2.4), face=-1); dim(c, .35*r(T, cue(37, 'andha')-.2, .3))
    else:
        u = (T-TM[38]['s']); n = 5
        for i in range(n): f = clamp(1-abs(u*1.05-i)/1.1, .12, 1); person(c, 160+i*240, 610, 1.3, ts+i, sil='1d150c', robe='0', turban='0', plume=i % 2 == 0, arm=(1.1, 1.0), arm2=(.2, .2)); glow(c, 160+i*240, 330, 180, (1, .95, .75), .5*f)
        x = 160+clamp(u*1.05, 0, 4)*240; c.save(); gem(c, x+80, 360-abs(math.sin(u*1.05*math.pi))*70, 32, T, (.95, .9, .75)); c.restore(); text(c, 'AB AGLA KAUN ?', 640, 200, 84, hx('8c2020'), SERIF, a=r(T, cue(38, 'ab')-.1, .3))
    c.restore(); film(c, t, T); iris(c, r(T, t2, .5))
def shuja(c, T, t, k):
    t1 = TM[40]['s']-.1
    if T < cue(39, 'qaid')-1.0:
        grad(c, [(0, '5c2036'), (1, '2a0f20')]); glow(c, 640, 330, 460, (1, .75, .4), .4); u = r(T, cue(39, 'takht'), .7); throne2(c, 640+720*u, 600, 1.9, T); person(c, 640, 560+40*u, 1.35, t, '2f6b58', 'e4d3a8', 'S1c130e', 'c99a74', plume=True, sad=u > .3, arm=(.3+.7*u, .4), arm2=(.3+.7*u, .4)); tag(c, T, cue(39, 'shah'), 250, 140, 'SHAH SHUJA', 'Durrani raja'); vig(c)
    elif T < t1+.0: jail(c, T, t); tag(c, T, cue(39, 'kashmir'), 260, 110, 'KASHMIR', 'qaid me')
    else:
        rays(c, t, '27405a', '2c4866'); u = r(T, cue(41, 'punjab')-.3, .6); c.save(); c.translate(-170*u, 0)
        person(c, 330, 640, 1.65, t, '8a3b6b', None, None, 'd3a581', veil='d9a4c4', arm=(1.1, .5), arm2=(.2, .3), talk=T < TM[40]['e']); tag(c, T, cue(40, 'wafa'), 330, 100, 'WAFA BEGUM', 'Shah Shuja ki begum')
        def d(c): text(c, 'SAUDA', 0, -100, 42, hx('8c2f2f'), SERIF); text(c, 'Pati ko chhuda lo', 0, -34, 30, INK, SERIF, a=r(T, cue(40, 'mere'), .3)); text(c, '=', 0, 8, 40, RED, a=r(T, cue(40, 'aur')-.1, .3)); text(c, 'Kohinoor tumhara', 0, 52, 30, INK, SERIF, a=r(T, cue(40, 'kohinoor'), .3)); gem(c, 0, 104, 26*pop(T, cue(40, 'kohinoor')), T, sparkle=False)
        scroll_(c, 800, 330, pop(T, cue(40, 'sauda')-.2)*1.12, d); c.restore(); photo(c, T, cue(41, 'punjab')-.2, 'ranjit', 1050, 300, 300, .04, (0, .05, 1, .85), 'Ranjit Singh', (200, 0)); vig(c)
def jail(c, T, t, free=0):
    grad(c, [(0, '2b2f3a'), (1, '14161d')]); q = random.Random(1)
    for i in range(9):
        for j in range(12): c.rectangle(j*120-(i % 2)*60, i*70, 116, 66); sc(c, (.30, .31, .36), .35+.25*q.random()); c.fill()
    c.rectangle(900, 90, 150, 130); sc(c, hx('1d2c55')); c.fill(); ell(c, 990, 140, 22, 22); sc(c, (.95, .93, .8)); c.fill(); poly(c, [(900, 220), (1050, 220), (760, 620), (380, 620)]); sc(c, (.8, .85, 1), .10); c.fill(); [(c.rectangle(900+i*36, 90, 7, 130), sc(c, INK), c.fill()) for i in range(1, 4)]
    c.rectangle(-10, 610, 1300, 120); sc(c, hx('191a20')); c.fill(); person(c, 590, 625, 1.5, t, '2f6b58', 'e4d3a8', 'S1c130e', 'c99a74', sad=not free, arm=(.12, .1), arm2=(.12, .1))
    for i in range(12): x = 60+i*108-free*1300*(1 if i > 5 else 1); c.rectangle(x, -10, 17, 740); sc(c, (.09, .09, .11)); c.fill(); c.rectangle(x+3, -10, 4, 740); sc(c, (.42, .43, .48)); c.fill()
    vig(c, .7)
def kashmir(c, T, t, k):
    if T < cue(42, 'lekin')-.1:
        z = lerp(3.6, 4.2, r(T, TM[42]['s'], 4)); x, y = M2.xy(74.6, 32.7); c.save(); M2.cam(c, z, x, y); M2.draw(c); M2.city(c, T, 0, *LAH, 'LAHORE', z, dy=30); M2.city(c, T, 0, *SRI, 'KASHMIR', z); M2.route(c, T, TM[42]['s'], 1.5, [LAH, SRI], z, bend=.2, col=hx('f0b445')); M2.route(c, T, TM[42]['s']+1.6, 1.5, [SRI, LAH], z, bend=.2); c.restore(); vig(c); tag(c, T, cue(42, 'chhuda')-.3, 250, 130, 'RIHA!', 'Shah Shuja azaad')
    elif T < TM[44]['s']-.1:
        rays(c, t, '6d4b1f', '775424'); person(c, 380, 650, 1.75, t, '2f6b58', 'e4d3a8', 'S1c130e', 'c99a74', arm=(1.0, 1.0+.2*math.sin(t*5)), arm2=(1.0, 1.0-.2*math.sin(t*5)), talk=True)
        for i, (s, t0, x, y) in enumerate((('Kal de denge...', cue(42, 'bahaane'), 800, 140), ('Heera? Kaunsa heera?', cue(42, 'bahaane')+.8, 900, 270), ('Woh to girvi rakha hai!', cue(43, 'girvi')-.2, 850, 420))):
            q = pop(T, t0)
            if q > 0:
                with at(c, x, y, q, (-.03, .02, -.02)[i]): font(c, SERIF, 40); w = tw(c, s)+60; rr(c, -w/2, -46, w, 84, 26); fs(c, (1, 1, 1), 3); poly(c, [(-w/2+30, 34), (-w/2-26, 62), (-w/2+76, 36)]); sc(c, (1, 1, 1)); c.fill(); text(c, s, 0, 10, 40, INK if i < 2 else RED, SERIF)
        vig(c)
    else:
        board(c, 2); glow(c, 640, 320, 420, (.6, .8, 1), .35); g = r(T, cue(44, 'kohinoor')-.2, 1.1); bigyear(c, T, cue(44, 'june')-.1, 'JUNE 1813', y=230, size=130)
        for s, x, rb in ((1, 200, '2f6b58'), (-1, 1080, 'd9942b')): person(c, x, 690, 1.75, t+s, rb, 'e4d3a8' if s > 0 else 'f0e2b8', 'S1c130e' if s > 0 else 'Le9e4d8', 'c99a74' if s > 0 else 'b9855c', plume=True, arm=(1.45, .1), arm2=(.2, .3), face=s, sad=s > 0)
        gem(c, lerp(380, 900, g), 385-70*math.sin(math.pi*g), 46, T); vig(c)
def ranjit(c, T, t, k):
    t3, t4 = TM[47]['s']-.1, TM[49]['s']-.1
    if T < t3:
        cam(c, 1.02+.05*r(T, TM[45]['s'], 8)); board(c, 0); photo(c, T, TM[45]['s']-.1, 'ranjit', 285, 300, 330, -.04, (0, .05, 1, .85), 'Maharaja Ranjit Singh'); gem(c, 850, 310, 120, T, old=True); u = T-TM[45]['s']; x, y = 850+70*math.cos(u*1.3), 310+46*math.sin(u*1.9); c.save(); ell(c, x, y, 104, 104); c.clip(); c.translate(x, y); c.scale(1.7, 1.7); c.translate(-x, -y); sc(c, hx('20303a')); c.paint(); gem(c, 850, 310, 120, T, old=True); c.restore(); c.move_to(x+76, y+76); c.line_to(x+176, y+176); sc(c, hx('5b3a22')); c.set_line_width(26); c.set_line_cap(1); c.stroke(); ell(c, x, y, 106, 106); sc(c, hx('c79a45')); c.set_line_width(14); c.stroke()
        tag(c, T, cue(45, 'do'), 850, 95, '2 DIN KI JAANCH', 'Lahore ke johari'); stamp(c, T, cue(46, 'asli')-.05, 850, 480, 'ASLI', -.12, 90, (.12, .5, .28)); vig(c)
    elif T < t4:
        c.save(); u = r(T, t3, 10); cam(c, 1.04+.1*u, 700, 330); pic(c, 'ranjit_horse', 640, 470, 1330, (.03, .02, .97, .98)); c.restore(); dim(c, .12); vig(c, .7); tag(c, T, cue(47, 'gehna')-.2, 250, 110, 'SIRF GEHNA NAHI'); tag(c, T, cue(48, 'saboot')-.1, 270, 210, 'JEET KA SABOOT', 'Durrani se wapas li zameen', .02); typed(c, T, t3+.6, 40, 545, 'Alfred de Dreux, 1838', 18)
    else:
        grad(c, [(0, '10131f'), (1, '3a1a1a')]); u = r(T, cue(49, 'taaqat')-.3, .5); glow(c, 640, 290, 520, lerp_col((.5, .75, 1), (1, .5, .2), u), .55); gem(c, 640, 270, 130*(1+.1*u), T, lerp_col((.8, .92, 1), (1, .8, .45), u)); text(c, 'KHOOBSURTI', 640, 505, 74, CREAM, SERIF, a=r(T, cue(49, 'khoobsurti'), .3)*(1-u))
        if T > cue(49, 'nahi'): scrawl(c, T, cue(49, 'nahi'), [(400, 482), (880, 478)], .3, 9) if u < .4 else 0
        text(c, 'TAAQAT', 640, 515, 120, GOLD, SERIF, a=u, shadow=5); vig(c)
def lahore1839(c, T, t, k):
    t2 = TM[52]['s']-.1; ts = int(t*12)/12
    if t < 1.5: intertitle(c, 'LAHORE, 1839', 'ek yug ka ant'); film(c, t, T); iris(c, min(1, t/.35)); return
    if T < t2:
        q = random.Random(ts); c.save(); c.translate(q.uniform(-1.5, 1.5), q.uniform(-1.5, 1.5)); grad(c, [(0, '7d6540'), (.7, 'd2b684'), (1, '9a7d50')]); [(c.move_to(x-110, 560), c.line_to(x-110, 260), c.curve_to(x-100, 150, x+100, 150, x+110, 260), c.line_to(x+110, 560), sc(c, hx('b99b69')), c.fill()) for x in (180, 640, 1100)]; c.rectangle(-20, 555, 1400, 200); sc(c, hx('4c3a22')); c.fill(); glow(c, 640, 380, 330, (1, .92, .7), .6); throne2(c, 640, 590, 1.5, 0); dim(c, .1, (.4, .3, .1)); a0 = TM[51]['s']+.2; d = (TM[51]['e']-a0)/4
        for i in range(4):
            u = (T-a0)/d-i
            if 0 < u < 1: a = min(1, u*5)*(1 if u < .7 else (1-u)/.3); c.push_group(); person(c, 640, 575, 1.5, ts+i, sil='1a120a', robe='0', turban='0', plume=i % 2 == 0, arm=(.5, .6), arm2=(.5, .6)); c.pop_group_to_source(); c.paint_with_alpha(a)
            if T > a0+i*d: 
                with at(c, 410+i*154, 130, pop(T, a0+i*d)): text(c, str(i+1), 0, 24, 74, hx('8c2020') if u < 1 else hx('6a5434'), SERIF); 
                if u > .8: scrawl(c, T, a0+(i+.8)*d, [(380+i*154, 160), (440+i*154, 90)], .15, 8)
        c.restore(); film(c, t, T); iris(c, r(t, 1.5, .5))
    else:
        cam(c, 1.02+.05*r(T, t2, 6)); board(c, 1); photo(c, T, t2, 'duleep', 390, 300, 330, -.04, (.05, .1, .95, .9), 'Duleep Singh, 1845'); photo(c, T, cue(52, 'rani')-.1, 'jindan', 890, 295, 320, .04, (.12, .03, .95, .8), 'Rani Jindan'); 
        if T > cue(52, 'rani'): string(c, T, cue(52, 'rani')+.2, (382, 97), (898, 103), .5)
        vig(c)
def company(c, T, t, k):
    if T < TM[54]['s']-.1:
        z = 1.02+.1*k; c.save(); M5.cam(c, z, 700, 330); M5.draw(c); u = r(T, TM[53]['s']-.1, 3.4); c.save(); M5.cliplnd(c)
        for lo, la, rad in ((87.5, 23.5, 260), (79.5, 13.1, 230), (74, 19, 190), (80.5, 26.6, 190)): X, Y = M5.xy(lo, la); g = cairo.RadialGradient(X, Y, 0, X, Y, rad*u+1); g.add_color_stop_rgba(0, .78, .14, .14, .6); g.add_color_stop_rgba(.8, .78, .14, .14, .45); g.add_color_stop_rgba(1, .78, .14, .14, 0); c.set_source(g); c.arc(X, Y, rad*u+1, 0, 6.3); c.fill()
        c.restore(); X, Y = M5.xy(*LAH); glow(c, X, Y, 110, (.98, .78, .3), .8); M5.city(c, T, 0, *LAH, 'PUNJAB', z, dy=-16); M5.city(c, T, TM[53]['s'], 88.4, 22.6, 'CALCUTTA', z); M5.city(c, T, TM[53]['s']+.5, 80.3, 13.1, 'MADRAS', z); M5.city(c, T, TM[53]['s']+1, *BOM, 'BOMBAY', z, an='r', dx=-14); gem(c, X-36, Y-20, 24*pop(T, cue(53, 'kohinoor')-.1), T); c.restore(); vig(c); tag(c, T, TM[53]['s'], 1030, 110, 'EAST INDIA COMPANY', 'badhta hua kabza')
    else:
        ts = int(t*12)/12
        if T < cue(54, 'rani')-.1:
            grad(c, [(0, '6b5638'), (.6, 'cdb083'), (1, 'e2caa0')]); [smoke(c, x, 520, ts+x, (.3, .24, .16), 8, 1.3, .5) for x in (300, 640, 960)]; c.rectangle(0, 560, W, 200); sc(c, hx('3a2d1b')); c.fill()
            for i in range(5): person(c, 90+i*92+ts*14, 600+(i % 2)*22, .95, ts*2+i, sil='1a120a', robe='0', turban='0', arm=(1.5, 0), arm2=(.4, .5)); c.move_to(170+i*92+ts*14, 425+(i % 2)*22); c.line_to(250+i*92+ts*14, 392+(i % 2)*22); sc(c, hx('1a120a')); c.set_line_width(6); c.stroke()
            for i in range(5): x = 1190-i*92-ts*14; person(c, x, 600+(i % 2)*22, .95, ts*2+i, sil='2a1d10', robe='0', coat=True, arm=(1.5, 0), arm2=(1.2, .3), face=-1); c.rectangle(x-14, 352+(i % 2)*22, 28, 30); sc(c, hx('2a1d10')); c.fill(); c.move_to(x-20, 432+(i % 2)*22); c.line_to(x-130, 424+(i % 2)*22); c.set_line_width(6); c.stroke(); 
            if int(ts*3) % 2 == 0: star(c, 740+(int(ts*3)*37 % 200), 420, 34)
            film(c, t, T); text(c, '2 JUNG', 640, 190, 110, hx('8c2020'), SERIF, a=r(T, TM[54]['s'], .3)); stamp(c, T, cue(54, 'haari')-.1, 640, 290, 'HAAR', -.1, 66)
        else:
            t3 = cue(54, 'rani')-.1; board(c, 1); g = r(T, cue(54, 'bete')-.1, 1); photo(c, T, t3, 'jindan', 420-120*g, 300, 310, -.04, (.12, .03, .95, .8), 'Rani Jindan'); photo(c, T, t3, 'duleep', 860+120*g, 300, 310, .04, (.05, .1, .95, .9), 'Duleep Singh')
            if g < .15: string(c, T, t3, (413, 113), (867, 108), .3)
            else: [scrawl(c, 99, 0, p, 1, 3.2) for p in ([(413-120*g, 113), (470-120*g, 170), (480-120*g, 230)], [(867+120*g, 108), (815+120*g, 170), (800+120*g, 220)])]
            for i in range(6): a = r(T, cue(54, 'qaid')+i*.05, .2); x = 420-120*g-150+i*60; c.rectangle(x-6, 60, 12, 480*a); sc(c, (.10, .10, .12)); c.fill(); c.rectangle(x-4, 60, 3, 480*a); sc(c, (.45, .46, .5)); c.fill()
            vig(c)
def table1849(c, T, t, k):
    ts = int(t*12)/12; q = random.Random(ts); c.save(); c.translate(q.uniform(-1.5, 1.5), q.uniform(-1.5, 1.5)); cam(c, 1.03+.12*k, 640, 380); grad(c, [(0, '4e3e26'), (.7, 'bfa273'), (1, '8a6d43')]); poly(c, [(560, -20), (720, -20), (900, 560), (380, 560)]); sc(c, (1, .95, .8), .22); c.fill()
    for i, x in enumerate((130, 290, 990, 1150)): person(c, x, 600, 1.85, ts+i, sil='1a120a', robe='0', coat=True, arm=(.2, .2), arm2=(.2, .2), face=1 if x < 640 else -1)
    person(c, 640, 565, 1.1, ts, 'c89a45', 'e2c27c', None, 'b98d62', child=True, plume=True, arm=(.9, .9), arm2=(.4, .9), sad=True, sash='7a5a2a'); poly(c, [(270, 470), (1010, 470), (1100, 545), (180, 545)]); fs(c, hx('5a4226'), 3); c.rectangle(180, 545, 920, 190); fs(c, hx('3f2e19'), 3); p = r(T, cue(55, 'kaagaz')-.3, .7)
    if p > 0: y = 500; x = lerp(1000, 660, p); poly(c, [(x-80, y-20), (x+70, y-20), (x+90, y+26), (x-100, y+26)]); fs(c, (.97, .93, .80), 2); [(c.move_to(x-66+j*-3, y-10+j*9), c.line_to(x+58+j*3, y-10+j*9), sc(c, INK, .5), c.set_line_width(2), c.stroke()) for j in range(4)]
    c.restore(); dim(c, .08, (.4, .3, .1)); film(c, t, T); bigyear(c, T, TM[55]['s'], '1849', y=122, size=105, t1=cue(55, 'das')-.1); iris(c, r(t, 0, .5))
def treaty(c, T, t, k):
    t2, t3 = TM[57]['s']-.1, TM[58]['s']-.1
    if T < t2:
        z = 1+.32*r(T, cue(56, 'lahore'), 3); cam(c, z, 640, 330); board(c, 1); paper(c, T, 0, 640, 350, 800, 600, -.015, 0)
        text(c, 'TREATY OF LAHORE, 1849', 640, 128, 38, INK, SERIF)
        for i, s in enumerate(('"...the gem called the Koh-i-Noor', '...shall be surrendered', 'by the Maharajah of Lahore', 'to the Queen of England."')): text(c, s, 640, 218+i*62, 38, INK, SERIF, bold=False, it=True, a=r(T, TM[56]['s']+i*.35, .4))
        circle(c, T, cue(56, 'saunpenge')-1.1, 838, 206, 125, 36, 2, 6); typed(c, T, cue(56, 'saunpenge')-.6, 640, 480, 'surrendered = saunpna', 24, 'c'); vig(c, .5)
    elif T < t3:
        board(c, 0); u = r(T, t2, 6); cam(c, 1.02+.05*u); photo(c, T, t2, 'receipt', 290, 285, 370, -.03, (.48, .02, 1, .82), 'Kohinoor ki raseed, 1851 ki copy'); photo(c, T, cue(57, 'bachche')-.2, 'duleep_dalhousie', 960, 290, 330, .04, (.04, .28, .96, .92), 'Duleep Singh aur Dalhousie'); stamp(c, T, cue(57, 'raj' if 'raj ' in TM[57]['t'] else 'raaj')-.1, 640, 210, 'RAAJ GAYA', -.08, 40); stamp(c, T, cue(57, 'heera')-.1, 640, 330, 'HEERA GAYA', .05, 40); vig(c)
    else:
        rays(c, t, '3b1430', '451938')
        for x, s, t0, col in ((370, 'TOHFA ?', cue(58, 'tohfa')-.1, 'd8a23c'), (910, 'YA KUCH AUR ?', cue(58, 'kuch')-.2, 'b22f2f')):
            q = pop(T, t0)
            if q > 0:
                with at(c, x, 310, q, -.03 if x < 640 else .03): rr(c, -236, -122, 480, 254, 18); sc(c, (0, 0, 0), .35); c.fill(); rr(c, -244, -132, 480, 254, 18); fs(c, hx(col), 5, CREAM); text(c, s, -4, 20, 58, (1, 1, 1), SERIF, shadow=3)
        text(c, 'Aap bataiye', 640, 110, 56, CREAM, SERIF, a=r(T, t3, .4)); vig(c)
def dalhousie(c, T, t, k):
    grad(c, [(0, '0c1430'), (.6, '2a3a6a'), (1, '4a5a88')]); q = random.Random(2); [(ell(c, q.uniform(0, W), q.uniform(0, 330), 1.6, 1.6), sc(c, (1, 1, 1), .3+.6*abs(math.sin(T+i))), c.fill()) for i in range(90)]; glow(c, 980, 140, 190, (.85, .9, 1), .5); ell(c, 980, 140, 46, 46); sc(c, (.96, .95, .86)); c.fill(); dunes(c, 420, '24305a', 3, 40, t*8); dunes(c, 480, '1a2346', 7, 28, t*22)
    for i in range(7): x = (i*260-t*90) % 1800-200; poly(c, [(x, 520), (x+34, 330), (x+68, 520)]); sc(c, hx('131a36')); c.fill()
    c.rectangle(0, 545, W, 200); sc(c, hx('0e142b')); c.fill(); [horse(c, x, 600+y, s, t*1.2+x, col, dict(robe=rb, coat=ct, turban=tb, arm=(1.0, .4), arm2=(1.0, .4), skin=sk)) for x, y, s, col, rb, ct, tb, sk in ((250, -14, 1.35, '2f2018', '7a2d2d', False, 'd9c79a', 'a5744e'), (1010, -14, 1.35, '2f2018', '3c5a48', False, 'd98a3a', 'a5744e'), (630, 14, 1.75, '6b442c', '26304f', True, None, 'e6bd9c'))]
    t0 = cue(59, 'kapde')-.1; T < t0 and tag(c, T, cue(59, 'lord')-.2, 640, 110, 'LORD DALHOUSIE', 'Governor General'); p = r(T, t0, .35)
    if p > 0:
        dim(c, .55*p); 
        with at(c, 640, 330, back(p)): 
            ell(c, 0, 0, 232, 232); fs(c, hx('26304f'), 8, CREAM); c.save(); ell(c, 0, 0, 228, 228); c.clip(); rr(c, -260, -62, 520, 124, 10); fs(c, hx('d9c9a0'), 4); [(c.move_to(-250+i*26, s*46), c.line_to(-238+i*26, s*46)) for i in range(21) for s in (-1, 1)]; sc(c, hx('7a5f38')); c.set_line_width(4); c.stroke(); u = r(T, cue(59, 'sil')-.2, .8); gem(c, 0, 0, 56, T); rr(c, -80, -56, 160*u, 112, 8); sc(c, hx('cdbb8c'), .93); c.fill(); c.restore()
    vig(c)
def ship(c, x, y, k, t, face=1):
    with at(c, x, y+3*math.sin(t*2), k*face, .04*math.sin(t*1.6), k):
        for mx, h in ((-46, 110), (0, 132), (48, 104)): c.rectangle(mx-2.5, -h, 5, h); sc(c, hx('3a2416')); c.fill(); [(c.move_to(mx-22+j*3, -h+12+j*34), c.curve_to(mx+10, -h+16+j*34, mx+10, -h+34+j*34, mx-24+j*2, -h+40+j*34), c.line_to(mx+24, -h+40+j*34), c.curve_to(mx+34, -h+30+j*34, mx+32, -h+20+j*34, mx+20, -h+12+j*34), c.close_path(), fs(c, (.95, .92, .84), 1.6)) for j in range(2)]
        c.rectangle(18, -58, 13, 50); fs(c, INK, 1); [(ell(c, 20-i*20-(t*20 % 20), -70-i*9, 8+i*4, 6+i*3), sc(c, (.3, .3, .3), .4-.08*i), c.fill()) for i in range(4)]
        c.move_to(-90, -14); c.line_to(100, -14); c.curve_to(88, 10, 70, 22, 50, 24); c.line_to(-62, 24); c.curve_to(-80, 18, -88, 4, -90, -14); fs(c, hx('4a2c1a'), 2.5); c.move_to(-84, 0); c.line_to(90, 0); sc(c, CREAM); c.set_line_width(5); c.stroke()
def medea(c, T, t, k):
    u = r(T, TM[60]['s'], 8.6); z = lerp(1.35, 1.02, r(T, TM[60]['s'], 4)); z = lerp(2.0, 1.0, r(T, TM[60]['s']+.8, 2.6)); a = M3.xy(*BOM); c.save(); M3.cam(c, z, *a); M3.draw(c)
    pts = [BOM, (66, 0), (57.5, -20.2), (34, -33), (18, -36.2), (4, -20), (-12, 0), (-21, 17), (-14, 38), (-6, 49), (-1.1, 50.6)]; h = M3.route(c, T, TM[60]['s']+.2, cue(60, 'july')-TM[60]['s']+.8, pts, z, bend=.05); M3.city(c, T, 0, *BOM, 'BOMBAY', z, sub='April 1850'); M3.city(c, T, cue(60, 'july'), -1.1, 50.8, 'ENGLAND', z, 62, -2, sub='July 1850'); h2 = pts; ship(c, h[0], h[1]-8, .62/z*1.2, T, -1); c.restore(); vig(c, .5)
    tag(c, T, cue(60, 'hms')-.1, 1080, 600-70, 'HMS MEDEA', 'jahaaz'); 
    if T > cue(60, 'rani')-.2: 
        q = pop(T, cue(60, 'rani')-.2)
        with at(c, 1060, 210, q): ell(c, 0, 0, 140, 140); fs(c, hx('2b1b45'), 6, GOLD); crown(c, 0, 20, .85, T, stone=False); gem(c, 0, 78, 32, T); text(c, 'RANI VICTORIA', 0, 176, 28, INK, SERIF)
def expo(c, T, t, k):
    t2, t3 = TM[62]['s']-.1, TM[63]['s']-.1
    if T < t2: c.save(); cam(c, 1.02+.12*r(T, TM[61]['s'], 6), 640, 350); pic(c, 'crystal', 640, 410, 1340, (.03, .05, .98, .97)); c.restore(); vig(c, .6); bigyear(c, T, TM[61]['s']-.1, '1851', t1=cue(61, 'great')-.1); tag(c, T, cue(61, 'great'), 270, 110, 'GREAT EXHIBITION', 'Crystal Palace, London'); tag(c, T, cue(61, 'kohinoor')-.1, 1010, 110, 'KOHINOOR DEKHNA HAI!', None, .03)
    elif T < t3:
        grad(c, [(0, '4a5468'), (1, '2c3342')]); rr(c, 540, 330, 200, 270, 6); fs(c, hx('3a2438'), 3); rr(c, 555, 160, 170, 172, 4); sc(c, (.8, .9, 1), .18); c.fill_preserve(); sc(c, (.8, .9, 1), .7); c.set_line_width(3); c.stroke(); gem(c, 640, 268, 44, T, (.62, .66, .70), old=True, sparkle=False)
        for i, x in enumerate((110, 260, 410, 880, 1030, 1180)): person(c, x, 660, 1.45, t+i, ['5b2f3f', '2d3f52', '4b4a2e', '3d2f55', '513526', '2b4a44'][i], coat=i % 2 == 0, veil=None if i % 2 == 0 else 'd8cdb8', skin='e8c3a4', sad=True, face=1 if x < 640 else -1, seed=i)
        q = pop(T, cue(62, 'niraash')-.1); 
        if q > 0: [text(c, '...', x+20, 260, 60, CREAM) for x in (110, 410, 1030)]
        vig(c)
    else:
        board(c, 1); u = back((T-t3)/.6, 1.1)
        with at(c, 640, 330, .4+.6*u, -.03+3*(1-clamp(u))):
            rr(c, -330, -270, 680, 560, 2); sc(c, (0, 0, 0), .4); c.fill(); c.rectangle(-340, -280, 680, 560); sc(c, (.92, .89, .80)); c.fill(); text(c, 'AKHBAAR KI RAI', 0, -218, 50, INK, SERIF); text(c, 'The Times, London, June 1851', 0, -178, 24, INK, SERIF, bold=False, it=True); [(c.move_to(-310, y), c.line_to(310, y)) for y in (-162, -157)]; sc(c, INK); c.set_line_width(2); c.stroke()
            for i, s in enumerate(('"...it is anything but', 'a piece of common glass"')): text(c, s, 0, -96+i*56, 44, INK, SERIF)
            [(c.move_to(-300+cx*210, 10+j*20), c.line_to(-300+cx*210+(180 if j % 5 != 4 else 110), 10+j*20)) for cx in range(3) for j in range(12)]; sc(c, INK, .3); c.set_line_width(5); c.stroke()
        k2 = cue(63, 'kaanch')-.2; scrawl(c, T, k2, [(418, 306), (640, 300), (880, 298)], .4, 8); tag(c, T, k2+.2, 1050, 510, 'AAM KAANCH ?', None, .05); vig(c)
def crowns(c, T, t, k):
    cam(c, 1.02+.05*k); board(c, 2); D = [(260, 'Queen Alexandra', cue(67, 'ek')), (640, 'Queen Mary', cue(67, 'british')), (1020, 'Queen Mother', cue(67, '1937')-.1)]; g = [r(T, D[1][2], .6), r(T, D[2][2], .6)]
    for i, (x, n, t0) in enumerate(D):
        q = pop(T, t0-.1)
        if q > 0:
            with at(c, x, 310, q, (-.04, .02, .04)[i]): rr(c, -150, -190, 312, 400, 6); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -160, -200, 312, 400, 6); fs(c, CREAM, 3); crown(c, -4, 30, 1.12, T, stone=False, cap=((.45, .12, .2), (.25, .2, .45), (.35, .13, .42))[i]); text(c, n, -4, 118, 31, INK, SERIF); text(c, ('No. 1', 'No. 2', '1937 se')[i], -4, 160, 28, RED, SERIF); pin(c, -4, -194)
    x = lerp(lerp(256, 636, g[0]), 1016, g[1]); 
    if T > D[0][2]: gem(c, x, 295-90*math.sin(math.pi*(g[0] if g[1] == 0 else g[1])), 25, T)
    if T > D[2][2]+1: circle(c, T, D[2][2]+1, 1018, 469, 84, 25, 4, 6)
    vig(c)
def court(c, T, t, k):
    grad(c, [(0, '23384a'), (1, '101c28')]); 
    with at(c, 640, 600, 1.25): 
        rr(c, -330, -30, 660, 40, 3); fs(c, hx('8a6a4e')); [(rr(c, x-13, -190, 26, 160, 3), fs(c, hx('b08a66'))) for x in range(-270, 271, 90)]; rr(c, -310, -216, 620, 28, 3); fs(c, hx('9b7656')); dome(c, 0, -216, 210, 150, hx('a88260')); 
    dim(c, .42, (.05, .08, .13)); a, b = TM[68]['s'], TM[69]['s']; u = r(T, b-.1, .5)
    def card(x, y, q, rot, head, l1, l2, col):
        if q <= 0: return
        with at(c, x, y, q, rot): rr(c, -262, -152, 540, 320, 12); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -272, -162, 540, 320, 12); fs(c, CREAM, 4); rr(c, -272, -162, 540, 74, 12); fs(c, hx(col), 4); text(c, head, -2, -110, 42, (1, 1, 1), SERIF); text(c, l1, -2, -8, 45, INK, SERIF); text(c, l2, -2, 60, 45, INK, SERIF)
    card(lerp(640, 330, u), 300, pop(T, a-.05), -.03, '2016 · SUPREME COURT', '"Na churaya gaya,', 'na zabardasti liya"', '2e4a8c'); 
    if T > cue(69, 'hungama'): [(star(c, 640+q*math.cos(i), 300+q*.6*math.sin(i), 26*(1-r(T, b, .8)))) for i in range(9) for q in (330*r(T, b, .6),)]
    card(950, 330, pop(T, cue(69, 'agle')-.1), .03, 'AGLE HI DIN', '"Wapas laane ki', 'koshish karenge"', 'b2452f'); vig(c, .4)
def camilla(c, T, t, k):
    grad(c, [(0, '1b1030'), (1, '3c1d3a')]); glow(c, 640, 300, 520, (.9, .75, .5), .35); cam(c, 1.02+.06*k); q = random.Random(6)
    for i in range(60): x, y = q.uniform(0, W), (q.uniform(0, H)+t*q.uniform(20, 50)) % H; c.save(); c.translate(x, y); c.rotate(t*2+i); c.rectangle(-4, -2, 8, 4); sc(c, hx(['e8c25a', 'd8d8e8', 'b03a4a'][i % 3]), .7); c.fill(); c.restore()
    c.move_to(420, 480); c.curve_to(520, 420, 760, 420, 860, 480); c.curve_to(880, 560, 400, 560, 420, 480); fs(c, hx('7a1f35'), 3); a = cue(70, 'nahi')-.4; crown(c, 640, 440, 1.75, T, stone=False); gem(c, 640, 370, 24, T, sparkle=False)
    bigyear(c, T, TM[70]['s']-.1, '2023', 640, 150, 100); g0 = cue(70, 'kohinoor')-.3; tag(c, T, g0-.6, 300, 330, 'DOOSRA TAAJ', 'Queen Mary wala', -.05); gem(c, 1010, 330, 62*pop(T, g0), T); text(c, 'KOHINOOR', 1010, 450, 34, CREAM, SERIF, a=r(T, g0, .3))
    if T > a: scrawl(c, T, a, [(930, 250), (1090, 410)], .18, 12); scrawl(c, T, a+.18, [(1090, 250), (930, 410)], .18, 12); vig(c)
def route(c, T, t, k):
    P5 = [(DEL, 'DILLI', cue(71, 'dilli')), (MASH, 'PERSIA', cue(71, 'persia')), (KAB, 'AFGHANISTAN', cue(71, 'afghanistan')), (LAH, 'LAHORE', cue(71, 'lahore')), ((-0.1, 51.5), 'LONDON', cue(71, 'london'))]
    global M4
    c.save(); u = r(T, cue(71, 'london')-.5, 1.2); z = lerp(2.9, 1.04, u); a = M4.xy(68, 32.5); M4.cam(c, z, lerp(a[0], 640, u), lerp(a[1], 360, u)); M4.draw(c)
    for i in range(4): M4.route(c, T, P5[i+1][2]-.45, .6 if i < 3 else 1.1, [P5[i][0], P5[i+1][0]], z, bend=(.14, .22, -.25, .16)[i])
    off = [(14, 30, 'l'), (0, 36, 'c'), (-8, 38, 'r'), (18, 4, 'l'), (0, 36, 'c')]
    for (p, n, t0), (dx, dy, an) in zip(P5, off): M4.city(c, T, t0-.1, *p, n if (z > 2 or n in ('LONDON', 'LAHORE', 'DILLI')) else '', z, dx, dy, an)
    i = max([j for j in range(5) if T >= P5[j][2]-.1] or [0]); g = r(T, P5[i][2]-.35, .5 if i < 4 else 1); A = M4.xy(*P5[max(0, i-1)][0]); B = M4.xy(*P5[i][0]); gem(c, lerp(A[0], B[0], g), lerp(A[1], B[1], g)-34/z, 26/z, T); c.restore(); vig(c, .6)
    if T > TM[72]['s']: dim(c, .5*r(T, TM[72]['s'], .5)); text(c, 'TAAQAT BADLI', 640, 270, 84, CREAM, SERIF, a=r(T, cue(72, 'taaqat')-.1, .4), shadow=4); text(c, 'HEERA HAATH BADALTA GAYA', 640, 380, 62, GOLD, SERIF, a=r(T, cue(72, 'heera')-.1, .4), shadow=4)
M4 = Map(-12, 92, 39)
# ---------- overlays on the 3D shots
def d3_room(c, T, t, k): typed(c, T, .5, 60, 90, 'Tower of London', 26); dim(c, 1-r(T, 0, .8))
def d3_throne(c, T, t, k): tag(c, T, cue(19)-.1, 230, 110, 'MOR WALA TAKHT', 'Takht-e-Taus'); tag(c, T, cue(20, 'kohinoor')-.1, 1040, 200, 'KOHINOOR', 'mor ke sar me', .04)
def d3_cut(c, T, t, k):
    tag(c, T, cue(64, 'prince')-.1, 220, 110, 'PRINCE ALBERT', '1852 me tarashwaya'); a, b = cue(65)-.1, cue(65, 'lagbhag'); q = pop(T, a)
    if q > 0:
        v = lerp(186, 105.6, r(T, b-1.2, 1.4))
        with at(c, 1060, 150, q): rr(c, -160, -84, 320, 168, 14); sc(c, (.02, .04, .1), .75); c.fill_preserve(); sc(c, GOLD); c.set_line_width(4); c.stroke(); text(c, f'{v:.0f}' if v > 185.5 else f'{v:.1f}', 0, 18, 92, (1, 1, 1), SERIF); text(c, 'CARAT', 0, 60, 30, GOLD)
    stamp(c, T, cue(66, 'mit')-.1, 640, 480, 'HAMESHA KE LIYE MIT GAYA', -.05, 46)
def d3_end(c, T, t, k):
    a = r(T, cue(74, 'shraap'), .6)*(1-r(T, cue(75)-.3, .4)); text(c, 'SHRAAP', 330, 220, 86, RED, SERIF, a=a*(1-.75*r(T, cue(74, 'laalach')-.1, .4)), shadow=4); text(c, 'LAALACH', 950, 220, 86, GOLD, SERIF, a=r(T, cue(74, 'laalach')-.1, .5)*(1-r(T, cue(75)-.3, .4)), shadow=4)
    q = pop(T, cue(75, 'kohinoor')-.1)
    if q > 0:
        dim(c, .45*r(T, cue(75, 'kohinoor')-.1, .5))
        with at(c, 640, 290, q): text(c, 'KOHINOOR KAHAN HONA CHAHIYE ?', 0, -90, 54, CREAM, SERIF, shadow=3); [(rr(c, -520+i*265, -30, 245, 76, 38), fs(c, hx(col), 3, CREAM), text(c, n, -397+i*265, 20, 30)) for i, (n, col) in enumerate((('INDIA', 'd8782f'), ('PAKISTAN', '2f7d4f'), ('AFGHANISTAN', '55606e'), ('BRITAIN', '2e4a8c')))]; text(c, 'COMMENT ME LIKHIYE', 0, 130, 40, GOLD, a=r(T, cue(75, 'comment')-.1, .4), shadow=3)
    dim(c, r(T, 451.4, 1.4))
