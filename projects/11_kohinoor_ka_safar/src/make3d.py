import json,os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan import SC;from kd import cue,P
S={n:(a,b) for n,a,b in SC};N=['d3_room','d3_throne','d3_cut','d3_end'];t0=S['d3_cut'][0]/30
s=open(P+'/src/shots3d.js').read().replace('__DUR__',json.dumps([(S[n][1]-S[n][0])/30 for n in N])).replace('__ZOOM__',str(round(cue(20)-S['d3_throne'][0]/30-.6,2))).replace('__CUT__',json.dumps([round(cue(64,'dobara')-t0,2),round(cue(65,'lagbhag')-t0,2)]))
open(P+'/build/d3/shots.js','w').write(s)
