import json,os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan import SC;from kd import TM,P
S={n:(a,b) for n,a,b in SC};N=['d3_night','d3_day','d3_erupt','d3_flow','d3_red'];d=[(S[n][1]-S[n][0])/30 for n in N];d[1]=max(d[1],(S['d3_day2'][1]-S['d3_day2'][0])/30)
open(P+'/build/d3/shots.js','w').write(open(P+'/src/shots3d.js').read().replace('__DUR__',json.dumps(d)).replace('__TE__',str(round(TM[51]['s']-S['d3_erupt'][0]/30+.3,2))));print(d)
