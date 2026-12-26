"""Match SPOKEN.txt lines to whisper word times (build/words.json) -> timing.json"""
import json,re
R=json.load(open('build/words.json'));W=[w for g in R for w in g['w']]
L=[l.strip() for l in open('SPOKEN.txt') if l.strip() and not l.startswith('---')]
D=dict(zip('कखगघचछजझटठडढणतथदधनपफबभमरलवशषसहङञड़ढ़ज़फ़क़ख़ग़','kkggccjjttddnttddnpfbbmrlbsssh'));D.update({'ं':'n','ँ':'n','व':'','य':'','ह':'','ज़':'j','ङ':'n','ञ':'n','फ':'f','ळ':'l','ऱ':'r'})
num={'1628':'sola','1739':'satra','1747':'satra','1813':'atara','1849':'atara','1850':'atara','1851':'atara','2016':'dojar','2023':'dojar'}
def dv(s):
    if not re.search('[\u0900-\u097f]',s): return ro(s)
    return ''.join(D.get(c,'') for c in s)
def ro(s):
    s=s.lower();
    s=re.sub(r'\d+','#',s)
    for a,b in(('ksh','ks'),('ch','C'),('ph','f'),('sh','s'),('th','t'),('dh','d'),('kh','k'),('gh','g'),('bh','b'),('jh','j')):s=s.replace(a,b)
    s=s.replace('c','k').replace('C','c').replace('q','k').replace('z','j').replace('x','ks')
    return re.sub(r'(.)\1',r'\1',re.sub(r'[^kgcjtdnpfbmrls#]','',s))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(q[-1]+1,p[j]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
w=[dv(x[2]) for x in W];l=[ro(x) for x in L];n=len(W)
tot=sum(map(len,l));acc=0;exp=[0]
for x in l:acc+=len(x);exp.append(acc/tot*n)
INF=1e9;dp={0:(0,None)};back=[]
for i,x in enumerate(l):
    nd={};nw=len(L[i].split())
    for j,(c,_) in dp.items():
        for k in range(j+max(1,int(nw*.55)),min(n,j+int(nw*1.6)+3)+1):
            if abs(k-exp[i+1])>45:continue
            gap=(W[k][0]-W[k-1][1]) if k<n else 1
            v=c+lev(x,''.join(w[j:k]))-min(gap,.6)*2
            if v<nd.get(k,(INF,))[0]:nd[k]=(v,j)
    back.append(nd);dp=nd
k=n;cut=[n]
for nd in reversed(back):k=nd[k][1];cut.append(k)
cut=cut[::-1]
sil=[(float(e)-float(d),float(e)) for e,d in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',open('build/sil.txt').read())]
out=[]
for i,x in enumerate(L):
    s=W[cut[i]][0];c=[e for a,e in sil if a-.5<=s<=e+.35]
    if c and i:s=min(c,key=lambda e:abs(e-s))-.05
    out.append(dict(i=i,s=round(max(s,0),2),e=W[cut[i+1]-1][1],t=x,w=W[cut[i]:cut[i+1]]))
json.dump(out,open('timing.json','w'),ensure_ascii=False,indent=0)
for o in out:print(o['i'],o['s'],o['e'],o['t'][:42],'|',' '.join(x[2] for x in o['w'][:3]),'..',o['w'][-1][2])
# "25 May ko" was glued to line 144: move the split to the pause before it
if len(out)>145 and out[144]['e']>524:
    c=[w for w in out[144]['w'] if w[0]>=523.2]; out[144]['w']=[w for w in out[144]['w'] if w[0]<523.2]; out[144]['e']=523.0; out[145]['w']=[[523.35,523.9,'25']]+c+out[145]['w']; out[145]['s']=523.3
    json.dump(out,open('timing.json','w'),ensure_ascii=False,indent=0)
