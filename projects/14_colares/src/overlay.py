"""Everything drawn over the 3D picture: cinema bars, captions, titles, tags, TATHYA notes. Units: 1920x1080 px, T = film seconds."""
import cairo, json, os
from plan import film, P, SH, VO, GAPS
W, H, BAR = 1920, 1080, 108
WORDS = json.load(open(P+'/build/flat.json'))
def clamp(x): return max(0, min(1, x))
def sm(x): x = clamp(x); return x*x*(3-2*x)
CAP = [(float(a), b) for a, b in (l.rstrip('\n').split('|') for l in open(P+'/src/captions.txt') if '|' in l)]
def ends():
    o = []
    for i, (a, t) in enumerate(CAP):
        nx = CAP[i+1][0] if i+1 < len(CAP) else VO; last = max((w[1] for w in WORDS if w[0] < nx-.02), default=a); e = min(nx, last+.5) if nx-last > .7 else nx
        for g, _ in GAPS:
            if a < g <= e+.01: e = min(g, last+.5)
        o.append((film(a), film(e, False), t))
    return o
CH = ends()
SANS, SERIF, COND, MED = 'Roboto', 'Cinzel', 'Oswald', 'Barlow Condensed Medium'
def font(c, f, s, b=False): c.select_font_face(f, 0, 1 if b else 0); c.set_font_size(s)
def width(c, t, sp=0): return c.text_extents(t).x_advance+sp*(len(t)-1)
def text(c, t, x, y, f, s, col=(1, 1, 1), a=1, sp=0, an='l', b=False, sh=.6):
    font(c, f, s, b); w = width(c, t, sp); x -= dict(l=0, c=w/2, r=w)[an]
    def run(dx, dy, q):
        c.set_source_rgba(*q); X = x+dx
        if not sp: c.move_to(X, y+dy); c.show_text(t); return
        for ch in t: c.move_to(X, y+dy); c.show_text(ch); X += c.text_extents(ch).x_advance+sp
    if sh: run(0, 2, (0, 0, 0, a*sh)); run(0, 0, (*col, a)) if True else 0
    else: run(0, 0, (*col, a))
    return w
def env(T, a, b, i=.45, o=.45): return sm((T-a)/i)*sm((b-T)/o)
def q(t): return film(t)
AMB, ICE, GREY, RED = (.98, .77, .42), (.70, .86, 1), (.82, .86, .90), (1, .36, .28)
def rule(c, x, y, w, a, col=AMB): c.set_source_rgba(*col, a); c.rectangle(x, y, w, 3); c.fill()
def loc(c, T, a, b, big, small, y=850, x=110):
    k = env(T, a, b); 
    if k <= 0: return
    d = 24*(1-sm((T-a)/.7)); rule(c, x, y-66, 70*sm((T-a)/.6), k); text(c, big, x+d, y, COND, 54, a=k, sp=3); 
    if small: text(c, small, x+d, y+42, MED, 32, GREY, k, sp=1.2)
def note(c, T, a, b, l1, l2=None, y=None):
    """TATHYA plate, lower left above the caption bar"""
    k = env(T, a, b, .5, .5)
    if k <= 0: return
    font(c, MED, 33); w = max(width(c, l1), width(c, l2) if l2 else 0); h = 100 if l2 else 62; x = 70; y = y or H-BAR-32-h; dx = -30*(1-sm((T-a)/.5))
    c.set_source_rgba(.02, .03, .05, .80*k); c.rectangle(x+dx, y, w+190, h); c.fill(); c.set_source_rgba(*AMB, k); c.rectangle(x+dx, y, 128, h); c.fill()
    text(c, 'TATHYA', x+dx+64, y+h/2+11, COND, 30, (.06, .05, .03), k, sp=1, an='c', sh=0); text(c, l1, x+dx+152, y+42, MED, 33, (1, 1, 1), k, sh=0)
    if l2: text(c, l2, x+dx+152, y+82, MED, 33, (1, 1, 1), k, sh=0)
def num(c, T, a, b, big, small, x=110, y=800, col=(1, 1, 1), an='l', s=120):
    k = env(T, a, b, .35, .4)
    if k <= 0: return
    font(c, COND, s); w = max(width(c, big, 2), 480); cx = x+w/2 if an == 'l' else x-w/2; c.save(); c.translate(cx, y-s/3); c.scale(w*.95, s*1.5); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); [g.add_color_stop_rgba(u, .01, .02, .04, o*k) for u, o in ((0, .74), (.45, .60), (.75, .24), (1, 0))]; c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()
    text(c, big, x, y, COND, s, col, k, an=an, sp=2); text(c, small, x+(4 if an == 'l' else 0), y+50, MED, 36, GREY, k, an=an, sp=1.5)
def tagline(c, T, a, b, t, x, y, dot=RED):
    k = env(T, a, b, .3, .4)
    if k <= 0: return
    c.new_path(); c.set_source_rgba(*dot, k); c.arc(x, y-12, 7, 0, 7); c.fill(); text(c, t, x+26+14*(1-sm((T-a)/.4)), y, MED, 40, a=k, sp=.8)
def chapter(c, T, n, a, b):
    s, e = SH[n]; k = env(T, s+.55, e-.35, .7, .5)
    if k <= 0: return
    p = (T-s)/(e-s); c.set_source_rgba(0, 0, 0, .55*k); c.paint(); text(c, a, W/2, 470, MED, 40, AMB, k, sp=12, an='c'); text(c, b, W/2, 580, SERIF, 92, a=k, sp=8+5*p, an='c'); w = 260*sm((T-s-.6)/1.2); rule(c, W/2-w/2, 632, w, k)
def quote(c, T, a, b, ls, by, y=760):
    k = env(T, a, b, .5, .4)
    if k <= 0: return
    for i, l in enumerate(ls): text(c, l, W/2, y+i*66, SERIF, 50, a=k, an='c', sp=1)
    if by: text(c, by, W/2, y+len(ls)*66-6, MED, 32, AMB, k, an='c', sp=2)
REAL = {'bay': 'ASLI PHOTO, 2014: Colares ka kinara  |  Hélio Aniceto, CC BY-SA 4.0', 'mosq': 'ASLI PHOTO, 2014: Baía do Sol, Mosqueiro  |  Hélio Aniceto, CC BY-SA 4.0', 'statue': 'ASLI PHOTO: Colares me lagi murti  |  LeRoc, CC BY-SA 4.0'}
def draw(c, T, n):
    s, e = SH[n]
    loc(c, T, .9, q(4.5), 'BRAZIL, 15 OCTOBER 1977', 'Subah hone se pehle', 880, 1210)
    note(c, T, q(23.0), q(31.2), 'Is gawaah ka naam, tareekh aur pesha', 'alag-alag sources me alag milta hai')
    if n == 'title':
        p = (T-s)/(e-s); k = env(T, s+.9, e-.6, 1, .6); text(c, 'BAND DARWAZA', W/2, 366, MED, 38, AMB, k, sp=14, an='c'); text(c, 'COLARES', W/2, 560, SERIF, 190, a=k, sp=30+14*p, an='c', b=False); k2 = env(T, s+1.7, e-.6, .8, .6); text(c, 'WOH ROSHNI JO LOGON KO JALATI THI', W/2, 650, MED, 44, GREY, k2, sp=7, an='c')
    a = SH['map'][0]; k = env(T, a+.3, q(57.0)); 
    if k > 0: text(c, 'BHAG 1', 110, 210, MED, 34, AMB, k, sp=8); text(c, 'CHUPA-CHUPA', 110, 268, SERIF, 50, a=k, sp=3)
    k = env(T, q(56.7), SH['map'][1], .4, .15)
    if k > 0: text(c, 'COLARES', W/2+90, 470, COND, 60, a=k, sp=4); text(c, 'Pará, Brazil', W/2+92, 512, MED, 34, GREY, k)
    loc(c, T, q(61.8), q(65.4), 'JULY 1977', 'Raatein badalne lagi', 880, 1210)
    k = env(T, q(92.15), q(95.2), .5, .3)
    if k > 0: text(c, 'CHUPA-CHUPA', W/2, 590, SERIF, 150, a=k, sp=10+3*(T-q(92.15)), an='c'); text(c, 'YAANI, CHOOSNE WALA', W/2, 670, MED, 42, AMB, env(T, q(93.6), q(95.2), .4, .3), sp=9, an='c')
    chapter(c, T, 'ch2', 'BHAG 2', 'DOCTOR KA BAYAAN'); chapter(c, T, 'ch3', 'BHAG 3', 'OPERATION PRATO'); chapter(c, T, 'ch4', 'BHAG 4', 'BAND FILE'); chapter(c, T, 'ch5', 'SAMAPAN', 'KHULA SAWAAL')
    loc(c, T, q(116.9), q(123.2), 'DR. WELLAIDE CECIM CARVALHO', 'Umr 24, dweep ki akeli doctor  (prateekatmak chitran)')
    z = q(140.7)
    for i, (t, l) in enumerate([(128.2, 'Halke jale ke nishaan'), (130.7, 'Mardon ki gardan par chhed'), (131.8, 'Auraton ke seene par chhed'), (134.4, 'Sir-dard'), (135.4, 'Kamzori'), (137.0, 'Kampkampi'), (139.5, 'Shareer sunn padna')]): tagline(c, T, q(t), z, l, 150, 330+i*66, RED if i < 3 else AMB)
    loc(c, T, q(143.7), q(150.5), '1977 KA RESMI BAYAAN', 'Vayu sena ki team ke saamne')
    num(c, T, q(152.55), q(158.6), '4 MAREEZ', '1977 ke resmi bayaan me', y=330); num(c, T, q(159.75), q(166.9), '35-40 LOG', 'Baad ke saalon ke interviews me', y=330); num(c, T, q(164.95), q(166.9), '2 MAUTEIN', 'Doctor ka baad ka daava', x=W-110, y=330, an='r', col=RED)
    loc(c, T, q(172.7), q(182.9), 'OCTOBER 1977, DO RAATEIN', 'Doctor Carvalho ke apne bayaan ke mutabik', 240)
    quote(c, T, q(196.15), q(197.5), ['"Hamein bachaiye!"'], None, 800)
    loc(c, T, q(202.5), q(207.4), 'CAPTAIN UYRANGÊ HOLLANDA', 'Operation ke pramukh  (prateekatmak chitran)')
    k = env(T, q(209.4), q(212.9))
    if k > 0: text(c, 'OPERAÇÃO PRATO', W/2, 300, SERIF, 100, a=k, sp=10, an='c')
    k = env(T, q(213.3), q(215.95), .4, .3)
    if k > 0: text(c, 'PRATO = TASHTARI', W/2, 300, SERIF, 84, a=k, sp=8, an='c')
    note(c, T, q(216.5), q(222.9), 'Record me maidani jaanch ke do daur hain:', '20 Oct se 11 Nov, aur Nov ke aakhir se 5 Dec 1977')
    num(c, T, q(219.3), q(222.9), '~30 BASTIYAN', 'Pin prateekatmak hain', y=250, s=84); num(c, T, q(223.3), q(227.9), '100+ GHATNAYEIN', 'Sketch, nakshe, tareekhein  (prateekatmak kaagaz)', y=250, s=84)
    num(c, T, q(228.8), q(232.7), '500+ TASVEEREIN', 'Aur ghanton ki film', y=330, s=100)
    loc(c, T, q(242.0), q(250.9), 'MARAJÓ KI KHAADI', 'Hollanda ka apna daava, 1997 ka interview', 880, 1180)
    quote(c, T, q(257.7), q(261.0), ['"...jaise unhe koi samajhdaari se', 'chala raha ho"'], 'TEAM KI REPORT', 215)
    note(c, T, q(262.2), q(268.3), 'Press ke mutabik operation yeh kehkar band hua:', 'koi asaamaanya ghatna nahi mili (Terra/EFE, 2010)')
    loc(c, T, q(269.3), q(273.2), 'JANUARY 1978', 'Operation band')
    if n == 'corridor': y = 1978+int(19*sm((T-s-.2)/(e-s-.7))); text(c, str(y), W/2, 600, COND, 190, a=env(T, s+.1, e, .3, .2), an='c', sp=8)
    loc(c, T, q(286.0), q(294.6), 'AUGUST 1997', '20 saal baad, pehla interview', 240)
    loc(c, T, q(305.5), q(310.6), 'OCTOBER 1997', None)
    k = env(T, q(311.0), q(314.3)); 
    if k > 0: text(c, 'Agar aap mushkil daur me hain, baat kijiye. Tele-MANAS: 14416 (India, 24 ghante, muft)', 110, 905, MED, 36, GREY, k)
    if n == 'open': y = 2004+int(5.99*sm((T-q(314.9))/(q(317.0)-q(314.9)))); k = env(T, s+.2, q(322.9)); text(c, str(min(y, 2009)), 110, 250, COND, 110, a=k, sp=3); text(c, 'Dastavez khulne lage', 114, 300, MED, 36, GREY, k, sp=1.5)
    note(c, T, q(324.0), q(331.0), 'Dastavez ye dikhate hain ki bayaan darj hue the.', 'Roshni kya thi, ye unse sabit nahi hota')
    note(c, T, q(331.6), q(337.2), 'Kareeb 100 se 150 tasveerein National Archives me hain.', 'Baaki tasveerein aur filmein saamne nahi aayi')
    note(c, T, q(361.0), q(366.0), 'Vayu sena kehti hai ki jaari karne ko ab kuch baaki nahi.', 'Shodhkarta is baat se sehmat nahi hain')
    loc(c, T, q(371.9), q(376.7), '1978, AUSTRALIA', 'Agli kahani')
    loc(c, T, q(377.6), q(380.5), 'RADIO PAR AAKHRI BAATEIN', None, 900)
    if n == 'end':
        k = env(T, s+1.4, e-1.0, .9, .7); c.set_source_rgba(0, 0, 0, .35*k); c.paint(); text(c, 'BAND DARWAZA', W/2, 330, SERIF, 96, a=k, sp=16, an='c'); k = env(T, s+2.3, e-1.0, .8, .7); text(c, 'AGLI KAHANI:  WOH PILOT JO AASMAAN ME GAAYAB HO GAYA', W/2, 868, MED, 42, AMB, k, sp=4, an='c'); text(c, 'Sources aur photo credits description me hain', W/2, 922, MED, 32, GREY, k, sp=1, an='c')
    # cinema bars, source line, caption
    c.set_source_rgb(0, 0, 0); c.rectangle(0, 0, W, BAR); c.rectangle(0, H-BAR, W, BAR); c.fill()
    if n in REAL: text(c, REAL[n], W-60, 70, MED, 30, AMB, .95, an='r', sh=0)
    elif n not in ('title', 'ch2', 'ch3', 'ch4', 'ch5', 'end', 'map', 'orbit'): text(c, '3D punarnirmaan, asli footage nahi', W-60, 70, MED, 27, (.50, .54, .58), .9, an='r', sh=0)
    for a, b, t in CH:
        if a <= T < b: text(c, t, W/2, H-BAR/2+15, SANS, 46, (1, 1, 1), sm((T-a)/.12), an='c', sh=0)
