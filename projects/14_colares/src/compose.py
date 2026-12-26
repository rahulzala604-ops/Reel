"""Overlay pass for all shots, N at once -> build/sc/START_END_shot.mp4.  compose.py N [names]"""
import sys, glob, os, subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from plan import F, P
os.makedirs(P+'/build/sc', exist_ok=True); J = []
for n in sys.argv[2].split(',') if len(sys.argv) > 2 else F:
    a, b = F[n]; [os.remove(f) for f in glob.glob(f'{P}/build/sc/*_{n}.mp4')]; J += [(n, i, min(i+240, b-a)) for i in range(0, b-a, 240)]
J.sort(key=lambda j: j[1]-j[2])
def go(j): n, i, k = j; return sp.run([sys.executable, P+'/src/video.py', 'part', n, str(i), str(k), f'{P}/build/sc/{F[n][0]+i:05d}_{F[n][0]+k:05d}_{n}.mp4']).returncode
with ThreadPoolExecutor(int(sys.argv[1])) as ex: r = list(ex.map(go, J))
print('pieces', len(r), 'failed', sum(map(bool, r)))
