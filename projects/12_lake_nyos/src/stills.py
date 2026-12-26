"""stills.py PREFIX frac,frac [first-last scene index or names]"""
import sys,subprocess as sp;from plan import SC;from kd import P
L=[s for s in SC if s[0] in sys.argv[3].split(',')] if len(sys.argv)>3 and '-' not in sys.argv[3] else SC[slice(*map(int,sys.argv[3].split('-')))] if len(sys.argv)>3 else SC
out=[]
for n,a,b in L: m=max(1,round((b-a)/30/float(sys.argv[2]))); out+=[round((a+(b-a)*(i+.75)/m)/30,1) for i in range(m)]
ps=[sp.Popen([sys.executable,P+'/src/video.py','still',P+'/build/st/'+sys.argv[1]]+[str(t) for t in out[i::4]]) for i in range(4)];[p.wait() for p in ps];print(len(out))
