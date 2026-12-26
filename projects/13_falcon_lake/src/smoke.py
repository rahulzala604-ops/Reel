"""draws every 2D+overlay scene small at many times; prints exceptions"""
import sys,cairo,traceback,scenes
from plan import SC
from kd import captions
from concurrent.futures import ProcessPoolExecutor
def go(x):
    n,a,b=x
    for f in sorted(set([a,b-1]+list(range(a,b,20)))):
        c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,320,180));c.scale(.25,.25)
        try:
            getattr(scenes,n)(c,f/30,(f-a)/30,(f-a)/(b-a)); assert c.status() in (0,None) if hasattr(c,'status') else 1
            c.identity_matrix();captions(c,f/30)
        except Exception as e: tb=traceback.extract_tb(e.__traceback__)[-1];return f'{n} {f/30:.1f} {type(e).__name__} {e} | {tb.name}:{tb.lineno}'
if __name__=='__main__':
    with ProcessPoolExecutor(2) as p:
        r=[x for x in p.map(go,SC) if x];print(len(SC),'scenes, errors',len(r));print('\n'.join(r))
