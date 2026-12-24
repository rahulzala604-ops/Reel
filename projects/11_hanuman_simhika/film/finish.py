"""Frames + score -> finished 1080x1920 reel. python finish.py out.mp4 [every_nth]   (every_nth=2 makes a 12 fps draft)"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/../build'; st = int(sys.argv[2]) if len(sys.argv) > 2 else 1; FPS = 24
LEN = dict(s1=5, s2=3.5, s3=5, s4=5, s5=5, s6=4.5, s7=4, s8=4, s9=3.5, s10=5.5); W, HH = 1080, 1920
def tl(): return [(k, i) for k, v in LEN.items() for i in range(int(v * FPS))]
def font(z, w): 
    f = f'/usr/share/fonts/truetype/noto/NotoSerifDevanagari-{w}.ttf'; return ImageFont.truetype(f, z, layout_engine=ImageFont.Layout.RAQM)
def title():
    im = Image.new('L', (W, HH), 0); d = ImageDraw.Draw(im); d.text((W / 2, 520), 'जय हनुमान', 255, font(170, 'Bold'), 'mm', language='hi'); d.text((W / 2, 668), 'छाया का जाल', 225, font(66, 'SemiBold'), 'mm', language='hi')
    a = np.asarray(im, 'f4') / 255; g = np.asarray(im.filter(ImageFilter.GaussianBlur(26)), 'f4') / 255; return a, g
TA, TG = title(); yy, xx = np.mgrid[0:HH, 0:W].astype('f4'); VIG = 1 - .42 * np.clip(((xx / W - .5) ** 2 * 1.5 + (yy / HH - .5) ** 2 * 1.7), 0, 1)[..., None]
GR = np.random.default_rng(0).normal(0, 1, (8, HH, W)).astype('f4'); GR = np.stack([gaussian_filter(g, .8) for g in GR]) * .022
def raw(s, i): return Image.open(f'{B}/frames/{s}/{i - i % st:04d}.png').convert('RGB')
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def bloom(hi):
    """Wide glows are blurred on a quarter-size copy: same look, much faster."""
    h, w = hi.shape[:2]; q = hi.reshape(h // 4, 4, w // 4, 4, 3).mean((1, 3)); wide = gaussian_filter(q, (4.5, 4.5, 0)) * .5 + gaussian_filter(q, (12.5, 12.5, 0)) * .5
    up = np.stack([np.asarray(Image.fromarray(wide[..., c]).resize((w, h), Image.BICUBIC)) for c in range(3)], -1); return gaussian_filter(hi, (5, 5, 0)) * .45 + up
def frame(n, s, i):
    im = raw(s, i); t = i / FPS
    if s == 's9' and i < 10: im = Image.blend(raw('s8', int(LEN['s8'] * FPS) - 1), im, (i + 1) / 11)
    if s == 's10' and i < 10: im = Image.blend(raw('s9', int(LEN['s9'] * FPS) - 1), im, (i + 1) / 11)
    sm = np.asarray(im, 'f4') / 255; hi = np.clip(sm - .62, 0, 1) * 1.6; bl = bloom(hi)
    up = np.asarray(im.resize((W, HH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 60, 2)), 'f4') / 255
    b = np.asarray(Image.fromarray((np.clip(bl, 0, 1) * 255).astype('u1')).resize((W, HH), Image.BICUBIC), 'f4') / 255
    x = 1 - (1 - up) * (1 - b * np.array([1, .86, .66], 'f4')); x = x * VIG; x = x + (x * x * (3 - 2 * x) - x) * .25; k = 1.0
    if s == 's1': k = ss(0, .8, t)
    if s == 's6': k = 1 - ss(3.72, 3.98, t)
    if s == 's7': k = ss(0, .7, t)
    x = x * k; fl = 0
    if s == 's7': fl = ss(3.55, 3.95, t)
    if s == 's8': fl = 1 - ss(0, .7, t)
    if fl: x = x + (np.array([1, .86, .55], 'f4') - x) * fl
    if s == 's10':
        a = ss(2.0, 3.2, t); x = x * (1 - .35 * a * TG[..., None]); x = x + (np.array([1, .62, .2], 'f4') - x) * np.clip(TG * .55 * a, 0, 1)[..., None]; x = x + (np.array([1, .95, .82], 'f4') - x) * (TA * a)[..., None]; x = x * (1 - ss(5.0, 5.45, t))
    x = x + GR[n % 8][..., None] * k
    return (np.clip(x, 0, 1) * 255).astype('u1').tobytes()
def star(j): return frame(*j)
if __name__ == '__main__':
    from multiprocessing import Pool
    J = [(n, *f) for n, f in enumerate(tl())]; out = sys.argv[1]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-', '-i', f'{H}/../audio/score.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14', '-ar', '48000', '-c:v', 'libx264', '-crf', '20', '-maxrate', '12M', '-bufsize', '24M', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(4) as q:
        for b in q.imap(star, J, chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait()
