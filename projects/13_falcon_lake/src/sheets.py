"""contact sheets of every 2D scene at two moments: python3 sheets.py outdir [scene ...]"""
import sys,os,cairo,scenes,math
from plan import SC,D3
from kd import *
from concurrent.futures import ProcessPoolExecutor
def go(x):
    (n,a,b),q=x;f=int(a+(b-a)*q);s=cairo.ImageSurface(cairo.FORMAT_RGB24,640,360);c=cairo.Context(s);c.scale(.5,.5)
    if n in D3: c.set_source_rgb(.3,.38,.34);c.paint()
    getattr(scenes,n)(c,f/30,(f-a)/30,(f-a)/(b-a));c.identity_matrix();c.scale(.5,.5);captions(c,f/30);c.identity_matrix();c.set_source_rgb(1,1,0);c.set_font_size(15);c.move_to(4,352);c.show_text(f'{n} {f/30:.1f}');s.flush();return bytes(s.get_data())
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True);L=[s for s in SC if (s[0] in sys.argv[2:] if len(sys.argv)>2 else True)]
    J=[(s,q) for s in L for q in ((.3,.62,.93) if s[2]-s[1]>200 else (.4,.9))]
    with ProcessPoolExecutor(3) as p: R=list(p.map(go,J))
    for k in range(0,len(R),15):
        S=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1800);c=cairo.Context(S)
        for i,r in enumerate(R[k:k+15]): im=cairo.ImageSurface.create_for_data(bytearray(r),cairo.FORMAT_RGB24,640,360);c.set_source_surface(im,i%3*640,i//3*360);c.paint()
        S.write_to_png(f'{o}/{k//15:02d}.png')
    print(len(R),'stills',len(range(0,len(R),15)),'sheets')
