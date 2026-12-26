"""One function per scene: fn(c, T, t, k)  T = film time, t = scene time, k = 0..1 through the scene."""
from sets import *
import sets
WM, FL = Map(-125, 45, 40), Map(-103, -88, 50.2); CA, US, PL = '124', '840', '616'
WPG, FLK = (-97.14, 49.90), (-95.32, 49.69)
SY = 'Prateekatmak chitra (animation)'
# ==================== COLD OPEN
def d3_cold(c, T, t, k):
    vig(c, .35); typed(c, T, .4, 70, 80, '20 MAY 1967', 34); typed(c, T, cue(1), 70, 134, 'DOPAHAR 12:15', 26); typed(c, T, cue(3), 70, 182, 'FALCON LAKE, MANITOBA, CANADA', 24); tag(c, T, cue(6, '35')-.05, 980, 150, '35 FOOT CHAUDI', 'chaandi jaisi chamakti') if T < cue(7, 'insaanon')-.1 else None; big(c, T, cue(7, 'insaanon')-.05, 'ANDAR SE AWAAZEIN', 130, 50, (.86, .74, 1), x=880); symb(c, T, .4) if T < cue(6, '35')-.3 else None; dim(c, 1-ez(t/1.6))
def d3_ctouch(c, T, t, k): vig(c, .4)
def d3_cblast(c, T, t, k): vig(c, .4); u = T-cue(12, 'lapet'); dim(c, .5*max(0, 1-abs(u-.1)/.28), (1, .85, .6))
def shirtfire(c, x, y, k, T, a=1, grid=0):
    """burning shirt on the ground"""
    with at(c, x, y, k):
        glow(c, 0, -20, 210, (1, .5, .15), .5*a); ell(c, 0, 6, 120, 16); sc(c, (0, 0, 0), .35); c.fill(); poly(c, [(-96, 0), (-70, -34), (-24, -44), (16, -36), (60, -46), (102, -6), (70, 6), (10, 2), (-50, 8)]); fs(c, hx('5f7da3'), 3); poly(c, [(-30, -10), (0, -40), (40, -34), (30, -4)]); sc(c, (.08, .05, .04)); c.fill()
        for i in range(15): u = (T*1.3+i*.618) % 1; x0 = -70+i*10; q = 24*(1-u)*a; ell(c, x0+math.sin(T*7+i)*6, -18-u*95, q*.62, q); sc(c, (1, .35+.45*(1-u), .1), .8*(1-u)); c.fill()
        for i in range(8): u = (T*.4+i/8) % 1; ell(c, math.sin(i*2+T)*30, -80-u*200, 14+40*u, 14+36*u); sc(c, (.2, .2, .22), .28*(1-u)*a); c.fill()
def burnrun(c, T, t, k): c.save(); cam(c, 1.05+.05*k, 640, 420); forest(c, T); rock(c); shirtfire(c, 900, 610-20, 1.15, T); u = r(T, cue(13, 'zameen')-.1, .5); stefan(c, 480, 600, 1.45, T, bare=True, sad=True, arm=(1.3+.4*math.sin(T*8), .6), arm2=(1.2+.4*math.sin(T*7), .7)) if u < .5 else rolled(c, 480+30*math.sin(T*5), 590, 1.4, T); c.restore(); vig(c, .55)
def rolled(c, x, y, k, T):
    with at(c, x, y, k, .05*math.sin(T*5)): ell(c, 0, 4, 130, 14); sc(c, (0, 0, 0), .35); c.fill(); rr(c, 20, -34, 110, 30, 13); fs(c, hx('4d4538')); rr(c, -62, -48, 92, 46, 18); fs(c, hx(SKIN)); ell(c, -86, -32, 27, 25); fs(c, hx(SKIN)); c.move_to(-112, -36); c.curve_to(-112, -66, -66, -66, -68, -40); c.close_path(); fs(c, hx('241a15')); c.move_to(-30, -40); c.line_to(6, -74+8*math.sin(T*9)); sc(c, INK); c.set_line_width(20); c.set_line_cap(1); c.stroke_preserve(); sc(c, hx(SKIN)); c.set_line_width(15); c.stroke()
def mohar(c, T, t, k):
    b = cue(15)-.12; d = cue(16)-.1
    if T < b: c.save(); cam(c, 1.02+.04*t/3, 640, 400); forest(c, T, 'day', t*30, None); stefan(c, 520+t*52, 610, 1.3, T, bare=True, sad=True, arm=(.7+.3*math.sin(T*5), .9), arm2=(.4+.3*math.sin(T*5), .5)); c.restore(); vig(c, .6); symb(c, T, T-t); return
    board(c, 2); glow(c, 400, 300, 420, (.9, .45, .2), .14); u = r(T, d, 1.6); torso(c, 400, 340, 1.65+.02*(T-b), 'irr', r(T, b+.3, 1.4)); 
    if u > 0: torso(c, 920, 356, 1.2, 'grid', u, shirt=True); text(c, 'JALI BANIYAAN', 920, 84, 32, CREAM, a=u)
    text(c, 'PET KE NISHAAN', 400, 40 if 0 else 560, 1, CREAM, a=0); stamp(c, T, cue(17, 'mohar')-.12, 920, 330, 'MOHAR?', -.12, 60); vig(c, .35)
    note(c, T, cue(16, 'jale')-.2, ['May 1967 ke record: pet ke nishaan BE-DHANG the.', 'Barabar jaali baniyaan par thi. Pet par grid wali photo 1968 ki hai.'], y=476)
def skyq(c, T, t, k): c.save(); cam(c, 1.02+.05*k, 640, 330); forest(c, T, 'dusk', 0, (300, 980)); disc(c, 640, 190+6*math.sin(T*1.5), .8, .5, line=None, glow_=.4); c.restore(); dim(c, .35); vig(c, .5); big(c, T, cue(18, 'aasmaan')-.05, 'AASMAAN SE KYA UTRA?', 380, 66, (1, 1, 1)); scrawl(c, T, cue(18, 'nahi')+.25 if cue(18, 'nahi') > T-t else T, [(230, 360), (1050, 356)], .3, 8)
def unsolved(c, T, t, k):
    b = cue(21)-.1; board(c, 0)
    if T < b:
        f = [('police', 'POLICE', lambda c: mountie(c, 0, 95, .95, T)), ('fauj', 'VAYU SENA', lambda c: airman(c, 0, 95, .95, T, seed=2)), ('doctor', 'DOCTOR', lambda c: doctor(c, 0, 95, .95, T, seed=3))]
        for i, (w_, s, g) in enumerate(f): card(c, T, cue(19 if i == 0 else 20, w_)-.1, 270+i*370, 310, 320, 360, s, draw=g)
        symb(c, T, T-t)
    else: c.save(); cam(c, 1+.02*(T-b), 640, 320); folder(c, T, b, 640, 310, 1.35, 'FALCON LAKE', sub='20 May 1967'); c.restore(); stamp(c, T, cue(22, 'unsolved')-.1, 640, 420, 'UNSOLVED?', -.12, 84); note(c, T, cue(22, 'unsolved')+.6, ['"Unsolved" likha hua asli sarkari panna humein nahi mila.', 'Itna pakka hai: jaanch kisi nateeje par nahi pahunchi.'])
def titlecard(c, T, t, k):
    b = cue(24)-.2; c.save(); cam(c, 1.03+.05*k, 640, 380); forest(c, T, 'dawn', t*16, None); stefan(c, 90+t*12, 612, 1.05, T, arm=(.35*math.sin(T*5), .2), arm2=(.35*math.sin(T*5), .2)); jhola(c, 90+t*12, 612, 1.05); c.restore(); vig(c, .5); a = r(T, b, .6); dim(c, .45*a); text(c, 'B A N D   D A R W A Z A', 640, 190, 24, GOLD, a=a)
    with at(c, 640, 330, .96+.02*max(0, T-b)): text(c, 'FALCON LAKE', 0, 0, 132, (1, 1, 1), SERIF, a=a, shadow=5)
    c.rectangle(640-250*a, 364, 500*a, 4); sc(c, RED); c.fill(); text(c, 'Woh aadmi jise "UFO" ne jala diya', 640, 418, 32, CREAM, SERIF, it=True, a=r(T, b+.6, .5))
def jhola(c, x, y, k):
    with at(c, x, y, k): c.move_to(-8, -190); c.line_to(-46, -112); sc(c, hx('4a3a22')); c.set_line_width(6); c.stroke(); rr(c, -78, -124, 50, 54, 8); fs(c, hx('8a7242')); rr(c, -80, -126, 54, 20, 6); fs(c, hx('75602f'))
# ==================== CHAPTER 1
def name(c, T, t, k): board(c, 1); glow(c, 420, 300, 420, WARM, .22); stefan(c, 420, 640, 2.05, T); tag(c, T, cue(25, 'stefan')-.1, 900, 290, 'STEFAN MICHALAK', 'log "Steve" bhi kehte the'); symb(c, T, T-t); chapter(c, T, T-t+.02, 1, 'Ek aam aadmi', 1.5)
def route(c, T, t, k): c.save(); WM.cam(c, 1.5, *(lerp(a, b, ez(t/3)) for a, b in zip(WM.xy(-10, 52), WM.xy(-55, 52)))); WM.draw(c); hilite(c, WM, (PL,), r(T, cue(26, 'poland')-.1, .3), 1.5); hilite(c, WM, (CA,), r(T, cue(26, 'canada')-.1, .4), 1.5); WM.route(c, T, cue(26, 'poland')+.2, 1.3, [(19, 52), WPG], 1.5, bend=-.15); WM.city(c, T, cue(26, 'poland')-.1, 19, 52, 'POLAND', 1.5); WM.city(c, T, cue(26, 'canada')-.1, *WPG, 'CANADA', 1.5, dy=40); c.restore(); vig(c, .5)
def gear(c, x, y, q, an, col='8d99a3', n=10):
    poly(c, [(x+q*(1 if i % 4 in (0, 1) else .8)*math.cos(an+i*math.tau/(n*4)), y+q*(1 if i % 4 in (0, 1) else .8)*math.sin(an+i*math.tau/(n*4))) for i in range(n*4)]); fs(c, hx(col), 3); ell(c, x, y, q*.3, q*.3); fs(c, hx('2b333b'), 3)
def factory(c, T, t, k):
    b = cue(27, 'inland')-.15; d = cue(28)-.1
    if T < b: c.save(); z = 1+.35*ez(t/3); FL.cam(c, z, *FL.xy(-96.4, 49.9)); FL.draw(c); hilite(c, FL, (CA,), .6); FL.city(c, T, T-t+.2, *WPG, 'WINNIPEG', z, sub='Manitoba'); c.restore(); vig(c, .5); return
    c.save(); cam(c, 1.03+.02*(T-b), 640, 370); grad(c, [(0, '241c17'), (.75, '4a382a'), (1, '1f1813')]); [(rr(c, 60+i*250, 70, 150, 130, 4), sc(c, (.95, .82, .55), .34), c.fill(), [(c.rectangle(60+i*250+j*50, 70, 4, 130)) for j in range(4)], sc(c, INK), c.fill()) for i in range(5)]; gear(c, 900, 330, 120, T*.6); gear(c, 1072, 250, 72, -T*1.0+.2, 'b08a4a'); gear(c, 1050, 440, 80, -T*.9, '6d7a85'); c.rectangle(0, 560, W, 200); sc(c, hx('2a221b')); c.fill(); rr(c, 560, 470, 200, 92, 6); fs(c, hx('5b4a38'), 3); stefan(c, 440, 590, 1.6, T, arm=(1.1+.25*math.sin(T*6), .5), robe='4a6078'); wx, wy = 590, 420; c.restore(); vig(c, .55)
    tag(c, T, cue(27, 'inland'), 190, 110, 'INLAND CEMENT', 'industrial mechanic'); 
    if T > d: big(c, T, d, 'UMAR: 50 KE AAS-PAAS', 90, 46, CREAM, x=830)
def threecards(c, T, t, k):
    b = cue(29, 'jiska')-.1; board(c, 2)
    if T < b:
        def fl_(c): poly(c, [(-18, -110), (18, -110), (18, -50), (62, 40), (-62, 40), (-18, -50)]); fs(c, hx('bcd6e2'), 3); poly(c, [(-34, -14), (34, -14), (60, 38), (-60, 38)]); fs(c, hx('5fb08a'), 2)
        def hl(c): c.move_to(-76, 10); c.curve_to(-80, -110, 80, -110, 76, 10); c.close_path(); fs(c, hx('5b6b46'), 3); rr(c, -90, 4, 180, 18, 8); fs(c, hx('4a5939'), 3)
        def wr(c): 
            with at(c, 0, -30, 1, .7): rr(c, -13, -60, 26, 150, 8); fs(c, hx('aab4bc'), 3); ell(c, 0, -72, 36, 34); fs(c, hx('aab4bc'), 3); poly(c, [(-12, -112), (12, -112), (12, -70), (-12, -70)]); sc(c, (.11, .16, .21)); c.fill()
        for i, (w_, s, f) in enumerate((('scientist', 'SCIENTIST', fl_), ('sainik', 'SAINIK', hl), ('aam', 'AAM MAZDOOR', wr))): t0 = cue(29, w_)-.1; card(c, T, t0, 270+i*370, 310, 320, 330, s, draw=f); (cross(c, T, t0+.4, 270+i*370, 290, 95) if i < 2 else circle(c, T, t0+.5, 1010, 300, 190, 190))
    else:
        glow(c, 640, 320, 420, GOLD, .25); q = random.Random(3)
        for i in range(13): p = pop(T, b+.2+i*.07); x, y = 420+q.random()*440, 260+q.random()*200; s = 26+q.random()*40; col = ('e2b53f', 'cfd6dc')[i % 2]; poly(c, [(x+s*p*(.8+.3*math.sin(j*2.3+i))*math.cos(j*1.05), y+s*p*.8*(.8+.3*math.cos(j*3+i))*math.sin(j*1.05)) for j in range(6)]); fs(c, hx(col), 3); star(c, x, y, 20*max(0, math.sin(T*2+i))**6)
        big(c, T, cue(29, 'sonachaandi')-.05, 'SONA-CHAANDI KI KHOJ', 150, 62, GOLD)
def trek(c, T, t, k):
    b = cue(31, 'whiteshell')-.1
    c.save(); cam(c, 1.04, 640, 390); o = t*60; forest(c, T, 'day', o, None, True, 590); stefan(c, 600, 632, 1.35, T, arm=(.5*math.sin(T*5), .2), arm2=(.5*math.sin(T*5), .2)); jhola(c, 600, 632, 1.35); c.restore(); vig(c, .5); tag(c, T, cue(30, 'weekend')-.1, 260, 130, 'HAR KHAALI WEEKEND', None, .02); tag(c, T, b, 1000, 150, 'WHITESHELL', 'provincial park, Manitoba')
def quartz_rock(c, T, a=1, hit=0):
    rock(c, 330, '8f867e'); q = random.Random(8); pts = [(180+i*60, 470+40*math.sin(i*.9)-i*3) for i in range(16)]; scrawl(c, T, T-10, pts, .1, 40, (.93, .92, .90)); scrawl(c, T, T-10, [(x, y+6) for x, y in pts], .1, 12, (.78, .80, .86))
    for i in range(16): x, y = pts[i]; star(c, x+q.random()*30-15, y+q.random()*20-10, 26*max(0, math.sin(T*2.2+i*1.7))**8, a)
def quartz(c, T, t, k): c.save(); cam(c, 1.03+.05*k, 640, 400); forest(c, T, 'day', 0, (0, 1280), True, 330); quartz_rock(c, T); c.restore(); vig(c, .5); tag(c, T, cue(32, 'quartz')-.1, 420, 330, 'QUARTZ', 'safed nas'); tag(c, T, cue(32, 'chaandi')-.1, 880, 330, 'CHAANDI?', 'bas ummeed', .03)
def motelset(c, T, mood='night', lit=1):
    forest(c, T, mood, 0, (150, 1130), True, 560); 
    rr(c, 180, 330, 780, 236, 4); fs(c, hx('6a4a3a' if mood == 'night' else '9a6f55'), 3); poly(c, [(150, 336), (190, 270), (950, 270), (990, 336)]); fs(c, hx('2f2a30' if mood == 'night' else '4d4650'), 3)
    for i in range(4): x = 220+i*186; l = lit if i == 1 else 0; rr(c, x, 390, 74, 62, 4); sc(c, lerp3((.10, .13, .18), (1, .78, .4), l)); c.fill_preserve(); sc(c, INK); c.set_line_width(3); c.stroke(); rr(c, x+92, 384, 58, 180, 3); fs(c, hx('3d5a62'), 3); glow(c, x+36, 420, 130, WARM, .4*l)
    c.rectangle(1040, 210, 10, 350); sc(c, hx('3a3d44')); c.fill(); rr(c, 960, 130, 200, 92, 8); fs(c, hx('1d2836'), 3); n = mood == 'night'; col = (1, .45, .4) if n else (.85, .5, .45); text(c, 'MOTEL', 1060, 180, 42, col); n and glow(c, 1060, 175, 190, (1, .3, .3), .35+.05*math.sin(T*13)); text(c, 'FALCON LAKE', 1060, 207, 17, CREAM)
def motel(c, T, t, k): c.save(); cam(c, 1.03+.07*k, 640, 390); motelset(c, T); c.restore(); vig(c, .6); typed(c, T, cue(33)+.1, 70, 80, '19 MAY 1967, SHUKRAVAAR', 30); typed(c, T, cue(34, 'falcon'), 70, 130, 'EK RAAT PEHLE', 24)
def barset(c, T, talk=None):
    grad(c, [(0, '1d120e'), (.7, '43281b'), (1, '150d0a')]); [(c.rectangle(80, 120+i*110, 1120, 10), sc(c, hx('6b432a')), c.fill()) for i in range(2)]; q = random.Random(4)
    for i in range(38): x = 100+(i % 19)*60; y = 120+(i//19)*110; h = 46+q.random()*30; rr(c, x, y-h, 22, h, 5); sc(c, (*[(.45, .25, .12), (.2, .38, .26), (.5, .42, .2)][i % 3], .8)); c.fill()
    [glow(c, 260+i*380, 60, 280, WARM, .26) for i in range(3)]; talk is not None and person(c, 1010, 690, 1.75, T, robe='e6e0d0', legs='2c2c33', skin='e2b795', seed=9, face=-1, talk=talk, arm=(.9, 1.2)); c.rectangle(0, 470, W, 260); g = cairo.LinearGradient(0, 470, 0, 640); g.add_color_stop_rgb(0, .48, .29, .17); g.add_color_stop_rgb(1, .17, .10, .06); c.set_source(g); c.fill(); c.rectangle(0, 468, W, 7); sc(c, (.9, .65, .4), .6); c.fill()
def bar(c, T, t, k):
    c.save(); cam(c, 1.02+.04*k, 640, 380); barset(c, T, T < cue(36)); a = cue(36, 'beer')-.3; [beer(c, 330+i*150, 545, 1.15*max(.01, pop(T, a+i*.3)), 1-.25*(i == 0), T) for i in range(3)]; c.restore(); vig(c, .6); tag(c, T, cue(35, 'hotel')+.1, 300, 160, 'HOTEL STAFF KA BAYAAN', 'police report, 26 May 1967'); big(c, T, cue(36, 'beer'), 'KUCH BEER', 330, 64, GOLD, x=500)
def remember(c, T, t, k):
    b = cue(38)-.1
    if T < b: board(c, 1); stefan(c, 340, 640, 1.9, T, talk=True); symb(c, T, T-t); quote(c, T, cue(37, 'hosh')-.2, ['"Main hosh', 'me tha."'], 850, 290, 66, GOLD, 'Michalak ka jawab')
    else: c.save(); barset(c, T); c.restore(); dim(c, .4); glow(c, 640, 400, 300, GOLD, .25); beer(c, 640, 520, 1.9, .2, T); vig(c, .7); stamp(c, T, cue(38, 'yaad')-.1, 640, 130, 'YAAD RAKHIYE', -.05, 56); tag(c, T, cue(39, 'khilaf')-.1, 1010, 330, 'SABSE BADI DALEEL', 'uske khilaf')
def clock(c, x, y, q, hh, mm, col=CREAM):
    ell(c, x, y, q, q); fs(c, col, 5); [(c.move_to(x+q*.84*math.sin(i*math.pi/6), y-q*.84*math.cos(i*math.pi/6)), c.line_to(x+q*.93*math.sin(i*math.pi/6), y-q*.93*math.cos(i*math.pi/6))) for i in range(12)]; sc(c, INK); c.set_line_width(5); c.stroke(); a, b = (hh % 12+mm/60)*math.pi/6, mm*math.pi/30; c.set_line_cap(1); c.move_to(x, y); c.line_to(x+q*.5*math.sin(a), y-q*.5*math.cos(a)); c.set_line_width(9); c.stroke(); c.move_to(x, y); c.line_to(x+q*.76*math.sin(b), y-q*.76*math.cos(b)); c.set_line_width(5); c.stroke(); ell(c, x, y, 8, 8); sc(c, RED); c.fill()
def dawnout(c, T, t, k):
    b = cue(41)-.1; c.save(); cam(c, 1.03+.03*k, 640, 390); motelset(c, T, 'dawn', 0)
    x = lerp(560, 1260, clamp((T-cue(40, 'jab'))/7)); stefan(c, x, 625, .98, T, arm=(.5*math.sin(T*6), .2), arm2=(.5*math.sin(T*6), .2)); jhola(c, x, 625, .98); c.restore(); vig(c, .5); q = pop(T, cue(40, '5')-.1)*(1-r(T, b, .4))
    if q > .02:
        with at(c, 250, 180, q): clock(c, 0, 0, 105, 5, 30)
    big(c, T, cue(40, '30')-.1, 'SUBAH 5:30', 190, 54, CREAM, b, x=540)
def policefile(c, T, t, k): c.save(); cam(c, 1+.03*k, 640, 330); board(c, 0); folder(c, T, T-t+.1, 640, 320, 1.4, 'S. MICHALAK', sub='RCMP, Manitoba, 1967'); c.restore(); big(c, T, cue(43, 'ajeeb')-.1, 'SABSE AJEEB POLICE FILE', 84, 52, GOLD)
# ==================== CHAPTER 2
def hammer(c, T, t, k):
    c.save(); cam(c, 1.03+.04*k, 640, 390); forest(c, T, 'day', 0, (200, 1080), True, 540); rock(c, 555); poly(c, [(660, 600), (700, 500), (800, 455), (930, 480), (980, 600)]); fs(c, hx('8f867e'), 3); scrawl(c, T, T-9, [(690, 560), (760, 520), (850, 530), (950, 505)], .1, 16, (.95, .95, .93)); s = math.sin(T*5.2); a = 1.5+.6*s; x, y = 540, 612; stefan(c, x, y, 1.45, T, arm=(a, .3)); L = 1.45
    hx_, hy = x+L*(29+math.sin(a)*46+math.sin(a+.3)*42), y+L*(-180+math.cos(a)*46+math.cos(a+.3)*42)
    with at(c, hx_, hy, L, -a+1.7): c.rectangle(-4, -66, 8, 76); fs(c, hx('8a5c30'), 2); rr(c, -22, -80, 44, 20, 4); fs(c, hx('4d5560'), 2.4)
    if s < -.75: [star(c, 700+random.Random(int(T*9)+i).random()*50, 500+random.Random(int(T*7)+i).random()*50, 22) for i in range(3)]
    c.restore(); vig(c, .45); tag(c, T, cue(45, 'quartz')-.1, 1010, 380, 'QUARTZ KI NAS', None, .02); q = pop(T, cue(46, '12')-.2)
    if q > .02:
        with at(c, 200, 170, q): clock(c, 0, 0, 95, 12, 15)
    big(c, T, cue(46, '15')-.2, '12:15', 188, 54, INK, x=378); chapter(c, T, T-t+.02, 2, 'Aasmaan se kuch utra', 1.5); symb(c, T, T-t+2)
def goose(c, x, y, k, T):
    with at(c, x, y, k):
        f = math.sin(T*11); [(c.move_to(0, 0), c.curve_to(-10, -30*f*s1, -30, -52*f, -52, -40*f), c.curve_to(-30, -20*f, -10, 0, 14, 4), c.close_path(), sc(c, lerp3((.42, .36, .30), (.30, .26, .22), i)), c.fill()) for i, s1 in ((0, 1), (1, .7))]; ell(c, 0, 2, 32, 11, -.05); sc(c, hx('6b5a49')); c.fill(); c.move_to(24, 0); c.curve_to(40, -4, 50, -12, 64, -14); sc(c, hx('1a1716')); c.set_line_width(8); c.set_line_cap(1); c.stroke(); ell(c, 66, -15, 8, 6); c.fill(); poly(c, [(72, -18), (84, -13), (72, -11)]); c.fill(); ell(c, 60, -10, 4, 3); sc(c, (1, 1, 1)); c.fill()
def geese(c, T, t, k):
    b = cue(48)-.1; c.save(); cam(c, 1.04, 640, 380); forest(c, T, 'day', 0, (150, 1130) if T < b else (300, 1280)); rock(c)
    if T < b:
        q = random.Random(5); f = T-cue(47, 'achanak')
        for i in range(12): x0, y0, v = 330+q.random()*620, 560-q.random()*20, 150+q.random()*120; u = max(0, f-q.random()*.7); goose(c, x0+u*v, y0-u*(95+q.random()*70)-u*u*18, .8+.4*q.random(), T+i if u > 0 else 0.13)
    else: stefan(c, 380, 640, 1.75, T, sad=True); glow(c, 1100, 60, 380, (1, .35, .15), .5*r(T, b+.2, 1))
    c.restore(); vig(c, .5); big(c, T, cue(47, 'shor')-.1, 'SHOR!', 150, 76, (1, 1, 1), b)
def statement(c, T, t, k): board(c, 1); paper(c, T, T-t, 640, 310, 560, 480, -.03, 13, 'MICHALAK KA BAYAAN'); tag(c, T, cue(49, 'usi')-.1, 640, 270, 'EKMATRA GAVAAH', 'koi doosra dekhne wala nahi tha', .02); symb(c, T, T-t, 'Panna prateekatmak hai')
def d3_descend(c, T, t, k):
    vig(c, .35); big(c, T, cue(50)-.1, 'USKE KEHNE PAR...', 90, 40, CREAM, cue(50, 'do')-.2); big(c, T, cue(50, 'do')-.1, 'DO LAAL CHEEZEIN', 90, 56, (1, .6, .45), cue(52)-.2)
    a, b, e = cue(52, 'sigaar')-.2, cue(52, 'gol')-.2, cue(53)-.1; q = r(T, a, .3)*(1-r(T, cue(54)-.1, .3))
    if q > 0:
        rr(c, 60, 60, 330, 190, 12); sc(c, (.04, .06, .09), .82*q); c.fill(); u = r(T, b, .8); c.push_group(); c.save(); rr(c, 60, 60, 330, 190, 12); c.clip(); (ell(c, 225, 150, 110, 15), sc(c, (1, .45, .25)), c.fill()) if u < .5 else disc(c, 225, 165, .62, .6); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(q); text(c, 'SIGAAR' if u < .5 else 'TASHTARI' if T < e else 'UPAR GUMBAD', 225, 236, 24, CREAM, a=q)
    tag(c, T, cue(54, 'rang')-.1, 1020, 420, 'RANG BADALTA GAYA') if T < cue(55, 'gayab') else None; big(c, T, cue(55, 'gayab')-.1, 'PEHLI GAYAB', 130, 60, (1, 1, 1), cue(56)-.1); big(c, T, cue(56)-.05, 'LEKIN DOOSRI?', 130, 66, (1, .6, .45), cue(57)-.1); tag(c, T, cue(57, '50')-.1, 1010, 480, '~50 METER DOOR', 'sapaat chattaan par', .02)
def spyplane(c, T, t, k):
    b = cue(59)-.1; d = cue(60)-.1; board(c, 0); stefan(c, 300, 640, 1.9, T); symb(c, T, T-t); big(c, T, cue(58, 'mechanic')-.1, 'MECHANIC', 200, 60, GOLD, b, x=850)
    if T > b:
        q = pop(T, b); [(ell(c, x, y, s*q, s*.85*q), sc(c, (.93, .95, .97)), c.fill()) for x, y, s in ((452, 330, 12), (500, 296, 20))]
        with at(c, 860, 270, q): [(ell(c, math.cos(i*.785)*230, math.sin(i*.785)*110, 120, 86), sc(c, (.93, .95, .97)), c.fill()) for i in range(8)]; ell(c, 0, 0, 270, 130); c.fill()
        if T < d: a = pop(T, b+.2); ell(c, 860, 270, 74*a, 74*a); fs(c, hx('5fae7a'), 4); [(ell(c, 860+s*28*a, 262, 15*a, 22*a, s*.4), sc(c, INK), c.fill()) for s in (-1, 1)]; cross(c, T, cue(59, 'nahi')-.1, 860, 270, 95)
        else:
            a = pop(T, d+.1)
            with at(c, 860, 262, a*1.1, -.04): poly(c, [(-190, 8), (-60, -14), (30, -34), (150, -10), (196, 4), (150, 16), (40, 26), (-60, 22)]); fs(c, hx('2f3742'), 3); poly(c, [(-60, 6), (40, 2), (-30, 92), (-74, 92)]); fs(c, hx('252c36'), 3); poly(c, [(-184, 6), (-206, -48), (-168, -48), (-128, -2)]); fs(c, hx('252c36'), 3); ell(c, 112, -10, 26, 9); fs(c, hx('7fa8c4'), 2); star5(c, 0, 0, 20)
            text(c, 'GUPT', 860, 180, 1, INK, a=0); stamp(c, T, cue(60, 'gupt')-.1, 880, 440, 'TOP SECRET?', -.08, 50); tag(c, T, cue(60, 'america')-.1, 860, 110, 'AMERICA KA PARIKSHAN JAHAZ', None, .01)
def star5(c, x, y, q, col=(1, 1, 1)): poly(c, [(x+q*(1 if i % 2 == 0 else .4)*math.sin(i*math.pi/5), y-q*(1 if i % 2 == 0 else .4)*math.cos(i*math.pi/5)) for i in range(10)]); sc(c, col); c.fill()
def pencil(c, x, y, k=1):
    with at(c, x, y, k, .6): poly(c, [(0, 0), (-9, -24), (9, -24)]); fs(c, hx('e8cfa0'), 2); rr(c, -9, -190, 18, 168, 2); fs(c, hx('d9a02f'), 2); rr(c, -9, -206, 18, 18, 4); fs(c, hx('c96a5a'), 2)
def sketchpaper(c, T, t0, x, y, k, rot=0, dur=4):
    with at(c, x, y, k, rot): rr(c, -330+8, -200+12, 660, 400, 4); sc(c, (0, 0, 0), .35); c.fill(); c.rectangle(-330, -200, 660, 400); sc(c, hx('ece5d2')); c.fill(); u = clamp((T-t0)/dur); c.save(); c.rectangle(-330, -200, 660*u, 400); c.clip(); disc(c, 0, 10, 1.35, line=(.22, .22, .26), lw=2.6); [(c.move_to(-60+i*24, 96), c.line_to(-70+i*24, 130)) for i in range(6)]; sc(c, (.22, .22, .26), .6); c.set_line_width(2.4); c.stroke(); text(c, '35 ft', 0, 170, 26, (.25, .25, .3), SERIF, it=True); c.move_to(-256, 146); c.line_to(256, 146); c.stroke(); c.restore()
    return x+k*(-330+660*u), y+k*(20+60*math.sin(T*9))
def sketch(c, T, t, k): c.save(); cam(c, 1.02+.04*k, 640, 340); board(c, 1); glow(c, 640, 250, 500, WARM, .2); px, py = sketchpaper(c, T, cue(63, 'kagaz'), 640, 310, 1.25, -.03, 3.2); pencil(c, px, py, 1.2) if T > cue(63, 'kagaz')-.5 else None; c.restore(); vig(c, .5); symb(c, T, T-t, 'Drawing prateekatmak hai')
def d3_rock(c, T, t, k): vig(c, .35); tag(c, T, cue(64, 'laal')-.1, 260, 130, 'PEHLE LAAL', None, .02) if T < cue(65) else None; tag(c, T, cue(65, 'stainless')-.1, 280, 130, 'STAINLESS STEEL JAISI', None, .02) if T < cue(66)-.1 else None; [tag(c, T, a, x, y, s, u, ro) if T >= a else None for a, x, y, s, u, ro in ((cue(66, 'baingani')-.1, 250, 120, 'BAINGANI ROSHNI', 'chhedo se', .02), (cue(67)-.1, 1030, 120, 'GARAM HAWA', 'jhoke', -.03), (cue(68)-.1, 250, 250, 'SULFUR KI BADBU', None, -.02), (cue(69, 'hiss')-.1, 1030, 250, '"HISSSS"', None, .03))]
def halfhour(c, T, t, k): board(c, 0); clock(c, 640, 320, 190, 12, 15+30*ez(t/1.4)); vig(c, .5)
def d3_door(c, T, t, k): vig(c, .35); big(c, T, cue(72, 'dabbi')-.1, 'DABBI HUI... LEKIN INSAANI', 100, 48, (.86, .74, 1), cue(73)-.1); bubble(c, T, cue(74, 'kya')-.15, 800, 150, 'Do you need help?', 40, -1, sub='"Kya tumhe madad chahiye?"', t1=cue(74, 'koi')-.1); big(c, T, cue(74, 'koi')-.1, 'KOI JAWAB NAHI', 130, 60, (1, 1, 1))
def langs(c, T, t, k):
    c.save(); cam(c, 1.05, 640, 380); forest(c, T, 'dusk', 0, (300, 1280)); rock(c); disc(c, 1010, 470, .9, 0, .9); c.restore(); dim(c, .32); stefan(c, 260, 640, 1.75, T, talk=T > cue(76)-.1, arm=(1.9, 1.0)); vig(c, .5); b = cue(81)-.1
    if T < cue(76)-.1: big(c, T, cue(75, 'kai')-.1, 'KAI BHASHAEIN', 150, 64, (1, 1, 1), x=760)
    if T < b:
        for i, (l, s, u) in enumerate(((76, 'Вам нужна помощь?', 'RUSSIAN'), (77, 'Brauchen Sie Hilfe?', 'GERMAN'), (78, 'Serve aiuto?', 'ITALIAN'), (79, "Besoin d'aide ?", 'FRENCH'), (80, 'Вам потрібна допомога?', 'UKRAINIAN'))): bubble(c, T, cue(l)-.05, (620, 980, 590, 960, 760)[i], (110, 150, 225, 265, 360)[i], s, 32, -1, sub=u)
    else: big(c, T, b, 'ANDAR KAUN HAI?', 220, 84, (1, 1, 1), x=760)
def silence(c, T, t, k): c.save(); cam(c, 1.1+.04*k, 1010, 440) if 0 else cam(c, 1.3+.05*k, 800, 440); forest(c, T, 'dusk', 0, (300, 1280)); rock(c); disc(c, 800, 470, .9, 0, .9); c.restore(); dim(c, .4); vig(c, .6); big(c, T, cue(82, 'khamoshi')-.1, 'KHAMOSHI', 250, 90, (1, 1, 1))
# ==================== CHAPTER 3
def d3_touch(c, T, t, k):
    vig(c, .35); big(c, T, cue(84, 'kadam')-.1, 'EK KADAM AAGE', 100, 54, (1, 1, 1), cue(86)-.1)
    a = cue(86, '60')-.1
    if a < T < cue(87): n = max(0, 60-int((T-a)*2.4)); text(c, f'00:{n:02d}' if n < 60 else '01:00', 640, 190, 130, (1, .5, .4), MONO, a=r(T, a, .2), shadow=4)
    tag(c, T, cue(88)-.05, 240, 130, 'USKE BAYAAN KE MUTAABIK', None, .02) if T < cue(89, 'dastana')-.1 else None; tag(c, T, cue(89, 'dastana')-.1, 240, 130, 'KAAM WALA DASTANA', None, .02) if cue(89, 'dastana')-.1 < T < cue(90) else None; big(c, T, cue(90, 'pighal')-.1, 'PIGHAL GAYA', 120, 62, (1, .7, .4), cue(91)-.1); chapter(c, T, cue(87)-.1, 3, 'Woh 60 second', 1.4) if T > cue(87)-.1 else None
def d3_turn(c, T, t, k): vig(c, .35)
def gridclose(c, T, t, k):
    c.save(); cam(c, 1.0+.10*k, 640, 320); grad(c, [(0, '8d98a2'), (.5, '6f7a84'), (1, '3c444c')]); [(c.move_to(-50, y), c.curve_to(400, y-26, 880, y-26, 1330, y)) for y in (70, 610)]; sc(c, (.2, .23, .26)); c.set_line_width(7); c.stroke(); hot = r(T, cue(94, 'grid'), 1.2); u = r(T, T-t, 1.2); grille(c, lerp(1500, 640, u), 330, 620, 400, hot=.5*hot); a = cue(94, '9')-.1; b = cue(94, '6')-.1
    if T > a: arrow(c, T, a, (640, 108), (948, 108), (1, 1, 1), 5); arrow(c, T, a, (640, 108), (332, 108), (1, 1, 1), 5); text(c, '9 INCH', 640, 92, 34, (1, 1, 1), shadow=3)
    if T > b: arrow(c, T, b, (980, 330), (980, 134), (1, 1, 1), 5); arrow(c, T, b, (980, 330), (980, 526), (1, 1, 1), 5); text(c, '6 INCH', 1062, 342, 34, (1, 1, 1), shadow=3)
    c.restore(); vig(c, .6)
def d3_blast(c, T, t, k): vig(c, .35); u = T-cue(97); dim(c, .75*max(0, 1-abs(u-.02)/.25), (1, .88, .65)); big(c, T, cue(96, 'jhoka')-.1, 'EK JHOKA', 110, 64, (1, 1, 1), cue(97)-.1); 
def burnshirt(c, T, t, k):
    b = cue(100)-.1; c.save(); cam(c, 1.05+.04*k, 640, 420); forest(c, T); rock(c)
    if T < b:
        stefan(c, 640, 640, 1.9, T, sad=True, arm=(1.9+.5*math.sin(T*9), .5), arm2=(1.9+.5*math.sin(T*8), .5)); glow(c, 640, 380, 260, (1, .5, .15), .5)
        for i in range(26): u = (T*1.5+i*.618) % 1; x0 = 640+(i*37 % 121)-60; q = 34*(1-u); ell(c, x0+math.sin(T*7+i)*7, 440-u*190, q*.6, q); sc(c, (1, .32+.5*(1-u), .08), .8*(1-u)); c.fill()
    else: a = r(T, cue(100, 'aag'), 1.2); shirtfire(c, 820, 605, 1.5, T, 1-.85*a); stefan(c, 460, 625, 1.5, T, bare=True, sad=True, arm=(.9+.3*math.sin(T*10)*(1-a), .3)); 
    c.restore(); vig(c, .55); tag(c, T, cue(99, 'shirt')-.05, 250, 140, 'SHIRT') if T < b else None; tag(c, T, cue(99, 'baniyaan')-.1, 1030, 170, 'BANIYAAN', None, .03) if T < b else None; big(c, T, cue(100, 'aag')-.05, 'AAG BUJHAI', 130, 56, (1, 1, 1)); symb(c, T, T-t)
def d3_takeoff(c, T, t, k): vig(c, .35); big(c, T, cue(102, 'gayab')-.1, 'GAYAB', 200, 84, (1, 1, 1), cue(103)-.1); big(c, T, cue(103, 'akela')-.1, 'AKELA', 180, 64, COLD)
def sick(c, T, t, k):
    c.save(); s = math.sin(T*1.3)*.03; c.translate(640, 360); c.rotate(s); c.scale(1.12, 1.12); c.translate(-640, -360); forest(c, T, 'cold', 20*math.sin(T), (300, 980)); rock(c); stefan(c, 640, 640, 1.9, T, bare=True, sad=True, arm2=(.5, 1.9), arm=(.5, 1.9)); c.restore(); dim(c, .22, (.35, .45, .15)); vig(c, .7)
    [tag(c, T, cue(104, w_)-.1, x, y, s_, None, ro) for w_, x, y, s_, ro in (('ulti', 270, 180, 'ULTI JAISA', -.04), ('tez', 1010, 180, 'TEZ SIR-DARD', .04), ('chakkar', 270, 400, 'CHAKKAR', .03))]; symb(c, T, T-t)
def hwy(c, T, off=0, mood='day'):
    forest(c, T, mood, off*.3, None, True, 470); c.rectangle(0, 470, W, 260); g = cairo.LinearGradient(0, 470, 0, H); g.add_color_stop_rgb(0, .36, .37, .39); g.add_color_stop_rgb(1, .20, .21, .23); c.set_source(g); c.fill(); c.rectangle(0, 470, W, 12); sc(c, hx('9a8f74')); c.fill(); [(c.rectangle((i*170-off) % 1530-150, 600, 88, 8)) for i in range(9)]; sc(c, (.95, .86, .45), .8); c.fill()
def hwysign(c, x, y, k):
    with at(c, x, y, k): c.rectangle(-5, -190, 10, 190); fs(c, hx('7a6a52'), 2); rr(c, -70, -250, 140, 100, 12); fs(c, hx('2f6b45'), 3); text(c, 'TRANS-CANADA', 0, -220, 16, (1, 1, 1)); text(c, '1', 0, -168, 48, (1, 1, 1))
def road(c, T, t, k):
    b = cue(106)-.1; d = cue(107)-.1
    if T < b: c.save(); cam(c, 1.05, 640, 380); forest(c, T, 'day', t*40, None); stefan(c, 500+t*50, 625, 1.35, T, bare=True, sad=True, arm=(.7+.4*math.sin(T*6), .4), arm2=(.4, 1.8)); c.restore(); vig(c, .6); return
    c.save(); cam(c, 1.03+.02*(T-b), 640, 400); cx = lerp(1500, 830, ez((T-cue(107, 'guzar')+.4)/2.4)) if T > cue(107, 'guzar')-.4 else 1700; hwy(c, T); hwysign(c, 250, 480, 1.0); 
    c.save(); c.translate(2*cx, 0); c.scale(-1, 1); car(c, cx, 585, 1.05, T if cx > 832 else 0, flip=True); c.restore(); up = r(T, cue(107, 'haath')-.8, .4); stefan(c, 470, 640, 1.35, T, sad=True, arm=(.3+2.4*up, .2+.25*math.sin(T*8)*up), robe='57606a'); c.restore(); vig(c, .5); typed(c, T, cue(106)+.1, 70, 80, 'DOPAHAR ~3 BAJE', 30); tag(c, T, cue(107, 'rcmp')-.1, 1000, 170, 'RCMP', 'Royal Canadian Mounted Police')
def solotki(c, T, t, k):
    c.save(); cam(c, 1.03+.03*k, 640, 380); hwy(c, T); car(c, 1040, 560, 1.0, 0); mountie(c, 800, 640, 1.6, T, face=-1); stefan(c, 400, 640, 1.6, T, sad=True, talk=T > cue(109, 'mere'), arm=(1.3*r(T, cue(109, 'mere')-.2, .3), .3), robe='57606a'); c.restore(); vig(c, .45); tag(c, T, cue(108, 'constable')-.1, 900, 110, 'CONSTABLE G. A. SOLOTKI', 'Falcon Beach Highway Patrol') if T < cue(109, 'mere')-.1 else None; symb(c, T, T-t) if T > cue(109, 'mere') else None
    bubble(c, T, cue(109, 'mere')-.1, 480, 130, 'Mere paas zyada mat aana!', 38, -1, t1=cue(110)-.1); bubble(c, T, cue(110)-.05, 520, 130, 'Shareer par kuch laga ho sakta hai', 36, -1)
def capburn(c, T, t, k):
    b = cue(112)-.1; board(c, 1)
    if T < b:
        c.save(); cam(c, 1+.03*t, 640, 330)
        with at(c, 640, 360, 3.4): c.move_to(-60, 20); c.curve_to(-66, -60, 60, -62, 62, 18); c.close_path(); fs(c, hx('7b6a4a'), 1.6); c.move_to(40, 14); c.curve_to(80, 12, 104, 22, 108, 32); c.curve_to(80, 34, 60, 30, 34, 26); c.close_path(); fs(c, hx('6a5a3e'), 1.6); c.move_to(-60, 16); c.curve_to(-20, 26, 30, 26, 62, 16); sc(c, INK, .5); c.set_line_width(1.6); c.stroke(); [(ell(c, x, y, a, b_), sc(c, (.10, .06, .04), al), c.fill()) for x, y, a, b_, al in ((6, -16, 20, 13, .5), (8, -15, 13, 9, .8), (-8, -8, 7, 5, .7))]
        c.restore(); circle(c, T, cue(111, 'jala')-.1, 662, 308, 118, 82); tag(c, T, cue(111, 'apni')-.2, 1010, 480, 'KHUD DEKHA', 'constable ne')
    else: paper(c, T, b, 640, 320, 520, 520, -.02, 16, 'RCMP REPORT, 26 MAY 1967'); stamp(c, T, cue(112, 'record')-.1, 640, 330, 'RECORD', -.12, 88); symb(c, T, b, 'Panna prateekatmak hai')
def bus(c, T, t, k):
    b = cue(114)-.1
    if T < b: c.save(); hwy(c, T); car(c, lerp(980, 1700, ez((T-cue(113, 'mana'))/2.2)), 565, 1.0, T, False); stefan(c, 420, 640, 1.6, T, sad=True, robe='57606a', arm=(1.2, .9+.2*math.sin(T*7))); c.restore(); vig(c, .5); big(c, T, cue(113, 'mana')-.15, '"NAHI."', 170, 76, (1, 1, 1)); return
    c.save(); hwy(c, T, (T-b)*430, 'dusk')
    with at(c, 640, 590+math.sin(T*19)*1.3, 1.25): ell(c, 0, 6, 270, 12); sc(c, (0, 0, 0), .35); c.fill(); rr(c, -260, -190, 520, 172, 26); fs(c, hx('b9c3cb'), 3); c.rectangle(-258, -96, 516, 26); sc(c, hx('2f5f9a')); c.fill(); [(rr(c, -236+i*66, -170, 54, 58, 7), fs(c, hx('f2c877' if i in (2, 5) else '34485c'), 2.4)) for i in range(7)]; ell(c, 236, -46, 9, 9); fs(c, hx('fff2c2'), 2); text(c, 'WINNIPEG', -10, -44, 26, hx('2f5f9a')); [(ell(c, x, -16, 32, 32), fs(c, hx('15171b'), 2), ell(c, x, -16, 14, 14), fs(c, hx('b8c0c6'), 2)) for x in (-160, 160)]; ell(c, -236+2*66+27, -140, 11, 14); sc(c, INK); c.fill()
    c.restore(); vig(c, .5)
def hospital(c, T, t, k):
    b = cue(116)-.1; d = cue(117, 'ufo')-.12
    if T < b:
        c.save(); cam(c, 1.02+.03*t/3, 640, 360); grad(c, [(0, '0b1424'), (.7, '22365c'), (1, '101a2c')]); rr(c, 260, 130, 760, 460, 4); fs(c, hx('6b4a44'), 3); [(rr(c, 300+i*92, 170+j*98, 54, 62, 3), fs(c, (1, .8, .45) if (i*3+j*5) % 4 else (.14, .19, .27), 2.4)) for i in range(8) for j in range(3)]; rr(c, 570, 470, 140, 120, 4); fs(c, hx('e8d39a'), 3); c.rectangle(626, 24, 28, 84); c.rectangle(598, 52, 84, 28); sc(c, RED); c.fill(); glow(c, 640, 66, 150, RED, .35); c.rectangle(0, 588, W, 200); sc(c, hx('1a2230')); c.fill(); c.restore(); vig(c, .5); tag(c, T, cue(115, 'misericordia')-.1, 640, 200, 'MISERICORDIA HOSPITAL', 'Winnipeg, usi raat'); stamp(c, T, cue(115, 'firstdegree')-.1, 640, 390, 'FIRST-DEGREE BURNS', -.05, 60)
    elif T < d: c.save(); lab(c, T); rr(c, 160, 470, 460, 60, 10); fs(c, hx('d7e0e4'), 3); doctor(c, 900, 640, 1.7, T, face=-1, talk=T < cue(116, 'to'), arm=(1.1, .8)); stefan(c, 400, 640, 1.7, T, bare=True, hat=False, sad=True, talk=T > cue(117)); c.restore(); vig(c, .5); bubble(c, T, cue(116, 'jala')-.2, 860, 120, 'Kaise jale?', 38, 1, t1=cue(117)-.1); bubble(c, T, cue(117)-.05, 450, 120, '"Jahaz ke exhaust se."', 40, -1); symb(c, T, b)
    else: board(c, 2); big(c, T, d, '"UFO"', 270, 170, (1, 1, 1), f=SERIF); cross(c, T, cue(117, 'nahi')-.1, 640, 220, 130); note(c, T, d+.5, ['Usi din usne constable ko "do spaceship" bataye the (RCMP report).', 'Yaani doctor ko poori baat nahi batayi.'], y=440)
def whisper(c, T, t, k): board(c, 0); headsil(c, 640, 330, 1.7); text(c, 'UFO?', 640, 330, 62, (1, 1, 1), SERIF, a=.6+.3*math.sin(T*3)); [tag(c, T, cue(119, 'koi')-.1+i*.35, x, y, s, None, ro) for i, (x, y, s, ro) in enumerate(((250, 170, '"Jhootha"', -.05), (1030, 190, '"Pagal"', .05), (1010, 420, '"Sharaabi"', -.03)))]; vig(c, .5)
def doorbell(c, T, t, k):
    b = cue(121, 'to')-.1; inside(c, T) 
    if T < b: rr(c, 470, 90, 270, 470, 4); fs(c, hx('5a3a26'), 5); [(rr(c, 500+i*110, 130+j*200, 100, 160, 4), sc(c, (0, 0, 0), .25), c.set_line_width(4), c.stroke()) for i in (0, 1) for j in (0, 1)]; ell(c, 710, 330, 10, 10); fs(c, GOLD, 2); u = T-cue(121, 'ghanti')+.1; ell(c, 860, 300, 26, 26); fs(c, hx('d9c48a'), 3); ell(c, 860, 300, 10, 10); fs(c, RED, 2); [(c.arc(860, 300, 40+i*22+(T*60 % 22), -.7, .7), sc(c, (1, 1, 1), .7-.2*i), c.set_line_width(4), c.stroke()) for i in range(3) if u > 0]; vig(c, .6); typed(c, T, T-t+.2, 70, 80, '2 DIN BAAD', 28); note(c, T, cue(120, 'akhbaar'), ['Record ke mutaabik akhbaar se sampark', 'khud Michalak ne kiya tha.'], y=470)
    else: dim(c, .5); vig(c, .6); big(c, T, b, 'RAAZ AB RAAZ NAHI', 330, 78, (1, 1, 1))
def inside(c, T, lamp=1):
    a = (.42, .30, .21); g = cairo.RadialGradient(640, 330, 60, 640, 330, 800); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *(v*.3 for v in a)); c.set_source(g); c.paint(); [c.rectangle(i*64, 0, 2, 560) for i in range(21)]; sc(c, (0, 0, 0), .16); c.fill(); c.rectangle(0, 560, W, 200); sc(c, hx('2e1f16')); c.fill()
def flag_ca(c, x, y, w): h = w*.5; c.rectangle(x-w/2, y-h/2, w, h); fs(c, (.97, .97, .97), 3); [(c.rectangle(x-w/2+i*w*.75, y-h/2, w*.25, h), sc(c, hx('c8302c')), c.fill()) for i in (0, 1)]; q = w*.0042; P_ = [(0, -46), (8, -30), (18, -35), (14, -10), (28, -22), (31, -14), (44, -16), (38, 0), (43, 4), (20, 22), (22, 30), (2, 27), (2, 46)]; poly(c, [(x+a*q, y+b*q) for a, b in P_]+[(x-a*q, y+b*q) for a, b in P_[::-1]]); sc(c, hx('c8302c')); c.fill()
def flag_us(c, x, y, w):
    h = w*.53; [(c.rectangle(x-w/2, y-h/2+i*h/13, w, h/13+.5), sc(c, hx('b7312f') if i % 2 == 0 else (.97, .97, .97)), c.fill()) for i in range(13)]; c.rectangle(x-w/2, y-h/2, w*.42, h*7/13); sc(c, hx('27406e')); c.fill(); [star5(c, x-w/2+w*.42*(i+.5)/6, y-h/2+h*7/13*(j+.5)/4, w*.018) for i in range(6) for j in range(4)]; c.rectangle(x-w/2, y-h/2, w, h); sc(c, INK); c.set_line_width(3); c.stroke()
def twocountries(c, T, t, k):
    board(c, 0); a = cue(123, 'do')-.1
    for i, (f, s) in enumerate(((flag_ca, 'CANADA'), (flag_us, 'AMERICA'))):
        q = pop(T, a+i*.25)
        if q > 0:
            with at(c, 370+i*540, 270, q): f(c, 0, 0, 400); text(c, s, 0, 160, 38, CREAM)
    big(c, T, cue(122, 'jaanch')-.2, 'JAANCH SHURU', 96, 60, GOLD)
# ==================== CHAPTER 4
def tribune(c, T, t, k):
    b = cue(125)-.1; c.save(); cam(c, 1.0+.05*k, 640, 300); board(c, 1); news_t(c, T, T-t+.1); c.restore(); vig(c, .4); symb(c, T, T-t, 'Akhbaar ka panna prateekatmak hai'); circle(c, T, cue(125, 'drawing')-.3, 455, 420, 190, 88); chapter(c, T, T-t+.02, 4, 'Jab sabne use jhootha kaha', 1.7)
def news_t(c, T, t0):
    def d(c):
        text(c, 'The Winnipeg Tribune', 0, -212, 46, INK, SERIF); c.rectangle(-400, -196, 800, 3); sc(c, INK, .8); c.fill(); text(c, 'MAY 22, 1967', 0, -176, 15, INK, SERIF, bold=False); text(c, '"I was burned by UFO"', 0, -122, 56, INK, SERIF)
        c.rectangle(-390, -96, 430, 300); sc(c, (.72, .69, .60)); c.fill_preserve(); sc(c, INK, .6); c.set_line_width(2); c.stroke(); c.save(); c.rectangle(-390, -96, 430, 300); c.clip(); shade(c, -90, 330, 1.5, 0, '3a362e', arm=(-1.2, -.9), face=1); c.rectangle(-370, 10, 250, 150); sc(c, (.90, .87, .78)); c.fill_preserve(); sc(c, INK); c.stroke(); disc(c, -245, 90, .56, line=INK, lw=4); c.restore()
        for i in range(21): rr(c, 66, -92+i*14, 330-(i*61 % 90)*(i % 5 == 4), 6, 2)
        sc(c, INK, .3); c.fill()
    paper(c, T, t0, 640, 310, 860, 520, -.015, col=(.84, .80, .70), draw=d)
def badge(c, col, s, f=None): poly(c, [(0, -108), (74, -80), (70, 10), (0, 62), (-70, 10), (-74, -80)]); fs(c, hx(col), 4); (f(c) if f else star5(c, 0, -30, 40, GOLD)); text(c, s, 0, 44 if 0 else 24, 20, (1, 1, 1))
def investigators(c, T, t, k):
    board(c, 0); L = [(cue(127)-.1, 'RCMP', 'police', lambda c: badge(c, '8a2f28', '')), (cue(127, 'royal', 1)-.1, 'RCAF', 'vayu sena', lambda c: badge(c, '2f4f86', '', lambda c: (ell(c, 0, -28, 44, 44), fs(c, (.95, .95, .95), 2), flag_leaf(c, 0, -28, .7)))), (cue(127, 'health')-.3, 'HEALTH DEPT', 'Canada', lambda c: badge(c, '2f7a58', '', lambda c: (c.rectangle(-12, -66, 24, 76), c.rectangle(-38, -40, 76, 24), sc(c, (1, 1, 1)), c.fill()))), (cue(128, 'america')-.1, 'CONDON COMMITTEE', 'University of Colorado, America', lambda c: badge(c, '5b4a86', '', lambda c: disc(c, 0, -26, .3)))]
    for i, (t0, s, u, f) in enumerate(L): card(c, T, t0, 180+i*307, 300, 285, 320, None, draw=f); a = r(T, t0+.15, .2); text(c, s, 180+i*307, 412, 27 if len(s) < 13 else 24, (1, 1, 1), a=a); text(c, u, 180+i*307, 440, 17 if len(u) < 25 else 15, COLD, bold=False, a=a)
    big(c, T, cue(126, 'line')-.1, 'JAANCH-KARTAON KI LINE', 86, 46, GOLD); big(c, T, cue(129, 'ufo')-.1, 'UFO reports ki jaanch', 540, 34, CREAM)
def flag_leaf(c, x, y, k): P_ = [(0, -46), (8, -30), (18, -35), (14, -10), (28, -22), (31, -14), (44, -16), (38, 0), (43, 4), (20, 22), (22, 30), (2, 27), (2, 46)]; poly(c, [(x+a*k, y+b*k) for a, b in P_]+[(x-a*k, y+b*k) for a, b in P_[::-1]]); sc(c, hx('c8302c')); c.fill()
def crowdwant(c, T, t, k):
    c.save(); cam(c, 1.03+.05*k, 640, 380); board(c, 2); glow(c, 640, 330, 360, (1, .95, .8), .4); stefan(c, 640, 600, 1.4, T, sad=True, robe='57606a'); [shade(c, x, 690+abs(x-640)*.03, 1.7+.2*(i % 2), T, seed=i, arm=(.95, .5), face=1 if x < 640 else -1) for i, x in enumerate((90, 230, 375, 905, 1050, 1190))]; c.restore(); q = [(260, 250), (1010, 230), (420, 160), (890, 330)]; [glow(c, *q[i], 240, (1, 1, 1), .8*max(0, math.sin(T*2.3+i*1.9))**24) for i in range(4)]; vig(c, .6); big(c, T, cue(130, 'saboot')-.1, 'SHAREER PAR SABOOT', 100, 54, GOLD)
def photo23(c, T, t, k):
    b = cue(132)-.1; board(c, 1)
    if T < b:
        f = cue(131, 'photo')-.1; torso(c, 640, 330, 1.5, 'irr'); u = 1-ez((T-f)/.5)
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): x, y = 640+sx*250, 310+sy*220; c.move_to(x-sx*60, y); c.line_to(x, y); c.line_to(x, y-sy*60)
        sc(c, (1, 1, 1), .9); c.set_line_width(5); c.stroke(); ell(c, 420, 118, 9, 9); sc(c, RED if int(T*2) % 2 else (.4, .1, .1)); c.fill(); text(c, '23 MAY 1967', 850, 126, 24, (1, 1, 1), MONO, an='r'); vig(c, .5); tag(c, T, cue(131, 'niji')-.1, 210, 300, 'NIJI SHODHKARTA', 'J. B. Thompson, APRO', -.03); T > f and dim(c, .9*u, (1, 1, 1))
    else:
        torso(c, 380, 340, 1.75, 'irr'); 
        with at(c, 860, 230, pop(T, cue(133, 'sikke')-.1)): ell(c, 0, 0, 82, 82); fs(c, hx('c9d0d6'), 4); ell(c, 0, 0, 68, 68); sc(c, INK, .4); c.set_line_width(3); c.stroke(); text(c, '$1', 0, 18, 54, (.3, .33, .37), SERIF)
        text(c, 'SIKKE KE AAKAAR KE', 860, 356, 34, CREAM, a=r(T, cue(133, 'sikke'))); circle(c, T, cue(133, 'sikke')+.2, 407+18, 340-91, 44, 40); big(c, T, cue(133, 'bedhang')-.1, 'BE-DHANG', 440, 74, RED, x=860); symb(c, T, b); note(c, T, cue(133, 'jale'), ['"several round and irregular shaped burns', 'the size of a silver dollar"'], y=476, lab='RECORD')
def onefoot(c, T, t, k):
    b = cue(136)-.1; board(c, 0); torso(c, 380, 340, 1.75, 'irr'); glow(c, 380, 320, 240, (1, .25, .12), .30+.06*math.sin(T*3)); a = cue(135, 'ek')-.1; symb(c, T, T-t)
    if T > a: arrow(c, T, a, (380, 480), (216, 480), (1, 1, 1), 5); arrow(c, T, a, (380, 480), (544, 480), (1, 1, 1), 5); text(c, '~1 FOOT', 380, 466, 34, (1, 1, 1), shadow=3)
    tag(c, T, cue(134, 'rcmp')-.05, 880, 130, 'RCMP REPORT', None, .02); quote(c, T, cue(136, 'bahut')-.2, ['"an exceptionally', 'severe sunburn"'], 890, 280, 54, (1, 1, 1), 'jaise bahut tez dhoop se jala ho'); big(c, T, cue(136, 'sirf')-.1, 'LEKIN EK HI JAGAH PAR', 520, 36, GOLD, x=890)
def weight(c, T, t, k): board(c, 2); u = ez((T-cue(137, '13')+.4)/1.2); rr(c, 380, 420, 520, 90, 18); fs(c, hx('aeb8c0'), 4); ell(c, 640, 300, 170, 150); fs(c, hx('efe9d8'), 5); [(c.move_to(640+150*math.sin(a), 300-130*math.cos(a)), c.line_to(640+132*math.sin(a), 300-114*math.cos(a))) for a in [i*.26-1.56 for i in range(13)]]; sc(c, INK); c.set_line_width(4); c.stroke(); a = .9-1.3*u; c.move_to(640, 310); c.line_to(640+120*math.sin(a), 310-104*math.cos(a)); sc(c, RED); c.set_line_width(7); c.stroke(); vig(c, .4); big(c, T, cue(137, '13')-.1, '-13 POUND', 330, 58, (1, .5, .42), x=250); tag(c, T, cue(137, 'teen')-.05, 1040, 160, '3 DIN ME', 'uske bayaan par', .03)
def headok(c, T, t, k): board(c, 1); headsil(c, 400, 330, 1.5); q = r(T, cue(138, 'dimaagi')-.1, .6); [scrawl(c, T, cue(138, 'dimaagi')+i*.12, [(385+i*10+36*math.cos(a), 270+i*8+44*math.sin(a+i)) for a in [j*.5 for j in range(9)]], .6, 5, COLD) for i in range(4)]; tag(c, T, cue(138, 'doctor')-.1, 890, 210, 'FAMILY DOCTOR', None, .02); a = cue(138, 'theek')-.2; scrawl(c, T, a, [(790, 350), (860, 420), (1000, 290)], .35, 18, (.35, .75, .45)); big(c, T, a, 'BILKUL THEEK', 500, 48, (.55, .9, .65), x=890); vig(c, .4)
def labitems(c, T, t, k):
    b = cue(140)-.1; c.save(); cam(c, 1.02+.03*k, 640, 370); lab(c, T); q = pop(T, cue(139, 'topi')-.1)
    with at(c, 260, 500, 1.6*max(.01, q)): c.move_to(-52, 0); c.curve_to(-56, -70, 52, -70, 54, 0); c.close_path(); fs(c, hx('7b6a4a'), 2.4); rr(c, 30, -8, 62, 12, 6); fs(c, hx('5f5138'), 2.2); ell(c, 4, -34, 18, 12); sc(c, (.08, .05, .04)); c.fill()
    q = pop(T, cue(139, 'chashme')-.1)
    with at(c, 560, 470, 1.6*max(.01, q)): [(ell(c, s*36, 0+4*(s > 0), 30, 24, s*.12), fs(c, hx('3e4f3f'), 6, INK)) for s in (-1, 1)]; c.move_to(20, 24); c.curve_to(24, 50, 34, 50, 34, 26); c.move_to(48, 26); c.curve_to(52, 42, 58, 40, 58, 22); sc(c, INK); c.set_line_width(7); c.stroke()
    q = pop(T, cue(139, 'jali', 1)-.1)
    if q > 0: torso(c, 880, 400, .85*q, 'grid', 1, shirt=True)
    c.restore(); vig(c, .45); q = r(T, b, .4); q and geiger(c, 1130, 440, .95*max(.01, pop(T, b)), 0, T); big(c, T, cue(140, 'nahi')-.3, 'KAPDON PAR RADIATION: ZERO', 130, 52, (.55, .9, .65))
def thermal(c, T, t, k):
    b = cue(142)-.1; d = cue(143)-.1
    if T < b: c.save(); cam(c, 1.03, 640, 370); lab(c, T); doctor(c, 640, 640, 1.7, T, talk=True, arm=(1.0, .7)); c.restore(); vig(c, .5); tag(c, T, cue(141, 'radiation')-.1, 960, 160, 'RADIATION VISHESHAGYA', 'ek aur hospital', .02); symb(c, T, T-t)
    elif T < d:
        board(c, 0); 
        for i, (w_, s, col, y, n) in enumerate((('garam', 'GARAM CHEEZ SE JALAN', (1, .6, .3), 210, 1), ('radiation', 'RADIATION KA ASAR', COLD, 380, 0))):
            a = r(T, cue(142, w_)-.1, .3); x = 230
            if a: rr(c, 170, y-70, 940, 130, 14); sc(c, (.08, .12, .17), .9*a); c.fill(); (shirtfire(c, 260, y+34, .34, T) if n else rad(c, 260, y-5, 44, a=a)); text(c, s, 350, y+12, 44, col, an='l', a=a); (scrawl(c, T, cue(142, w_)+.3, [(985, y-6), (1015, y+24), (1065, y-36)], .3, 14, (.35, .75, .45)) if n else cross(c, T, cue(142, 'nahi')-.1, 1025, y-4, 32))
    else: c.save(); lab(c, T); shade(c, 640, 560, 1.75, 0, '4d86a8'); y = 160+((T-d)*170) % 400; c.rectangle(480, y, 320, 5); sc(c, (.6, 1, .8)); c.fill(); glow(c, 640, y, 170, (.4, 1, .7), .28); rr(c, 440, 110, 400, 460, 14); sc(c, (.7, .85, .95), .7); c.set_line_width(6); c.stroke(); c.restore(); vig(c, .5); tag(c, T, d+.1, 230, 180, 'EK HAFTE BAAD', 'poore shareer ki jaanch', -.02); stamp(c, T, cue(143, 'saaf')-.1, 1010, 330, 'SAAF', -.12, 76, (.25, .6, .38))
def turnpoint(c, T, t, k): board(c, 1); c.move_to(250, 520); c.curve_to(560, 500, 640, 420, 640, 330); sc(c, CREAM, .7); c.set_line_width(26); c.stroke(); arrow(c, T, T-t+.1, (640, 330), (930, 180), RED, 26, .7); arrow(c, T, T-t+.05, (640, 330), (400, 170), (.35, .45, .5), 18, .4); vig(c, .5); big(c, T, T-t+.5, 'JAANCH KA MOD', 90, 54, GOLD)
def helisearch(c, T, t, k):
    c.save(); o = t*46; cam(c, 1.03, 640, 370); forest(c, T, 'cold', o, None, True, 560); x, y = 640+80*math.sin(T*.5), 210+16*math.sin(T*1.1); g = cairo.LinearGradient(0, y, 0, 600); g.add_color_stop_rgba(0, 1, 1, .85, .42); g.add_color_stop_rgba(1, 1, 1, .85, .05); a = 70*math.sin(T*.9); poly(c, [(x-10, y+50), (x+10, y+50), (x+150+a, 620), (x-130+a, 620)]); c.set_source(g); c.fill(); heli(c, x, y, 1.25, T); [mountie(c, 170+i*330-(t*14), 660, .95, T, seed=i, arm=(.5*math.sin(T*4+i), .2), arm2=(.5*math.sin(T*4+i), .2)) for i in range(4)]; c.restore(); vig(c, .5); typed(c, T, T-t+.3, 70, 80, '25 MAY 1967', 28); big(c, T, cue(145, 'chhan')-.2, 'POORA ILAAKA CHHAN MARA', 66, 44, (1, 1, 1), x=850)
def found(c, T, t, k):
    b = cue(148)-.1
    if T < b:
        board(c, 0)
        def jh(c): jhola(c, 120, 260, 2.2)
        def sw(c): poly(c, [(-110, -20), (60, -50), (60, 10), (-110, 0)]); fs(c, hx('b1a08c'), 3); [(poly(c, [(-108+i*14, 0-(-i*.8)), (-101+i*14, 12+i*.8), (-94+i*14, 1+i*.8)]), sc(c, hx('b1a08c')), c.fill()) for i in range(12)]; rr(c, 56, -66, 60, 88, 16); fs(c, hx('7a4a2a'), 3)
        def ch(c): poly(c, [(-120, 30), (-90, -20), (-20, -36), (60, -30), (118, 30)]); fs(c, hx('8f867e'), 3); disc(c, 0, -60, .5, line=(1, 1, 1), lw=4)
        L = [(cue(146, 'jhola')-.1, 'JHOLA', jh, 1), (cue(146, 'aari')-.2, 'PURANI AARI', sw, 1), (cue(147, 'chattaan')-.1, 'CHATTAAN', ch, 0)]
        for i, (t0, s, f, y) in enumerate(L): card(c, T, t0, 270+i*370, 310, 330, 330, s, draw=f); (scrawl(c, T, t0+.5, [(330+i*370, 200), (355+i*370, 228), (400+i*370, 172)], .3, 13, (.35, .75, .45)) if y else cross(c, T, cue(147, 'nahi')-.05, 1010, 290, 100))
    else:
        c.save(); cam(c, 1.04, 640, 380); forest(c, T, 'cold', 0, (200, 1080), True, 570); stefan(c, 640, 640, 1.4, T, robe='57606a', sad=True, arm=(1.5+.5*math.sin(T*2), .2)); mountie(c, 420, 640, 1.4, T, seed=2); airman(c, 880, 640, 1.4, T, face=-1, seed=3); c.restore(); vig(c, .5); typed(c, T, b+.1, 70, 80, '1 JUNE 1967', 28); big(c, T, cue(148, 'nahi')-.4, 'JAGAH PHIR NAHI MILI', 180, 62, (1, .6, .5))
def beerproof(c, T, t, k):
    c.save(); barset(c, T, True); [beer(c, 130+i*125, 560, 1.15*max(.01, pop(T, cue(150, 'kai')-.2+i*.13)), .12, T) for i in range(6)]; c.restore(); dim(c, .15); vig(c, .6); tag(c, T, cue(149, 'hotel')-.05, 640, 90, 'HOTEL STAFF NE POLICE KO BATAYA', None, .0); big(c, T, cue(150, 'kai')-.1, 'KAI BEER', 250, 84, GOLD, x=430); note(c, T, cue(150, 'kai')+.4, ['Constable ko woh hangover me laga, par sharab ki badbu nahi aayi.'], y=290, lab='RECORD')
def truthq(c, T, t, k):
    board(c, 2); b = cue(153)-.1; x = 640; c.rectangle(x-5, 170, 10, 330); fs(c, hx('b99a5a'), 3); poly(c, [(x-110, 510), (x+110, 510), (x+70, 484), (x-70, 484)]); fs(c, hx('b99a5a'), 3); an = .20*math.sin(T*1.5)*(1 if T > b else .5)
    with at(c, x, 178, 1, an): rr(c, -330, -7, 660, 14, 7); fs(c, hx('d9b968'), 3)
    for s, w_, l, col in ((-1, 'sach', 'SACH', (.55, .9, .65)), (1, 'nasha', 'NASHA / KALPANA', (1, .6, .5))):
        px, py = x+s*320*math.cos(an), 178+s*320*math.sin(an); [(c.move_to(px, py), c.line_to(px+q, py+150)) for q in (-90, 90)]; sc(c, (.8, .7, .45)); c.set_line_width(3); c.stroke(); c.move_to(px-104, py+150); c.curve_to(px-80, py+205, px+80, py+205, px+104, py+150); c.close_path(); fs(c, hx('b99a5a'), 3); a = pop(T, cue(153, w_)-.1); a > 0 and text(c, l, px, py+250, 36*a, col)
        if s < 0: a > 0 and stefan(c, px, py+158, .55, T)
        else: a > 0 and beer(c, px, py+156, .8, .4, T)
    vig(c, .45); big(c, T, cue(152, 'sawaal')-.1, 'EK HI SAWAAL', 100, 54, CREAM)
def sneak(c, T, t, k):
    b = cue(155)-.1; d = cue(157)-.1; c.save(); cam(c, 1.05+.03*k, 640, 380); forest(c, T, 'dusk', t*30 if T < d else (d-(T-t))*30, None if T < d else (200, 1080), True, 575)
    if T >= d: rock(c, 575); c.save(); c.set_dash([12, 9]); ell(c, 760, 632, 210, 26); sc(c, (1, .95, .8), .8); c.set_line_width(4); c.stroke(); c.restore()
    x = 480+min(T, d)*0; stefan(c, 520, 640, 1.35, T, robe='3d4a5a', arm=(.5*math.sin(T*5)*(T < d)+(1.5 if T >= d else 0), .2)); person(c, 370, 640, 1.35, T, robe='5a4a3a', legs='3a3d44', skin='e2b795', seed=3, arm=(.5*math.sin(T*5+1)*(T < d), .2)); jhola(c, 520, 640, 1.35); c.restore(); vig(c, .55); stamp(c, T, cue(155, 'mana')-.1, 930, 170, 'MANA HAI', -.08, 54) if T < cue(156)-.1 else None; tag(c, T, cue(156, 'saathi')-.1, 250, 200, 'SAATHI: GERALD HART', None, .02) if T < d else None; big(c, T, cue(157, 'mil')-.15, 'JAGAH MIL GAYI', 170, 76, (.55, .9, .65)); symb(c, T, b)
    note(c, T, b+.4, ['26 June ko usne khabar di; gaya tha usse pehle weekend me.'], d, y=26)
def samples(c, T, t, k):
    board(c, 1)
    def tp(c): ell(c, 0, -30, 66, 66); fs(c, hx('9aa5ae'), 4); ell(c, 0, -30, 26, 26); fs(c, hx('2a333c'), 3); c.rectangle(40, 14, 80, 18); fs(c, hx('c3ccd2'), 3)
    def mt(c): rr(c, -52, -90, 104, 120, 10); sc(c, (.8, .9, 1), .25); c.fill(); poly(c, [(-50, 28), (-50, -26), (-20, -40), (16, -30), (50, -44), (50, 28)]); sc(c, hx('6b4a30')); c.fill(); rr(c, -52, -90, 104, 120, 10); sc(c, (.9, .95, 1), .8); c.set_line_width(4); c.stroke(); rr(c, -58, -108, 116, 22, 5); fs(c, hx('b9c2c9'), 3)
    def sh(c): poly(c, [(-90, 10), (-60, -70), (0, -96), (50, -66), (90, -76), (76, 14), (20, 34)]); fs(c, hx('5f7da3'), 3); [(ell(c, x, y, 17, 13), sc(c, (.09, .06, .04)), c.fill()) for x, y in ((-30, -30), (30, -46), (44, 4), (-10, 14))]
    for i, (t0, s, f) in enumerate(((cue(158, 'jali')-.1, 'JALI SHIRT', sh), (cue(159, 'steel')-.1, 'STEEL TAPE', tp), (cue(159, 'mitti')-.1, 'MITTI', mt))): card(c, T, t0, 270+i*370, 310, 330, 330, s, draw=f)
def radioactive(c, T, t, k):
    b = cue(161, 'radioactive')-.15; c.save(); s = 3*r(T, b, .2)*(1-r(T, b+.7, .5)); c.translate(math.sin(T*50)*s, math.cos(T*47)*s); lab(c, T); v = r(T, cue(160, 'report')-.2, 2.2); 
    with at(c, 380, 505, 1.6): rr(c, -52, -120, 104, 120, 10); sc(c, (.8, .9, 1), .2); c.fill(); poly(c, [(-50, -2), (-50, -56), (-20, -70), (16, -60), (50, -74), (50, -2)]); sc(c, hx('6b4a30')); c.fill(); rr(c, -52, -120, 104, 120, 10); sc(c, (.9, .95, 1), .8); c.set_line_width(4); c.stroke()
    glow(c, 380, 420, 260, (.6, 1, .3), .4*v); geiger(c, 850, 340, 1.7, v, T); c.restore(); vig(c, .5); stamp(c, T, b, 640, 150, 'HIGHLY RADIOACTIVE', -.05, 66)
def housescan(c, T, t, k):
    c.save(); cam(c, 1.03+.04*k, 640, 380); grad(c, [(0, '3a4a60'), (.7, '9aa6ae'), (1, '55606a')]); poly(c, [(330, 260), (640, 90), (950, 260)]); fs(c, hx('5a3a34'), 4); rr(c, 370, 258, 540, 320, 3); fs(c, hx('c9bfa8'), 4); [(rr(c, x, 320, 110, 100, 4), fs(c, hx('f0cf88'), 4), c.move_to(x+55, 320), c.line_to(x+55, 420), c.stroke()) for x in (420, 750)]; rr(c, 590, 400, 104, 178, 3); fs(c, hx('6b3f2c'), 4); c.rectangle(0, 578, W, 200); sc(c, hx('55653f')); c.fill(); y = 110+((T*150) % 460); c.rectangle(340, y, 600, 4); sc(c, (.6, 1, .5), .9); c.fill(); glow(c, 640, y, 300, (.5, 1, .4), .16); [(person(c, x, 650, 1.35, T, robe='e8e4d0', legs='d8d4c0', skin='e2b795', face=f, seed=i, arm=(1.4+.2*math.sin(T*3+i), .1))) for i, (x, f) in enumerate(((240, 1), (1040, -1)))]; [geiger(c, x, 520, .35, .5, T) for x in (330, 950)]; c.restore(); vig(c, .5); big(c, T, cue(162, 'scan')-.2, 'POORA GHAR SCAN', 90, 50, (1, 1, 1)); stamp(c, T, cue(162, 'zabt')-.1, 640, 470, 'MITTI ZABT', -.08, 60)
def crevice(c, T, t, k):
    b = cue(164)-.1; d = cue(165)-.1; e = cue(166)-.1
    if T < b: c.save(); cam(c, 1.04+.03*t/5, 640, 380); forest(c, T, 'cold', 0, (250, 1030), True, 560); rock(c, 575); person(c, 560, 640, 1.6, T, robe='d8d4c0', legs='6a6f76', skin='e2b795', arm=(1.2, .3)); geiger(c, 690, 560, .42, .1, T); c.restore(); vig(c, .5); typed(c, T, T-t+.2, 70, 80, '28 JULY 1967', 28); tag(c, T, cue(163, 'stuart')-.1, 900, 200, 'STUART HUNT', 'radiation visheshagya'); symb(c, T, T-t); return
    c.save(); z = 1.5-.5*r(T, d-.2, .9); cam(c, z, 640, 330); sc(c, hx('55703c')); c.paint(); q = random.Random(5); [(ell(c, q.random()*W*1.2-120, q.random()*H*1.2-70, 30+q.random()*70, 20+q.random()*50, q.random()*3), sc(c, hx(('4a6634', '66824a', '5d7a41')[i % 3]), .7), c.fill()) for i in range(170)]; ell(c, 640, 330, 330, 250); g = cairo.RadialGradient(600, 280, 40, 640, 330, 340); g.add_color_stop_rgb(0, .74, .70, .66); g.add_color_stop_rgb(1, .55, .51, .48); c.set_source(g); c.fill(); pts = [(520, 250), (560, 290), (585, 330), (640, 350), (690, 340), (735, 380), (780, 400)]; glow(c, 640, 345, 170, (.6, 1, .3), .5+.12*math.sin(T*5)); poly(c, pts, False); sc(c, (.10, .08, .08)); c.set_line_width(15); c.set_line_join(1); c.set_line_cap(1); c.stroke_preserve(); sc(c, (.55, .95, .3), .8); c.set_line_width(4); c.stroke(); c.restore(); vig(c, .5)
    if T > d-.1 and T < e: a = cue(165, '15')-.1; arrow(c, T, a, (640, 545), (330, 545), (1, 1, 1), 5); arrow(c, T, a, (640, 545), (950, 545), (1, 1, 1), 5); text(c, '~15 FOOT', 640, 530, 36, (1, 1, 1), a=r(T, a), shadow=3); tag(c, T, cue(165, 'kai')-.1, 1080, 180, 'KAI GAYAB', 'yahan moss nahi thi', .03)
    tag(c, T, cue(164, 'darar')-.1, 330, 170, 'CHATTAAN KI DARAR', 'sirf yahan', -.02) if T < d else None
    if T > e:
        dim(c, .5); q = pop(T, e+.1)
        with at(c, 640, 310, max(q, .01)): rr(c, -130, -150, 260, 290, 12); fs(c, hx('efe8d0'), 5); text(c, '88', -88, -106, 30, INK); text(c, 'Ra', 0, 34, 130, INK, SERIF); text(c, 'RADIUM-226', 0, 104, 32, RED)
def theories(c, T, t, k):
    b = cue(169)-.1; d = cue(170)-.1; board(c, 0)
    if T < d:
        def vn(c): poly(c, [(-130, 40), (-100, -60), (-20, -96), (70, -80), (130, 40)]); fs(c, hx('8f867e'), 3); scrawl(c, T, 1, [(-90, 10), (-40, -30), (20, -20), (90, -50)], .1, 12, (.6, .95, .35))
        def pt(c): rr(c, -52, -80, 104, 110, 6); fs(c, hx('c9d0d6'), 3); ell(c, 0, -80, 52, 14); fs(c, hx('b8ff8a'), 3); glow(c, 0, -80, 110, (.6, 1, .4), .6); rr(c, -52, -46, 104, 44, 2); fs(c, hx('efe8d0'), 2); text(c, 'RADIUM', 0, -16, 21, INK)
        card(c, T, cue(167, 'prakriti')-.1, 400, 290, 400, 340, 'PRAKRITIK NAS', draw=vn, sub='zameen ka apna radium'); card(c, T, cue(168, 'radium')-.2, 880, 290, 400, 340, 'RADIUM PAINT', draw=pt, sub='us zamaane me ghadiyon par aam'); q = pop(T, cue(168, 'us')-.1); q > 0 and text(c, 'YA', 640, 305, 46*q, GOLD); big(c, T, b, 'KHATARNAK KUCH NAHI', 530, 46, (.55, .9, .65))
    else: c.save(); cam(c, 1.04, 640, 380); forest(c, T, 'cold', 0, (200, 1080), True, 555); rock(c, 570); glow(c, 640, 600, 230, (.6, 1, .3), .35); c.restore(); dim(c, .3); vig(c, .6); big(c, T, cue(171, 'kuch')-.1, 'KUCH TO THA?', 270, 92, (1, 1, 1)); note(c, T, cue(171, 'kuch')+.5, ['Itna pakka hai ki radiation mili thi.', 'Woh prakritik bhi ho sakti thi. Kahan se aayi, tay nahi hua.'], y=370)
def y1968(c, T, t, k):
    b = cue(173)-.1; d = cue(174)-.1; board(c, 1)
    if T < b: bigyear(c, T, cue(172, '1968')-.1, '1968', 640, 330, 200); big(c, T, cue(172, 'nuksaan')-.1, 'SABSE BADA NUKSAAN: KHUD SE', 480, 44, RED)
    elif T < d: stefan(c, 400, 640, 1.9, T, sad=True, talk=True, robe='6a4a4a', arm=(.5, 1.9)); quote(c, T, cue(173, 'nishaan')-.2, ['"Nishaan', 'wapas aa gaye."'], 880, 270, 62, (1, 1, 1), 'January 1968'); symb(c, T, b)
    else:
        def dr(c): torso(c, 0, -10, 1.05, 'grid')
        paper(c, T, d, 640, 310, 470, 500, .02, col=(.86, .83, .76), draw=dr); tag(c, T, d+.3, 250, 150, 'JANUARY 1968', 'akhbaar me photo'); big(c, T, cue(175, 'barabar')-.1, 'BARABAR DOORI', 300, 38, GOLD, x=1085); big(c, T, cue(175, 'grid')-.1, 'SAAF GRID', 365, 52, RED, x=1085); symb(c, T, d, 'Photo ka chitran, asli photo nahi')
def compare(c, T, t, k): board(c, 2); torso(c, 340, 330, 1.45, 'irr'); torso(c, 940, 330, 1.45, 'grid'); c.rectangle(637, 60, 6, 520); sc(c, CREAM, .6); c.fill(); text(c, 'MAY 1967', 340, 76 if 0 else 560, 34, CREAM); text(c, 'JANUARY 1968', 940, 560, 34, CREAM); q = pop(T, cue(176, 'alag')-.1); q > 0 and (ell(c, 640, 320, 74*q, 74*q), fs(c, RED, 5, (1, 1, 1)), text(c, '≠', 640, 352, 96*q)); symb(c, T, T-t, 'Chitran, asli photo nahi')
def mayo(c, T, t, k):
    b = cue(179)-.1
    if T < b: board(c, 0); paper(c, T, T-t+.1, 640, 320, 760, 500, -.015, 14, 'MAYO CLINIC, 6 AUGUST 1968', (.93, .92, .88)); a = r(T, cue(178, 'saaf')-.2, .4); rr(c, 330, 250, 620, 150, 8); sc(c, (.97, .85, .45), .96*a); c.fill(); text(c, '"obviously factitial"', 640, 322, 56, INK, SERIF, a=a); text(c, 'saaf taur par khud banaye hue', 640, 372, 30, (.35, .22, .12), a=r(T, cue(178, 'khud')-.1)); symb(c, T, T-t, 'Panna prateekatmak hai')
    else: board(c, 0); headsil(c, 400, 330, 1.5); tag(c, T, cue(179, 'usi')-.05, 890, 180, 'USI REPORT ME', None, .02); big(c, T, cue(180, 'badi')-.1, 'BADI MANSIK BIMARI', 320, 46, CREAM, x=890); big(c, T, cue(180, 'nahi')-.1, 'NAHI MILI', 400, 66, (.55, .9, .65), x=890); vig(c, .4)
def silver(c, T, t, k):
    b = cue(183)-.1; d = cue(184)-.1
    if T < b:
        c.save(); cam(c, 1.0+.05*k, 640, 330); board(c, 2); glow(c, 520, 320, 380, (.8, .9, 1), .28); P_ = [(-190, 30), (-150, -70), (-40, -110), (70, -84), (170, -100), (200, 10), (120, 96), (0, 74), (-110, 104)]
        with at(c, 480, 320, 1.15, .1*math.sin(T*.5)):
            poly(c, P_); g = cairo.LinearGradient(-190, -110, 190, 110); [g.add_color_stop_rgb(o, v, v*1.02, v*1.05) for o, v in ((0, .95), (.35, .62), (.55, .92), (1, .45))]; c.set_source(g); c.fill_preserve(); sc(c, INK); c.set_line_width(4); c.stroke(); q = random.Random(2); [(c.move_to(q.random()*240-120, q.random()*120-60), c.rel_line_to(40, 18)) for _ in range(9)]; sc(c, (0, 0, 0), .2); c.stroke(); star(c, 60, -40, 60*max(0, math.sin(T*1.6))**6)
        c.restore(); vig(c, .4); q = r(T, cue(181, '95')-.2, 1); text(c, f'{int(95*q)}%', 960, 300, 130, (1, 1, 1), SERIF, a=q, shadow=4); text(c, 'CHAANDI', 960, 360, 44, CREAM, a=q); tag(c, T, cue(182)-.05, 960, 460, 'HALKI RADIOACTIVITY', 'chamakti ghadi jitni', .02)
    elif T < d: board(c, 0); glow(c, 380, 260, 380, (.4, .55, .9), .3); [star(c, 80+(i*197 % 560), 60+(i*83 % 260), 10+8*math.sin(T*2+i)) for i in range(16)]; person(c, 400, 640, 1.9, T, robe='4a4f5c', legs='33373f', skin='e2b795', seed=5); tag(c, T, cue(183, 'peter')-.1, 880, 260, 'PETER MILLMAN', 'khagol vaigyanik, Canada'); big(c, T, cue(183, 'shak')-.1, 'SHAK', 420, 84, RED, x=880); symb(c, T, b)
    else:
        lab(c, T); u = ez((T-cue(184, 'dubo')+.9)/1.3); x, y = 640, lerp(190, 400, u)
        with at(c, 640, 505, 1): rr(c, -190, -170, 380, 170, 16); sc(c, (.75, .88, .95), .2); c.fill()
        with at(c, x, y, .5): poly(c, [(-190, 30), (-150, -70), (-40, -110), (70, -84), (170, -100), (200, 10), (120, 96), (0, 74), (-110, 104)]); fs(c, hx('c3cbd2'), 5); c.move_to(0, -100); c.line_to(0, -900); sc(c, (.9, .9, .9)); c.set_line_width(5); c.stroke()
        c.rectangle(456, 400, 368, 100); sc(c, (.28, .34, .12), .88); c.fill(); glow(c, 640, 440, 240, (.6, .95, .25), .35); rr(c, 450, 335, 380, 170, 16); sc(c, (.9, .96, 1), .8); c.set_line_width(4); c.stroke(); text(c, 'URANIUM WALI MITTI (pitchblende)', 640, 545, 26, CREAM); vig(c, .5); stamp(c, T, cue(184, 'saboot')-.1, 1030, 200, '"SABOOT"?', -.1, 56)
def condon(c, T, t, k): c.save(); cam(c, 1+.03*k, 640, 330); board(c, 1); folder(c, T, T-t+.05, 640, 320, 1.35, 'CONDON REPORT', sub='Case 22, University of Colorado'); c.restore(); stamp(c, T, cue(187, 'virodhabhaas')-.1, 640, 440, 'VIRODHABHAAS', -.08, 70)
def verdicts(c, T, t, k):
    board(c, 0); stefan(c, 640, 620, 1.5, T, sad=True); symb(c, T, T-t); big(c, T, cue(188, 'kuch')-.1, 'HAR JAANCH: KUCH NA KUCH', 100, 48, CREAM); tag(c, T, cue(189, 'pagal')-.1, 290, 320, 'PAGAL', None, -.04); cross(c, T, cue(189, 'nahi')-.05, 290, 410, 38); tag(c, T, cue(190, 'sachcha')-.2, 990, 320, 'POORA SACHCHA', None, .04); cross(c, T, cue(190, 'nahi')-.05, 990, 410, 38)
def d3_empty(c, T, t, k): vig(c, .45); big(c, T, cue(192)-.05, '20 MAY 1967', 120, 44, CREAM); big(c, T, cue(192, 'asal')-.1, 'ASAL ME THA KYA?', 230, 88, (1, 1, 1))
# ==================== CHAPTER 5
def parliament(c, T, mood='dusk'):
    grad(c, [(0, '26324a'), (.6, 'c98a63'), (1, 'e9bf8d')]); col = hx('1d2230'); sc(c, col); c.rectangle(160, 400, 960, 190); c.fill(); c.rectangle(590, 130, 100, 300); c.fill(); poly(c, [(580, 132), (640, 20), (700, 132)]); c.fill(); c.rectangle(638, -10, 4, 40); c.fill(); [(poly(c, [(x-60, 402), (x, 320), (x+60, 402)]), c.fill()) for x in (230, 1050, 420, 860)]; ell(c, 640, 180, 30, 30); sc(c, (1, .9, .65)); c.fill(); [(rr(c, 190+i*50, 440+j*60, 20, 36, 8), sc(c, (1, .82, .5), .75 if (i*7+j*3) % 5 else .15), c.fill()) for i in range(19) for j in range(2) if not 565 < 190+i*50 < 705]; c.rectangle(0, 588, W, 200); sc(c, hx('161a24')); c.fill()
def cadieux(c, T, t, k):
    b = cue(194)-.1; d = cue(195)-.1; e = cue(196)-.1
    if T < b: c.save(); cam(c, 1.03+.04*t/5, 640, 340); parliament(c, T); c.restore(); vig(c, .5); tag(c, T, cue(193, 'raksha')-.1, 940, 200, 'LÉO CADIEUX', 'Raksha Mantri, 6 November 1967'); chapter(c, T, T-t+.02, 5, 'Khula raaz', 1.6)
    elif T < d: board(c, 0); folder(c, T, b, 640, 320, 1.35, 'JAANCH REPORT', sub='Falcon Lake, 1967'); q = r(T, cue(194, 'public')-.3, .4); [(c.save(), c.translate(640, 330), c.rotate(s*.32), rr(c, -430*q, -20, 860*q, 40, 6), fs(c, hx('8d96a0'), 3), c.restore()) for s in (-1, 1)]; q > .9 and (rr(c, 580, 270, 120, 120, 16), fs(c, hx('d9b03f'), 5), c.arc(640, 270, 40, math.pi, 0), sc(c, hx('9aa3ab')), c.set_line_width(14), c.stroke(), ell(c, 640, 325, 13, 13), sc(c, INK), c.fill()); stamp(c, T, cue(194, 'nahi')-.1, 640, 500, 'PUBLIC NAHI HOGI', -.05, 58)
    else: board(c, 2); stefan(c, 350, 640, 1.8, T, robe='57606a'); person(c, 930, 640, 1.8, T, robe='2b303b', legs='23272f', skin='e2b795', face=-1, seed=4, arm=(1.4*r(T, cue(196, 'inkaar')-.2, .3), .9)); text(c, 'EK AAM MECHANIC', 350, 120, 38, CREAM, a=r(T, cue(195, 'aam')-.1)); text(c, 'RAKSHA MANTRI', 930, 120, 38, CREAM, a=r(T, cue(196, 'raksha')-.1)); big(c, T, cue(196, 'inkaar')-.1, '"NAHI."', 235, 76, RED); vig(c, .4); symb(c, T, d)
def book(c, x, y, k, col, title, sub, by, T=0, rot=0):
    with at(c, x, y, k, rot): rr(c, -150+10, -215+12, 310, 430, 6); sc(c, (0, 0, 0), .4); c.fill(); rr(c, -146, -211, 306, 424, 4); fs(c, hx('e9e2cd'), 2); rr(c, -155, -215, 306, 424, 6); fs(c, hx(col), 4); disc(c, 0, 40, .58, line=(.95, .92, .82), lw=4); [text(c, s, 0, -140+i*42, 34, (.97, .94, .86), SERIF) for i, s in enumerate(title)]; text(c, sub, 0, 130, 17, (.9, .86, .75), bold=False); text(c, by, 0, 180, 20, (.97, .94, .86))
def pamphlet(c, T, t, k):
    b = cue(199)-.1
    if T < b: c.save(); cam(c, 1.0+.04*k, 640, 330); board(c, 1); u_ = ez((T-cue(197, 'kitab')+.9)/.8); stefan(c, 640-400*u_, 640, 1.7, T, talk=T < cue(197, 'kitab')-.4, arm=(1.2, .9)); q = pop(T, cue(197, 'kitab')-.6); q > 0 and book(c, 640, 310, 1.12*q, '7a3a30', ['My Encounter', 'with the UFO'], '40 panne, 1967', 'STEFAN MICHALAK', rot=-.04); c.restore(); tag(c, T, cue(197, 'kitab')+.1, 1010, 200, 'CHHOTI SI KITAB', '1967 ke aakhir me', .03); symb(c, T, T-t, 'Cover prateekatmak hai')
    else: c.save(); cam(c, 1.04+.04*(T-b)/3, 640, 400); forest(c, T, 'dusk', 0, (300, 980)); shade(c, 640, 640, 1.5, T); c.restore(); vig(c, .5); big(c, T, cue(199, 'aakhri')-.1, 'AAKHRI TAK KAYAM', 96, 62, (1, 1, 1))
def stanq(c, T, t, k):
    b = cue(201)-.1; board(c, 0)
    if T < b: glow(c, 400, 330, 380, WARM, .22); stefan(c, 300, 640, 1.8, T); person(c, 520, 640, 1.15, T, robe='a8553a', legs='3d4a5a', skin=SKIN, child=True, seed=3); tag(c, T, cue(200, 'stan')-.1, 900, 250, 'STAN MICHALAK', 'beta, tab 9 saal ka'); symb(c, T, T-t)
    else: shade(c, 230, 660, 2.0, T); tag(c, T, cue(201, 'cbc')-.1, 830, 90, 'CBC NEWS, 2017', None, .01); text(c, '"', 440, 250, 160, RED, SERIF); quote(c, T, [cue(202)-.1, cue(203, 'woh')-.1, cue(204)-.1, cue(204, 'genius')-.15], ['Agar pita ne ye banaya tha...', 'woh ek aam mechanic the.', 'Agar unhone dhokha diya,', 'to woh GENIUS the."'], 830, 210, 50, (1, 1, 1), 'Stan Michalak'); vig(c, .4)
def smellmorn(c, T, t, k):
    c.save(); cam(c, 1.03+.04*k, 640, 370); inside(c, T); rr(c, 820, 90, 230, 210, 4); g = cairo.LinearGradient(0, 90, 0, 300); g.add_color_stop_rgb(0, .72, .82, .92); g.add_color_stop_rgb(1, .98, .86, .66); c.set_source(g); c.fill_preserve(); sc(c, hx('4a3020')); c.set_line_width(9); c.stroke(); c.move_to(935, 90); c.line_to(935, 300); c.stroke(); glow(c, 935, 200, 420, (1, .85, .6), .3); rr(c, 480, 470, 620, 44, 8); fs(c, hx('6b4a30'), 3); [(c.rectangle(x, 512, 22, 70), fs(c, hx('523621'), 3)) for x in (500, 1060)]; rr(c, 930, 430, 140, 44, 16); fs(c, hx('e6dcc6'), 3); ell(c, 985, 418, 40, 32); fs(c, hx(SKIN), 3); c.move_to(1012, 440); c.curve_to(1040, 390, 990, 372, 958, 392); c.close_path(); fs(c, hx('241a15'), 2.4); c.move_to(940, 470); c.curve_to(920, 390, 700, 390, 500, 440); c.line_to(490, 474); c.close_path(); fs(c, hx('5a6f86'), 3)
    a = r(T, cue(206, 'sulfur')-.4, 1); [(ell(c, 860-((T*.12+i*.137) % 1)*560, 400-60*math.sin(i*1.7+T*.6)-40*((T*.12+i*.137) % 1), 46, 30), sc(c, (.66, .72, .22), .17*a), c.fill()) for i in range(22)]; person(c, 290, 640, 1.2, T, robe='a8553a', legs='3d4a5a', skin=SKIN, child=True, sad=True, seed=3, arm=(2.2*a, 1.6*a)); c.restore(); vig(c, .5); tag(c, T, cue(206, 'sulfur')-.1, 330, 130, 'SULFUR', None, -.03); tag(c, T, cue(206, 'motor')-.3, 600, 170, 'JALA HUA MOTOR', None, .03); symb(c, T, T-t)
def bookstan(c, T, t, k): c.save(); cam(c, 1.0+.04*k, 640, 330); board(c, 2); q = pop(T, cue(208, 'stan')-.1); q > 0 and book(c, 420, 310, 1.1*q, '274a6a', ['When They', 'Appeared'], 'Falcon Lake 1967', 'MICHALAK & RUTKOWSKI', rot=-.04); c.restore(); tag(c, T, cue(208, 'chris')-.1, 900, 240, 'CHRIS RUTKOWSKI', 'UFO shodhkarta'); big(c, T, cue(208, '2017')-.05, '2017', 420, 90, GOLD, x=900, f=SERIF); symb(c, T, T-t, 'Cover prateekatmak hai')
def coin(c, T, t, k):
    a, b, d = cue(211)-.1, cue(213)-.1, cue(214)-.1; dark = r(T, a, .5)*(1-r(T, b, .4)); c.save(); board(c, 0); dim(c, .72*dark); glow(c, 460, 320, 380, (.8, .9, 1), .28*(1-dark)); fl = 1
    if T > b-.3: fl = math.cos(math.pi*r(T, b-.3, .6)); fl = fl if T < d-.3 else -math.cos(math.pi*r(T, d-.3, .6))
    front = b <= T < d; q = pop(T, cue(209, 'mint')-.4) if T < a else 1
    if q > 0:
        c.save(); c.translate(460, 320); c.scale(max(.03, abs(fl))*q, q); Q = 220; ell(c, 8, 12, Q, Q); sc(c, (0, 0, 0), .4); c.fill(); ell(c, 0, 0, Q, Q); g = cairo.LinearGradient(-Q, -Q, Q, Q); v = 1-.72*dark; [g.add_color_stop_rgb(o, w*v, w*v*1.02, w*v*1.06) for o, w in ((0, .95), (.4, .68), (.6, .92), (1, .55))]; c.set_source(g); c.fill_preserve(); sc(c, INK); c.set_line_width(5); c.stroke(); ell(c, 0, 0, Q-16, Q-16); sc(c, (0, 0, 0), .28); c.set_line_width(4); c.stroke()
        if front: c.move_to(-60, 130); c.curve_to(-66, 70, -76, 40, -66, -10); c.curve_to(-70, -80, 20, -110, 46, -50); c.curve_to(50, -30, 58, -14, 70, 0); c.curve_to(66, 10, 58, 10, 58, 18); c.curve_to(60, 40, 52, 48, 26, 46); c.curve_to(26, 80, 50, 100, 70, 130); c.close_path(); sc(c, (.36, .40, .45), .85); c.fill(); [(poly(c, [(-52+i*24, -70-12*(2-abs(i-2))), (-44+i*24, -106-14*(2-abs(i-2))), (-30+i*24, -72-12*(2-abs(i-2)))]), c.fill()) for i in range(4)]; text(c, 'ELIZABETH II', 0, 182, 24, (.25, .28, .32), SERIF)
        else:
            c.save(); ell(c, 0, 0, Q-18, Q-18); c.clip(); [fir(c, -190+i*46, 120, 110+40*(i*7 % 3), (.22*v+.02, .28*v+.02, .27*v+.02)) for i in range(9)]; c.rectangle(-Q, 112, 2*Q, 200); sc(c, (.30*v, .33*v, .33*v)); c.fill(); gl = (.25+.75*dark); poly(c, [(-50, -60), (50, -60), (96, 130), (-30, 130)]); sc(c, (.45, 1, .55), .18+.62*dark); c.fill(); glow(c, 0, -70, 210, (.4, 1, .55), .15+.75*dark); disc(c, 0, -80, .62, 0); [(c.rectangle(-74+i*24, -91, 13, 5), sc(c, (.6, 1, .6), gl), c.fill()) for i in range(7)]; rr(c, 20, 104, 60, 15, 7); sc(c, (.1, .12, .13)); c.fill(); ell(c, 12, 106, 10, 10); c.fill(); c.move_to(40, 108); c.line_to(52, 78); c.set_line_width(7); c.stroke(); c.restore(); text(c, '20 DOLLARS', 0, 186, 22, lerp3((.25, .28, .32), (.6, 1, .65), dark), SERIF)
        c.restore()
    c.restore(); vig(c, .4); symb(c, T, T-t, 'Sikke ka chitran, asli photo nahi'); X = 960
    if T < a: tag(c, T, cue(209, 'royal')-.05, X, 190, 'ROYAL CANADIAN MINT', 'sarkari taksaal, 2018'); big(c, T, cue(210, '20')-.1, '$20', 340, 120, CREAM, x=X, f=SERIF); big(c, T, cue(210, 'chaandi')-.1, 'CHAANDI KA SIKKA', 410, 38, CREAM, x=X)
    elif T < b: big(c, T, a, 'ANDHERE ME CHAMAKTA HAI', 200, 36, (.6, 1, .65), x=X); note(c, T, cue(212)-.1, ['Yeh pehla nahi tha. Canada ka pehla chamakne', 'wala sikka 2012 ka hai: 25 cent, dinosaur wala.'], y=476)
    else: big(c, T, cue(213, '4000')-.1, '4,000', 210, 110, CREAM, x=X, f=SERIF); big(c, T, cue(213, 'sikke')-.1, 'SIRF ITNE SIKKE', 270, 36, CREAM, x=X); tag(c, T, cue(213, 'rani')-.1, X, 390, 'EK TARAF: RANI ELIZABETH', None, .02) if T < d else None; tag(c, T, cue(214, 'wohi')-.1, X, 390, 'DOOSRI TARAF: WOHI PAL', None, -.02)
def archive(c, T, t, k):
    c.save(); cam(c, 1.02+.05*k, 640, 360); grad(c, [(0, '15181d'), (1, '2a2620')]); 
    for j in range(3):
        for i in range(9): x, y = 40+i*138, 60+j*170; rr(c, x, y, 118, 120, 4); fs(c, hx(('6d6250', '7a6b52', '5f594d')[(i+j) % 3]), 3); rr(c, x+24, y+34, 70, 30, 3); fs(c, hx('d9d2bd'), 1.6)
        c.rectangle(0, 184+j*170, W, 16); sc(c, hx('3d352a')); c.fill()
    dim(c, .45); q = pop(T, cue(215, 'documents')-.4)
    if q > 0:
        with at(c, 640, 480, 1.2*q): s = r(T, cue(216, 'kapde')-.1, .6); c.save(); c.translate(-90, lerp(-330, -200, r(T, cue(215, 'documents'), .6))); c.rotate(-.08); c.rectangle(-80, -100, 160, 200); fs(c, hx('efe8d6'), 3); [rr(c, -60, -76+i*20, 120-(i % 3)*18, 6, 2) for i in range(8)]; sc(c, INK, .35); c.fill(); c.restore(); c.save(); c.translate(90, lerp(-360, -190, s)); s > 0 and torso(c, 0, 0, .55, 'grid', 1, shirt=True); c.restore(); rr(c, -210, -170, 420, 200, 6); fs(c, hx('b98f5a'), 4); rr(c, -120, -120, 240, 74, 4); fs(c, hx('f0e8d2'), 3); text(c, 'FALCON LAKE', 0, -86, 28, INK, SERIF); text(c, '1967', 0, -58, 22, INK, SERIF)
    c.restore(); vig(c, .5); tag(c, T, cue(216, 'university')-.1, 640, 100, 'UNIVERSITY OF MANITOBA ARCHIVES', '2019 me diya gaya', 0); big(c, T, cue(217, 'koi')-.1, 'KOI BHI PADH SAKTA HAI', 560, 40, (1, 1, 1))
def tour(c, T, t, k): c.save(); cam(c, 1.03+.05*k, 640, 380); forest(c, T, 'day', 0, (300, 980), True, 560); [(c.rectangle(x, 300, 18, 290), fs(c, hx('6b4a30'), 3)) for x in (440, 822)]; rr(c, 390, 190, 500, 180, 10); fs(c, hx('8a6238'), 5); disc(c, 520, 285, .42); text(c, 'UFO', 730, 268, 66, (1, .95, .8)); text(c, 'TOUR', 730, 332, 56, (1, .95, .8)); [person(c, x, 660, 1.0, T, robe=col, legs='3d4a5a', skin=s, seed=i, face=1 if x < 640 else -1, arm=(1.6 if i == 1 else .2, .2)) for i, (x, col, s) in enumerate(((210, 'c25b4a', 'e2b795'), (310, 'd9a441', '8a5a3a'), (1010, '4a6fc2', 'b9815a'), (1110, '4f9a6a', 'e2b795')))]; c.restore(); vig(c, .4); symb(c, T, T-t, 'Board prateekatmak hai')
def dndfile(c, T, t, k): c.save(); cam(c, 1+.03*k, 640, 330); board(c, 0); folder(c, T, cue(219, 'asal')-.1, 640, 300, 1.35, 'NATIONAL DEFENCE', sub='Falcon Lake, 1967'); c.restore(); stamp(c, T, cue(222, 'unsolved')-.1, 640, 330, 'UNSOLVED?', -.12, 92); note(c, T, cue(222, 'unsolved')+.35, ['Yeh shabd 2019 ke ek sarkari podcast se mash-hoor hua. Asli file me', 'hum ise confirm nahi kar paye. Case ka pakka jawab aaj bhi nahi hai.'], y=476)
def cbc(c, T, t, k): board(c, 1); rr(c, 330, 70, 620, 400, 22); fs(c, hx('2a2d33'), 5); rr(c, 360, 98, 560, 330, 10); sc(c, (.07, .13, .22)); c.fill(); disc(c, 640, 180, .5, .3, glow_=.3); quote(c, T, cue(223, 'sabse')-.2, ["\"Canada's best-documented", 'UFO case"'], 640, 296, 42, (1, 1, 1)); rr(c, 360, 392, 560, 36, 4); sc(c, RED); c.fill(); text(c, 'CBC NEWS', 640, 419, 24); [(c.rectangle(x, 470, 16, 60), fs(c, hx('2a2d33'), 3)) for x in (440, 824)]; vig(c, .5); symb(c, T, T-t)
def maybe(c, T, t, k):
    board(c, 2); L = [cue(225)-.1, cue(226)-.1, cue(227)-.1]
    if T < L[0]: big(c, T, T-t+.1, 'SACH KYA HAI?', 340, 110, (1, 1, 1)); return
    def pl(c): poly(c, [(-130, 0), (-40, -16), (30, -34), (110, -10), (136, 4), (40, 20), (-40, 16)]); fs(c, hx('56616e'), 3); poly(c, [(-40, 4), (30, 0), (-20, 66), (-52, 66)]); fs(c, hx('434d59'), 3); star5(c, 4, -4, 14)
    def fa(c): 
        with at(c, -10, 20, .9): rr(c, 20, -34, 110, 30, 13); fs(c, hx('4d4538')); rr(c, -62, -48, 92, 46, 18); fs(c, hx('5f7da3')); ell(c, -86, -32, 27, 25); fs(c, hx(SKIN))
        beer(c, 90, -30, .5, .2, T)
    def un(c): disc(c, 0, -40, .62, .25, .6, glow_=.35); text(c, '?', 0, 60, 80, (1, 1, 1), SERIF)
    for i, (s, u, f) in enumerate((('GUPT JAHAZ', 'America ka', pl), ('HAADSA', 'gira, phir kahani bani', fa), ('KUCH AUR', 'jo hum nahi jaante', un))): on = T >= L[i] and (i == 2 or T < L[i+1]); T >= L[i] and (on and glow(c, 250+i*390, 300, 260, GOLD, .28), card(c, T, L[i], 250+i*390, 300, 350, 370, s, draw=f, sub=u))
    vig(c, .35)
def evidence(c, T, t, k):
    board(c, 0); L = [(cue(229, 'doctor')-.8, 'JALAN', 'hospital record, May 1967', lambda: shirtfire(c, 250, 175+14, .34, T)), (cue(230, 'lab')-.9, 'RADIATION', 'sarkari lab report, 1967', lambda: rad(c, 250, 300, 42)), (cue(231, 'canada')-.8, 'POLICE FILE', 'Library and Archives Canada', lambda: (rr(c, 210, 400, 80, 62, 6), fs(c, hx('cfa562'), 3), rr(c, 214, 390, 34, 16, 4), fs(c, hx('b98f4f'), 2)))]
    for i, (t0, a, b, f) in enumerate(L):
        q = r(T, t0, .3); y = 170+i*130
        if q: rr(c, 170, y-54, 940, 110, 12); sc(c, (.08, .12, .17), .92*q); c.fill(); f(); text(c, a, 340, y+2, 44, (1, 1, 1), an='l', a=q); text(c, b, 340, y+36, 22, COLD, bold=False, an='l', a=q); stamp(c, T, t0+.5, 960, y+4, 'ASLI', -.08, 42, (.25, .6, .38))
    vig(c, .35)
def d3_empty2(c, T, t, k): vig(c, .5); dim(c, .15); big(c, T, cue(232, 'cheez')-.1, 'WOH CHEEZ KYA THI?', 220, 84, (1, 1, 1))
def cooper(c, T, t, k):
    b = cue(234)-.1
    if T < b: drawer2(c, T, t); return
    c.save(); cam(c, 1.04, 640, 360); nightsky(c, T, (1060, 100), '04070f', '1a2a48'); q = random.Random(3); [(ell(c, (q.random()*1700-T*60*(1+q.random())) % 1700-200, 420+q.random()*300, 150, 34), sc(c, (.45, .52, .65), .20), c.fill()) for i in range(16)]; [(c.move_to(x, y), c.line_to(x-8, y+26)) for x, y in [((q.random()*1400-T*300) % 1400-60, (q.random()*760+T*900) % 760) for i in range(80)]]; sc(c, (.8, .88, 1), .25); c.set_line_width(2); c.stroke()
    with at(c, 660+10*math.sin(T*.7), 230+6*math.sin(T*1.1), 1.35, -.02): poly(c, [(-250, -10), (-262, -96), (-218, -96), (-170, -22)]); fs(c, hx('8e99a5'), 3); rr(c, -260, -26, 500, 52, 26); fs(c, hx('d3dae0'), 3); c.rectangle(-236, 2, 452, 6); sc(c, hx('a3352c')); c.fill(); [(rr(c, -170+i*24, -14, 11, 12, 4), sc(c, (1, .85, .5)), c.fill()) for i in range(15)]; poly(c, [(-30, 10), (60, 10), (-40, 86), (-86, 86)]); fs(c, hx('97a2ad'), 3); rr(c, -230, -44, 90, 22, 10); fs(c, hx('7d8893'), 3); poly(c, [(-196, 24), (-160, 24), (-206, 62), (-216, 56)]); fs(c, hx('5a636d'), 2); glow(c, 236, 0, 60, (1, 1, .9), .5)
    j = cue(235, 'kud')-.25; u = T-j
    if u > 0: x, y = 660-1.35*206-u*70, 320+u*62+u*u*10; (shade(c, x, y, .32, T, '05070c', arm=(2.0, .3), arm2=(2.0, .3)) if u < 1 else None); u >= 1 and (c.move_to(x-46, y-118), c.curve_to(x-44, y-172, x+44, y-172, x+46, y-118), c.close_path(), fs(c, hx('d8d4c6'), 2), [(c.move_to(x+s*44, y-118), c.line_to(x, y-60)) for s in (-1, 0, 1)], sc(c, (.8, .8, .8)), c.set_line_width(1.6), c.stroke(), shade(c, x, y, .32, T, '05070c', arm=(2.4, .3), arm2=(2.4, .3)))
    c.restore(); vig(c, .55); typed(c, T, cue(234, '1971')-.1, 70, 80, '1971', 40); big(c, T, cue(235, '2')-.1, '2 LAKH DOLLAR', 500, 56, GOLD, cue(236)-.1); big(c, T, cue(236, 'nahi')-.4, 'AAJ TAK NAHI MILA', 500, 60, (1, 1, 1))
def drawer2(c, T, t): c.save(); board(c, 2); o = 150*ez((t-.5)/1.4); [(rr(c, 260, -60+i*250, 760, 236, 8), sc(c, hx('46525c')), c.fill_preserve(), sc(c, (0, 0, 0), .5), c.set_line_width(4), c.stroke(), rr(c, 560, i*250, 160, 46, 6), sc(c, hx('d9d2bd')), c.fill()) for i in range(3)]; poly(c, [(260, 190), (1020, 190), (1060, 190+o), (220, 190+o)]); sc(c, (.03, .04, .05)); c.fill(); c.save(); c.rectangle(0, 0, W, 190+o); c.clip(); folder(c, T, T-t-.3, 640, lerp(470, 250, ez((t-1.2)/1)), 1.0, '? ? ?', sub='agli file'); c.restore(); rr(c, 220, 190+o, 840, 250, 8); sc(c, hx('54616c')); c.fill_preserve(); sc(c, (0, 0, 0), .5); c.set_line_width(4); c.stroke(); rr(c, 540, 250+o, 200, 56, 6); sc(c, hx('d9d2bd')); c.fill(); text(c, '1971', 640, 288+o, 32, INK); rr(c, 570, 340+o, 140, 22, 10); sc(c, hx('9aa5ae')); c.fill(); c.restore(); vig(c, .6)
def endcard(c, T, t, k):
    grad(c, [(0, '05070c'), (1, '141b28')]); glow(c, 640, 300, 460, (.25, .4, .7), .22); e = 1-r(T, 885.9, 1.3); a = r(T, T-t+.2, .5); text(c, 'B A N D   D A R W A Z A', 640, 250, 40, GOLD, a=a*e); text(c, 'AGLE EPISODE ME', 640, 340, 60, (1, 1, 1), SERIF, a=r(T, cue(237, 'agle')-.1, .4)*e, shadow=4); text(c, 'Woh aadmi jo aasmaan me gayab ho gaya', 640, 395, 27, CREAM, a=r(T, cue(237, 'agle')+.5, .5)*e, bold=False); dim(c, 1-e)
