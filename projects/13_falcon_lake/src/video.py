"""python3 video.py still OUT t1 t2 ...  |  python3 video.py scene NAME [f0 f1 OUT]"""
import sys, subprocess as sp
from kd import *; import scenes; from plan import SC, D3
RW, RH = 1920, 1080; IDX = {n: (a, b) for n, a, b in SC}
def draw(name, f, bg=None):
    a, b = IDX[name]; T = f/FPS; s = cairo.ImageSurface(cairo.FORMAT_RGB24, RW, RH); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_GOOD)
    if bg is not None: g = cairo.ImageSurface.create_for_data(bg, cairo.FORMAT_RGB24, RW, RH); c.set_source_surface(g); c.paint()
    c.scale(1.5, 1.5); c.save(); getattr(scenes, name)(c, T, (f-a)/FPS, (f-a)/(b-a)); c.restore()
    k = min(1, (f-a)/3, (b-f)/3)
    if k < 1: dim(c, .55*(1-k))
    captions(c, T); return s
def bgs(name, f0, n):
    i, o = D3[name]; p = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{f0/FPS+o:.4f}', '-i', f'{P}/build/r3_{i}/out/shots/shot00{i}.mp4', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=sp.PIPE); last = None
    for _ in range(n):
        b = p.stdout.read(RW*RH*4); last = bytearray(b) if len(b) == RW*RH*4 else last; yield last
    p.stdout.close(); p.terminate()
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for t in map(float, sys.argv[3:]):
            f = int(t*FPS); n = next(n for n, a, b in SC if a <= f < b); bg = None
            if n in D3 and os.path.exists(f'{P}/build/r3_{D3[n][0]}/out/shots/shot00{D3[n][0]}.mp4') and os.path.getsize(f'{P}/build/r3_{D3[n][0]}/out/shots/shot00{D3[n][0]}.mp4') > 1000: bg = next(bgs(n, f-IDX[n][0], 1))
            draw(n, f, bg).write_to_png(f'{sys.argv[2]}_{t:06.1f}.png')
    else:
        n = sys.argv[2]; a, b = IDX[n]; f0, f1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (a, b); out = sys.argv[5] if len(sys.argv) > 5 else f'{P}/build/sc/{n}.mp4'
        p = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{RW}x{RH}', '-r', str(FPS), '-i', '-', '-vf', 'noise=alls=3', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-threads', '1', '-pix_fmt', 'yuv420p', out], stdin=sp.PIPE); it = bgs(n, f0-a, f1-f0) if n in D3 else None
        for f in range(f0, f1): p.stdin.write(draw(n, f, next(it) if it else None).get_data())
        p.stdin.close(); sys.exit(p.wait())
