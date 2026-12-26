import json,os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan import Q3,D3L;from kd import P
open(P+'/build/d3/shots.js','w').write(open(P+'/src/shots3d.js').read().replace('__DUR__',json.dumps([round(d+.1,2) for d in D3L])).replace('__CUE__',json.dumps(Q3)))
