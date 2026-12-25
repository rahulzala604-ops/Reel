"""Cartoon avatar in Blender, built from code. blender -b --python avatar.py -- still FRAME out.png | anim outdir start end"""
import bpy, math, random, sys, os
from mathutils import Vector, Matrix, noise
HERE=os.path.dirname(os.path.abspath(__file__)); args=sys.argv[sys.argv.index("--")+1:]
R=math.radians; O=bpy.ops; D=bpy.data; random.seed(4)
O.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection
# ---------- materials
def mat(n,c,rough=.6,sss=0,bump=0,bscale=60,c2=None,nscale=4):
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; b=next(x for x in t.nodes if x.type=="BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=rough
    if sss: b.inputs["Subsurface Weight"].default_value=sss; b.inputs["Subsurface Radius"].default_value=(.12,.05,.03)
    if c2:
        z=t.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=nscale; z.inputs["Detail"].default_value=8; z.inputs["Roughness"].default_value=.65; oc=t.nodes.new("ShaderNodeTexCoord"); t.links.new(oc.outputs["Object"],z.inputs["Vector"])
        r=t.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[1].position=.62
        r.color_ramp.elements[0].color=(*c,1); r.color_ramp.elements[1].color=(*c2,1)
        t.links.new(z.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs["Base Color"])
    if bump:
        z=t.nodes.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value=bscale; z.inputs["Detail"].default_value=6; oc=t.nodes.new("ShaderNodeTexCoord"); t.links.new(oc.outputs["Object"],z.inputs["Vector"])
        u=t.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value=bump; u.inputs["Distance"].default_value=.02
        t.links.new(z.outputs[0],u.inputs["Height"]); t.links.new(u.outputs[0],b.inputs["Normal"])
    return m
SKIN=mat("skin",(.34,.150,.075),.5,.12); HAIR=mat("hair",(.012,.009,.008),.55); BEARD=mat("beard",(.026,.016,.011),.6,bump=.5,bscale=40); SHIRT=mat("shirt",(.026,.027,.021),.85,bump=.25,bscale=45)
PANT=mat("pant",(.66,.60,.49),.85,bump=.3,bscale=30); WHITE=mat("white",(.85,.85,.83),.45); BLACK=mat("black",(.012,.013,.016),.45)
EYE=mat("eye",(.9,.9,.88),.15); IRIS=mat("iris",(.07,.028,.01),.15); LIP=mat("lip",(.27,.085,.06),.5); PEACH=mat("peach",(.95,.42,.26),.6)
GLOW=mat("glint",(1,1,1),.1); GLOW.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=1.5; GLOW.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,1,1,1)
HAIR.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=.22
MOUTH=mat("mouth",(.09,.015,.015),.6)
# ---------- helpers
def add(name,data,m=None,parent=None,loc=(0,0,0),rot=(0,0,0),smooth=True):
    o=D.objects.new(name,data); C.objects.link(o); o.parent=parent; o.location=loc; o.rotation_euler=rot
    if m: data.materials.append(m)
    if smooth and data and data.__class__.__name__=="Mesh":
        for p in data.polygons: p.use_smooth=True
    return o
def joint(name,loc,parent=None): return add(name,None,parent=parent,loc=loc)
def mesh(v,f): me=D.meshes.new("m"); me.from_pydata([tuple(x) for x in v],[],f); me.update(); return me
def lathe(prof,sx=1,sy=1,n=40,wrinkle=0,seed=0):
    # smooth profile, (radius,z) pairs, closed at both ends
    P=[]; q=[prof[0]]+list(prof)+[prof[-1]]
    for i in range(1,len(q)-2):
        for k in range(6):
            t=k/6; P.append(tuple(.5*(2*q[i][j]+(q[i+1][j]-q[i-1][j])*t+(2*q[i-1][j]-5*q[i][j]+4*q[i+1][j]-q[i+2][j])*t*t+(3*q[i][j]-q[i-1][j]-3*q[i+1][j]+q[i+2][j])*t**3) for j in (0,1)))
    P.append(prof[-1]); v=[]
    for r,z in P:
        r=max(r,.0005)
        for a in range(n):
            t=2*math.pi*a/n; x,y=math.cos(t),math.sin(t); w=1+(wrinkle*noise.noise(Vector((x*1.6+seed,y*1.6,z*5))) if wrinkle else 0)
            v.append((r*x*sx*w,r*y*sy*w,z))
    L=len(P); f=[(i*n+a,i*n+(a+1)%n,(i+1)*n+(a+1)%n,(i+1)*n+a) for i in range(L-1) for a in range(n)]
    f+=[tuple(reversed(range(n))),tuple(range((L-1)*n,L*n))]; return mesh(v,f)
def ball(m,parent,loc,scale,rot=(0,0,0),name="ball"):
    me=lathe([(math.cos(t),math.sin(t)) for t in [R(x) for x in range(-90,91,15)]],n=32); o=add(name,me,m,parent,loc,rot); o.scale=scale if hasattr(scale,"__len__") else (scale,)*3; return o
def tube(m,parent,pts,radii,bev=.05,flat=1,name="tube"):
    c=D.curves.new(name,"CURVE"); c.dimensions="3D"; c.bevel_depth=bev; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=8
    s=c.splines.new("NURBS"); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=3
    for p,q,r in zip(s.points,pts,radii): p.co=(*q,1); p.radius=r
    return add(name,c,m,parent)
# ---------- skeleton (joints are empties)
root=joint("root",(0,0,0)); hips=joint("hips",(0,0,1.02),root); chest=joint("chest",(0,0,.1),hips); neck=joint("neck",(0,0,.98),chest); head=joint("head",(0,-.02,.62),neck)
# ---------- head
HR=.60
def surf(az,el,k=1.0):
    x,y,z=math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)
    w=1+.10*math.exp(-((z+.45)/.28)**2) if z<0 else 1+.10*math.exp(-(.45/.28)**2)*(1-z)
    chin=.05*math.exp(-((az)/.5)**2)*math.exp(-((el+1.0)/.35)**2) if abs(az)<1.6 else 0
    return Vector((x*.98*w*k*HR,(y*.96*w-chin)*k*HR,(z*1.10)*k*HR))
def shell(keep,off,na=200,ne=120):
    v,idx,f=[],{},[]
    def vid(i,j):
        i%=na
        if (i,j) not in idx:
            a=-math.pi+2*math.pi*i/na; e=-math.pi/2+math.pi*j/ne; idx[i,j]=len(v); v.append(surf(a,e,off(a,e)))
        return idx[i,j]
    for i in range(na):
        for j in range(ne):
            a=-math.pi+2*math.pi*(i+.5)/na; e=-math.pi/2+math.pi*(j+.5)/ne
            if keep(a,e): f.append((vid(i,j),vid(i+1,j),vid(i+1,j+1),vid(i,j+1)))
    return mesh(v,f)
add("skull",shell(lambda a,e:True,lambda a,e:1,96,64),SKIN,head)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
# beard: grows from sideburns, along the jaw, under the mouth
def beardtop(a):
    a=abs(a); return -.80+.10*sst(.18,.36,a)+.13*sst(.45,.95,a)+.80*sst(1.02,1.36,a)
def bk(a,e): 
    lo=-1.28+.0*a
    return min((beardtop(a)-e)/.10,(1.52-abs(a))/.12,(e-lo)/.2)
def boff(a,e): return .988+.036*sst(0,1,bk(a,e))+.007*noise.noise(Vector((a*26,e*8,0)))
add("beard",shell(lambda a,e:bk(a,e)>0,boff,320,200),BEARD,head)
# hair cap: short sides, volume on top, fringe swept to one side
def hairline(a):
    s=abs(a); return .60-.05*math.sin(a*2)-.60*sst(.85,1.25,s)-.45*sst(1.55,2.1,s)-.12*sst(2.1,3,s)
def hk(a,e): return (e-hairline(a))/.14
def hoff(a,e):
    top=sst(.1,1.0,e); return .985+sst(0,1,hk(a,e))*(.05+.13*top)+.022*top*math.sin(a*9+3*math.sin(e*3))*math.cos(e)+.008*noise.noise(Vector((a*20,e*5,3)))
add("hair",shell(lambda a,e:hk(a,e)>0,hoff,320,200),HAIR,head)
for i in range(11):   # fringe locks
    a=-.80+i*.155; b=a+.17+random.uniform(-.03,.05); e0=1.02; e1=.50+.06*math.sin(i*1.9)+.05*abs(a)
    pts=[surf(a-.18,e0,1.15),surf(a-.06,.86,1.19),surf(a+.06,.70,1.14),surf(b,e1,1.045)]
    tube(HAIR,head,pts,[.9,1.25,1.0,.12],bev=.075,name="lock")
for s in (-1,1):
    e=ball(SKIN,head,surf(s*1.60,-.10,1.02),(.055,.10,.15),(0,R(s*10),R(s*-22)),"ear"); ball(LIP,head,surf(s*1.56,-.10,1.09),(.018,.05,.085),(0,0,R(s*-22)),"earin")
eyes=[]
for s in (-1,1):
    p=surf(s*.40,.02,.955); j=joint("eye",p,head); j.rotation_euler=(R(-2),0,s*.34); eyes.append(j)
    ball(EYE,j,(0,0,0),(.118,.055,.132)); ir=joint("look",(0,-.044,0),j); eyes.append(ir)
    ball(IRIS,ir,(0,0,0),(.070,.022,.078)); ball(BLACK,ir,(0,-.013,0),(.038,.014,.042)); ball(GLOW,ir,(.024,-.026,.030),(.015,.006,.017))
    # upper lash line
    tube(BLACK,j,[Vector((x*.118,-.050+.018*x*x,.118-.075*x*x)) for x in (-1.08,-.5,0,.5,1.08)],[.4,1,1.1,1,.4],bev=.016,name="lash")
brows=[]
for s in (-1,1):
    b=joint("brow",(0,0,0),head); brows.append(b)
    tube(HAIR,b,[surf(s*x,e,1.03) for x,e in ((.17,.335),(.32,.40),(.50,.40),(.68,.30))],[.85,1.15,1,.25],bev=.036,name="browt")
ball(SKIN,head,surf(0,-.17,1.03),(.072,.085,.070),name="nose"); ball(SKIN,head,surf(0,-.02,1.0),(.045,.05,.13),(R(-10),0,0),name="bridge")
for s in (-1,1): ball(SKIN,head,surf(s*.10,-.20,1.015),(.045,.05,.042),name="nostril")
for s in (-1,1):   # moustache joins the beard at the corners
    tube(BEARD,head,[surf(s*x,e,1.03) for x,e in ((.015,-.315),(.14,-.325),(.27,-.40),(.345,-.58),(.33,-.92))],[.6,1.0,.95,.85,.7],bev=.034,name="mous")
# smile: open mouth with teeth
def lens(w,up,dn,k,c=-.47,n=24):
    top=[surf(-w+2*w*i/n,c+up*(1-(2*i/n-1)**2)+.045*(2*i/n-1)**2,k) for i in range(n+1)]; bot=[surf(-w+2*w*i/n,c-dn*(1-(2*i/n-1)**2)+.045*(2*i/n-1)**2,k) for i in range(n+1)]
    return mesh(top+bot,[(i,i+1,n+2+i,n+1+i) for i in range(n)])
add("mouth",lens(.23,.005,.115,1.012),MOUTH,head); add("teeth",lens(.20,.004,.055,1.020),WHITE,head)
tube(LIP,head,[surf(-.23+.46*i/8,-.47-.120*(1-(i/4-1)**2)+.045*(i/4-1)**2,1.018) for i in range(9)],[.4,.8,1,1.15,1.2,1.15,1,.8,.4],bev=.017,name="lowlip")
# ---------- body
add("neckm",lathe([(.17,-.12),(.165,.05),(.18,.22)]),SKIN,neck)
torso=add("torso",lathe([(.02,-.20),(.36,-.20),(.435,-.18),(.44,.05),(.43,.35),(.45,.62),(.40,.82),(.26,.93),(.19,.965),(.175,.955)],1.0,.70,64,.05,2),SHIRT,chest)
tube(SHIRT,chest,[Vector((.195*math.cos(t),.15*math.sin(t),.955-.025*-math.sin(t)*-1)) for t in [i*math.pi/8 for i in range(17)]],[1]*17,bev=.024,name="collar")
tx=D.curves.new("t","FONT"); tx.body="FREAK"; tx.size=.135; tx.align_x="CENTER"; tx.extrude=.035; tx.bevel_depth=.004; tx.offset=.004
add("txt",tx,PEACH,chest,(0,-.305,.50),(R(86),0,0))
add("pelvis",lathe([(.02,-.22),(.25,-.18),(.35,-.02),(.37,.10)],1,.72,48),PANT,hips)
def limb(side):
    s=side; sh=joint(f"sh{s}",(s*.40,0,.74),chest)
    add("sleeve",lathe([(.02,.10),(.12,.085),(.175,.0),(.185,-.18),(.20,-.38),(.185,-.385),(.10,-.36)],1,.95,40,.06,5+s),SHIRT,sh)
    add("upper",lathe([(.09,0),(.10,-.3),(.092,-.48),(.085,-.52),(.03,-.58)]),SKIN,sh)
    el=joint(f"el{s}",(0,0,-.50),sh); add("fore",lathe([(.03,.08),(.085,.03),(.095,-.10),(.075,-.32),(.065,-.42)]),SKIN,el)
    wr=joint(f"wr{s}",(0,0,-.42),el)
    ball(SKIN,wr,(0,0,-.10),(.058,.098,.115),name="palm")
    for i in range(4):
        y=-.072+i*.048; l=(.13,.155,.15,.115)[i]
        tube(SKIN,wr,[Vector((0,y*.95,-.13)),Vector((-s*.008,y*1.12,-.19-l*.4)),Vector((-s*.022,y*1.2,-.19-l))],[1,1,.85],bev=.027,name="finger"); ball(SKIN,wr,(-s*.022,y*1.2,-.19-l),.0235)
    tube(SKIN,wr,[Vector((0,-.05,-.05)),Vector((-s*.01,-.115,-.10)),Vector((-s*.015,-.150,-.175))],[1.2,1.1,.9],bev=.030,name="thumb"); ball(SKIN,wr,(-s*.015,-.150,-.175),.028)
    return sh,el,wr
shR,elR,wrR=limb(-1); shL,elL,wrL=limb(1)
add("strap",lathe([(.066,-.03),(.079,-.03),(.079,.03),(.066,.03)]),BLACK,elL,(0,0,-.37)); w=ball(BLACK,elL,(.078,0,-.37),(.022,.055,.062)); w.name="watch"
legs=[]
for s in (-1,1):
    hp=joint(f"hip{s}",(s*.185,0,-.06),hips); legs.append(hp)
    add("leg",lathe([(.02,.06),(.18,.02),(.195,-.15),(.175,-.42),(.165,-.62),(.17,-.78),(.155,-.80),(.05,-.79)],1,1,40,.07,s*7),PANT,hp)
    ft=joint(f"ft{s}",(0,0,-.80),hp); ft.rotation_euler=(0,0,s*.22)
    def shoe(z0,z1,kx,ky,m,cut=None,name="shoe",p=2.6):
        n=48; v=[]; prof=[(.0,z0),(.94,z0),(1,z0+.02),(1,(z0+z1)/2),(.96,z1-.015),(.6,z1)]
        for r,z in prof:
            for i in range(n):
                t=2*math.pi*i/n; c,q=math.cos(t),math.sin(t); x=abs(c)**(2/p)*math.copysign(1,c); y=abs(q)**(2/p)*math.copysign(1,q)
                v.append((x*kx*r*(1.08 if y<0 else .92),y*ky*r-.09,z))
        f=[(i*n+a,i*n+(a+1)%n,(i+1)*n+(a+1)%n,(i+1)*n+a) for i in range(len(prof)-1) for a in range(n)]+[tuple(range((len(prof)-1)*n,len(prof)*n))]
        return add(name,mesh(v,f),m,ft)
    shoe(-.16,-.095,.135,.255,WHITE,name="sole"); ball(WHITE,ft,(0,-.10,-.085),(.125,.235,.105),name="upper"); ball(BLACK,ft,(0,-.245,-.088),(.118,.098,.075),name="toe"); ball(BLACK,ft,(0,.05,-.045),(.122,.10,.10),name="heel")
    add("cuff",lathe([(.10,-.06),(.125,-.05),(.12,.05),(.10,.06)]),WHITE,ft)
    for k in range(4):
        y=-.215+k*.045; z=-.012+k*.017
        tube(WHITE,ft,[Vector((-.065,y,z-.022)),Vector((0,y-.01,z+.008)),Vector((.065,y,z-.022))],[1,1,1],bev=.012,name="lace")
# ---------- world: rock, sea, far hills
def terrain(nx,ny,fn,m,name): 
    v=[fn(i/(nx-1),j/(ny-1)) for j in range(ny) for i in range(nx)]; return add(name,mesh(v,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]),m)
ROCK=mat("rock",(.055,.048,.042),.95,bump=1,bscale=7,c2=(.20,.19,.155),nscale=2.2); ROCK.node_tree.nodes["Bump"].inputs["Distance"].default_value=.09; GRASS=mat("grass",(.018,.045,.012),.95,bump=1,bscale=1.2,c2=(.07,.095,.028),nscale=.22); GRASS.node_tree.nodes["Bump"].inputs["Distance"].default_value=.6
def rock(u,w):
    x=(u-.5)*9; y=-5+w*7.2; edge=max(0,(math.hypot(x*.62,(y+1.6)*.62)-1.75+.35*noise.noise(Vector((x*.9,y*.9,1)))))
    flat=sst(.55,1.5,math.hypot(x,y+.1)); z=.13*flat*noise.fractal(Vector((x*1.1,y*1.1,0)),1,2,4)-1.5*edge**1.3+.38*flat*round(3*abs(noise.noise(Vector((x*.7,y*.5,5)))))/3+.05*noise.noise(Vector((x*5,y*5,2)))*flat
    return (x,y,z-.0)
terrain(170,150,rock,ROCK,"rock")
SEA=mat("sea",(.012,.075,.095),.12,bump=.7,bscale=.9); b=SEA.node_tree.nodes["Bump"]; b.inputs["Distance"].default_value=.12
sea=add("sea",mesh([(-400,-30,-6),(400,-30,-6),(400,900,-6),(-400,900,-6)],[(0,1,2,3)]),SEA)
def hill(x0,y0,lx,ly,h,sd):
    def f(u,w):
        x,y=(u-.5)*2,(w-.5)*2; r=math.hypot(x,y); e=max(0,1-r**2.2)
        return (x0+x*lx,y0+y*ly,-7+h*e*(1+.35*noise.fractal(Vector((x*2.2+sd,y*2.2,sd)),1,2,5)))
    return f
terrain(110,90,hill(-34,58,30,20,14,2),GRASS,"hill1"); terrain(110,90,hill(-62,120,60,34,24,9),GRASS,"hill2"); terrain(90,70,hill(88,190,44,22,13,5),GRASS,"hill3")
# ---------- light + sky
W=D.worlds.new("w"); S.world=W; W.use_nodes=True; t=W.node_tree; bg=next(n for n in t.nodes if n.type=="BACKGROUND"); e=t.nodes.new("ShaderNodeTexEnvironment"); e.image=D.images.load(os.path.join(HERE,"build/sky.hdr"))
mp=t.nodes.new("ShaderNodeMapping"); tc=t.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value[2]=R(float(os.environ.get("SKY","0"))); t.links.new(tc.outputs["Generated"],mp.inputs[0]); t.links.new(mp.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.9
def area(loc,target,size,power,col):
    l=D.lights.new("a","AREA"); l.size=size; l.energy=power; l.color=col; o=add("a",l,loc=loc); o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
area((-3.6,-4.5,4.6),(0,0,1.7),2.0,420,(1,.86,.70)); area((4,-3,2.6),(0,0,1.8),3,90,(.72,.84,1)); area((2.6,3.0,4.2),(0,0,2.1),1.8,110,(1,.66,.38))
# ---------- animation, 24 fps, 8 s
S.render.fps=24; S.frame_start=1; S.frame_end=192
def key(o,path,rows):
    for f,v in rows: setattr(o,path,v); o.keyframe_insert(path,frame=f)
def rot(o,rows): key(o,"rotation_euler",[(f,tuple(R(x) for x in v)) for f,v in rows])
bz=1.02
key(hips,"location",[(1,(0,0,bz)),(24,(.0,0,bz-.012)),(48,(0,0,bz)),(72,(.02,0,bz-.012)),(96,(.02,0,bz)),(118,(0,0,bz-.0)),(126,(0,0,bz-.02)),(192,(0,0,bz))])
key(root,"location",[(1,(0,0,0)),(133,(0,0,0)),(139,(0,0,.34)),(145,(0,0,0)),(192,(0,0,0))])
key(torso,"scale",[(f,(1,1+.02*((f//24)%2),1)) for f in range(1,193,24)])
key(root,"scale",[(1,(1,1,1)),(122,(1,1,1)),(130,(1.05,1.05,.91)),(136,(.97,.97,1.05)),(143,(1,1,1)),(147,(1.05,1.05,.92)),(154,(1,1,1)),(192,(1,1,1))])
rot(root,[(1,(0,0,16)),(26,(0,0,16)),(42,(0,0,0)),(192,(0,0,0))])
rot(neck,[(1,(-2,0,34)),(24,(-2,2,36)),(40,(3,0,-2)),(52,(0,-7,0)),(76,(0,-9,3)),(100,(0,-6,0)),(120,(4,0,0)),(136,(-6,0,0)),(150,(3,0,0)),(168,(0,7,-3)),(192,(0,6,-2))])
rot(chest,[(1,(0,0,4)),(40,(0,0,0)),(56,(0,3,0)),(100,(0,3,0)),(120,(5,0,0)),(136,(-4,0,0)),(150,(2,0,0)),(192,(0,-1,0))])
# right arm waves (rotation about Y lifts it sideways)
restR,restL=(4,10,0),(4,-10,0)
rot(shR,[(1,restR),(38,restR),(54,(-22,108,0)),(100,(-22,108,0)),(116,restR),(126,(18,18,0)),(138,(-14,122,0)),(148,(-14,116,0)),(164,restR),(192,(5,11,0))])
rot(elR,[(1,(-14,0,0)),(38,(-14,0,0)),(54,(0,22,0)),(62,(0,56,0)),(70,(0,14,0)),(78,(0,56,0)),(86,(0,14,0)),(94,(0,54,0)),(101,(0,25,0)),(116,(-14,0,0)),(126,(-30,0,0)),(138,(0,16,0)),(148,(0,22,0)),(164,(-14,0,0)),(192,(-16,0,0))])
rot(wrR,[(1,(0,0,0)),(38,(0,0,0)),(54,(0,-8,90)),(62,(0,10,90)),(70,(0,-10,90)),(78,(0,10,90)),(86,(0,-10,90)),(100,(0,0,90)),(116,(0,0,0)),(126,(0,0,0)),(138,(0,0,90)),(148,(0,0,90)),(164,(0,0,0)),(192,(0,0,0))])
rot(wrL,[(1,(0,0,0)),(126,(0,0,0)),(138,(0,0,-90)),(148,(0,0,-90)),(164,(0,0,0)),(192,(0,0,0))])
rot(shL,[(1,restL),(24,(5,-11,0)),(100,restL),(118,restL),(126,(18,-18,0)),(138,(-14,-122,0)),(148,(-14,-116,0)),(164,restL),(192,(5,-11,0))])
rot(elL,[(1,(-14,0,0)),(118,(-14,0,0)),(126,(-30,0,0)),(138,(0,-16,0)),(148,(0,-22,0)),(164,(-14,0,0)),(192,(-16,0,0))])
for i,l in enumerate(legs):
    s=-1 if i==0 else 1; rot(l,[(1,(0,-s*5,0)),(133,(0,-s*5,0)),(139,(-10*s-4,-s*9,0)),(145,(0,-s*5,0)),(192,(0,-s*5,0))])
for j in eyes[0::2]:
    rows=[(1,(1,1,1))]
    for f in (30,72,112,160): rows+=[(f-3,(1,1,1)),(f,(1,1,.08)),(f+3,(1,1,1))]
    key(j,"scale",rows)
for j in eyes[1::2]: key(j,"location",[(1,(.030,-.044,.004)),(26,(.030,-.044,.004)),(33,(0,-.046,0)),(192,(0,-.046,0))])
for b in brows: key(b,"location",[(1,(0,0,0)),(46,(0,0,0)),(54,(0,-.004,.030)),(100,(0,0,.018)),(128,(0,0,-.005)),(138,(0,-.004,.035)),(158,(0,0,.01)),(192,(0,0,.01))])
cam=D.cameras.new("c"); cam.lens=50; co=add("cam",cam); S.camera=co; tgt=joint("tgt",(0,0,1.55)); k=co.constraints.new("TRACK_TO"); k.target=tgt; k.track_axis="TRACK_NEGATIVE_Z"; k.up_axis="UP_Y"
key(co,"location",[(1,(2.6,-8.6,2.3)),(100,(0.4,-7.4,2.0)),(139,(0,-7.6,2.0)),(192,(-.4,-5.9,2.15))]); key(tgt,"location",[(1,(0,0,1.65)),(100,(0,0,1.72)),(139,(0,0,1.95)),(192,(0,0,1.95))])
cam.dof.use_dof=True; cam.dof.focus_object=tgt; cam.dof.aperture_fstop=1.2
# ---------- render
S.render.engine="CYCLES"; S.cycles.samples=int(os.environ.get("SPP","24")); S.cycles.max_bounces=4; S.cycles.use_adaptive_sampling=True; S.render.use_persistent_data=True
try: S.cycles.use_denoising=True; S.cycles.denoiser="OPENIMAGEDENOISE"
except Exception as x: S.cycles.use_denoising=False; print("NO OIDN",x)
S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=-.05
S.render.resolution_x,S.render.resolution_y=720,1280; S.render.resolution_percentage=int(os.environ.get("PCT","100")); S.render.use_motion_blur=False
if args[0]=="still":
    for f in args[1].split(","): S.frame_set(int(f)); S.render.filepath=args[2].replace("#",f); O.render.render(write_still=True)
elif args[0]=="save": O.file.pack_all(); O.wm.save_as_mainfile(filepath=args[1])
else: S.frame_start,S.frame_end=int(args[2]),int(args[3]); S.render.filepath=args[1]+"/f"; S.render.use_overwrite=False; O.render.render(animation=True)
