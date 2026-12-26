"""Films the 3D shots (longest first) with N browsers side by side -> build/r3/NAME.mp4.  render3d.py N [names]"""
import sys, subprocess as sp, os
from concurrent.futures import ThreadPoolExecutor
from plan import F, P
n = sys.argv[2].split(',') if len(sys.argv) > 2 else list(F); n.sort(key=lambda s: F[s][0]-F[s][1]); os.makedirs(P+'/build/r3', exist_ok=True)
env = dict(os.environ, NODE_PATH=sp.check_output(['npm', 'root', '-g'], text=True).strip())
def go(s): r = sp.run(['node', P+'/cine/render.js', 'film', P+'/build/r3', s], env=env, capture_output=True, text=True); print(r.stdout.strip() or r.stderr[-300:], flush=True); return r.returncode
with ThreadPoolExecutor(int(sys.argv[1])) as ex: r = list(ex.map(go, n))
print('shots', len(r), 'failed', sum(map(bool, r)))
