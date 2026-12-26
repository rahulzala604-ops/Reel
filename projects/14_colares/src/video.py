"""3D picture + overlay -> film.   video.py still OUT t1 t2 ..  |  video.py part NAME [f0 f1 OUT]   (f = frames inside the shot)"""
import sys, subprocess as sp, cairo, os
from plan import F, SH, FPS, P
from overlay import draw, W, H, BAR
PH = 864
def frames(n, f0, k):
    p = sp.Popen(['ffmpeg', '-v', 'error', '-ss', f'{f0/FPS:.4f}', '-i', f'{P}/build/r3/{n}.mp4', '-frames:v', str(k), '-vf', f'pad={W}:{H}:0:{BAR}', '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-'], stdout=sp.PIPE); last = None
    for _ in range(k):
        b = p.stdout.read(W*H*4); last = bytearray(b) if len(b) == W*H*4 else last; yield bytearray(last)
    p.stdout.close(); p.wait()
def comp(b, n, f): s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); draw(c, (F[n][0]+f)/FPS, n); s.flush(); return s
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for t in map(float, sys.argv[3:]):
            f = int(t*FPS); n = next(n for n, (a, b) in F.items() if a <= f < b)
            if not os.path.exists(f'{P}/build/r3/{n}.mp4'): print('not filmed', n); continue
            comp(next(frames(n, f-F[n][0], 1)), n, f-F[n][0]).write_to_png(f'{sys.argv[2]}_{t:06.1f}.png')
    else:
        n = sys.argv[2]; L = F[n][1]-F[n][0]; f0, f1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, L); o = sys.argv[5] if len(sys.argv) > 5 else f'{P}/build/sc/{F[n][0]+f0:05d}_{F[n][0]+f1:05d}_{n}.mp4'
        p = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '1', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', o+'.tmp.mp4'], stdin=sp.PIPE)
        for i, b in enumerate(frames(n, f0, f1-f0)): comp(b, n, f0+i); p.stdin.write(b)
        p.stdin.close(); r = p.wait(); r == 0 and os.replace(o+'.tmp.mp4', o); sys.exit(r)
