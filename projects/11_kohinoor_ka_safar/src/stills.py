import sys,subprocess as sp,os;from plan import SC;from kd import P
fr=[float(x) for x in sys.argv[2].split(',')];ts=[round((a+(b-a)*f)/30,1) for n,a,b in SC if (len(sys.argv)<4 or n in sys.argv[3].split(',')) for f in fr]
ps=[sp.Popen([sys.executable,P+'/src/video.py','still',P+'/build/st/'+sys.argv[1]]+[str(t) for t in ts[i::4]]) for i in range(4)];[p.wait() for p in ps]
