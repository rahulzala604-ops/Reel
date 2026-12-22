"""images/ + cutouts/ -> build/a/*: retouched photos, white-edged paper stickers, paper texture."""
import json,os,cv2,numpy as np
from scipy import ndimage as nd
os.makedirs('build/a',exist_ok=True); rng=np.random.default_rng(4); meta={}
BINDI=dict(fairy=(390,382,5),garden=(415,559,4),laugh=(433,371,7),window=(357,484,5))   # the woman has no bindi
CUT=dict(eyes=1070,jhumka=1070,window=1064); BOTTOM=dict(lantern=1215)
def noise(h,w,s):
    n=cv2.resize(rng.random((h//s+3,w//s+3)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC); return n
for f in sorted(os.listdir('images')):
    n=f[:-4]; im=cv2.imread('images/'+f)[:CUT.get(n,9999)]; h,w=im.shape[:2]
    if n in BINDI:
        x,y,r=BINDI[n]; m=np.zeros((h,w),'u1'); cv2.circle(m,(x,y),r,255,-1); im=cv2.inpaint(im,m,4,cv2.INPAINT_TELEA)
    cv2.imwrite(f'build/a/p_{n}.jpg',im,[1,92]); meta['p_'+n]=[w,h]
    if not os.path.exists('cutouts/'+f): continue
    a=cv2.imread('cutouts/'+f,-1)[...,3].astype('f4')/255
    if n in('street','dawn','daisy'):   # empty backdrop: person painted out, then softly blurred
        m=(cv2.dilate((a>.1).astype('u1'),np.ones((45,45)))*255)
        if n=='daisy': cv2.fillPoly(m,[np.array([[170,150],[480,140],[768,260],[768,900],[560,620],[560,360],[200,330]])],255)
        if n!='daisy': m[1150:]=np.maximum(m[1150:],cv2.dilate(m[1150:],np.ones((60,60))))
        q=cv2.resize(cv2.inpaint(cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA),cv2.resize(m,(w//4,h//4)),6,cv2.INPAINT_TELEA),(w,h),interpolation=cv2.INTER_CUBIC)
        q=cv2.GaussianBlur(q,(0,0),9); s=cv2.GaussianBlur(m,(0,0),12)[...,None]/255.; b=cv2.GaussianBlur(im,(0,0),2)*(1-s)+q*s
        cv2.imwrite(f'build/a/p_{n}bg.jpg',b,[1,92])
    if n=='laugh': m=np.zeros((h,w),'f4'); cv2.ellipse(m,(612,850),(158,140),0,0,360,1,-1); a=np.maximum(a,m)
    if n in BOTTOM: a[BOTTOM[n]:]=0
    a=np.clip((a-.45)/.35,0,1); k=a>.5
    if n in('eyes','laugh'): k2=nd.binary_fill_holes(k); a[k2&~k]=1; k=k2
    lab,c=nd.label(nd.binary_dilation(k,iterations=2)); sz=nd.sum(k,lab,range(1,c+1)); keep=np.isin(lab,1+np.where(sz>.04*max(sz))[0]); a*=keep
    P=60; a=np.pad(a,P); col=np.pad(im,((P,P),(P,P),(0,0)),mode='edge').astype('f4'); H,W=a.shape
    d=nd.distance_transform_edt(a<.5); edge=np.clip(9+noise(H,W,14)*5-d+.5,0,1)           # hand-cut white border
    edge=np.maximum(edge,nd.binary_fill_holes(edge>.5)*(d<14)) if n!='laugh' else edge
    rgb=np.full((H,W,3),(236,246,250),'f4'); rgb=rgb*(1-a[...,None])+col*a[...,None]
    sh=cv2.GaussianBlur(np.roll(edge,(16,10),(0,1)),(0,0),9)*.42; al=edge+sh*(1-edge)
    out=rgb*(edge/np.maximum(al,1e-4))[...,None]+np.array([30,18,28])*(1-edge/np.maximum(al,1e-4))[...,None]
    ys,xs=np.where(al>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    o=np.dstack([np.clip(out,0,255),al*255]).astype('u1')[y0:y1,x0:x1]; cv2.imwrite(f'build/a/s_{n}.png',o); meta['s_'+n]=[int(x1-x0),int(y1-y0),int(x0-P),int(y0-P)]
g=sum(noise(1920,1080,s)*k for s,k in((2,.05),(5,.04),(60,.05),(240,.05))); g=1-(g-g.min())*.9
for _ in range(500):
    x,y=rng.integers(0,1080),rng.integers(0,1920); t=rng.random()*6.28; cv2.line(g,(int(x),int(y)),(int(x+18*np.cos(t)),int(y+18*np.sin(t))),float(rng.choice([.93,1.0])),1,cv2.LINE_AA)
cv2.imwrite('build/a/paper.jpg',np.clip(g*255,0,255).astype('u1'),[1,90]); json.dump(meta,open('build/a/meta.json','w'))
print(meta)
