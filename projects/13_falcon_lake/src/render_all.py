"""Renders every scene in chunks of ~150 frames on N workers. render_all.py N [2d|3d|scene,scene]"""
import sys, subprocess as sp, os
from concurrent.futures import ThreadPoolExecutor
from plan import SC; from kd import P
w = sys.argv[2] if len(sys.argv) > 2 else 'all'; J = []
for n, a, b in SC:
    if (w == '2d' and n[:3] == 'd3_') or (w == '3d' and n[:3] != 'd3_') or (w not in ('all', '2d', '3d') and n not in w.split(',')): continue
    k = max(1, round((b-a)/150)); e = [a+round((b-a)*i/k) for i in range(k+1)]; J += [(n, x, y) for x, y in zip(e, e[1:])]
def go(j):
    n, a, b = j; o = f'{P}/build/sc/{a:05d}_{b:05d}_{n}.mp4'; r = sp.run([sys.executable, P+'/src/video.py', 'scene', n, str(a), str(b), o+'.tmp.mp4']); 
    if r.returncode == 0: os.replace(o+'.tmp.mp4', o)
    else: print('FAIL', j, flush=True)
    return r.returncode
with ThreadPoolExecutor(int(sys.argv[1])) as ex: r = list(ex.map(go, sorted(J, key=lambda j: j[1]-j[2])))
print('chunks', len(r), 'failed', sum(map(bool, r)))
