#version 330
uniform vec2 R; uniform float T, FOC, FLASH, HH, HB, HI, HE, WET, TEMPLE;
uniform vec3 CP, CR, CU, CF; uniform float LI[14]; uniform float LH[14]; uniform float LB[14];
out vec4 O;
const float W=1.15, L=1.7, Z0=1.5; const vec3 HW=vec3(0,.655,-.10);
float h1(float n){return fract(sin(n*127.1)*43758.5453);}
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return .55*ns(p)+.3*ns(p*2.1+7.)+.15*ns(p*4.3+3.);}
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
float rb(vec3 p,vec3 b,float r){return box(p,b-r)-r;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
vec3 lp(int i){return vec3((i%2==0?-1.:1.)*(W-.20),.445,Z0+L*float(i/2));}
// clay lamp, origin at wick tip, spout toward -z
float lamp(vec3 p){
  p.y+=.045; float a=max(-p.z,0.); vec3 q=p; q.x*=1.+a*3.2; q.z=p.z>0.?p.z-.0:p.z*.80; q.z-=.055;
  float s=length(q*vec3(1,1.35,1))-.135; float inn=length((q-vec3(0,.030,0))*vec3(1,1.25,1))-.118;
  float d=max(max(s,p.y-.018),-inn); d=max(d,-(p.y+.085));
  float w=length(vec2(length(p.xz)-.0,max(abs(p.y-.018)-.022,0.)))-.008; return min(d*.75,w);
}
vec2 u2(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 map(vec3 p){
  vec2 r=vec2(p.y+.012*0.,1.);
  // hero pedestal: worn stone step
  if(p.z<1.){ float d=rb(p-vec3(0,.27,-.03),vec3(.27,.275,.25),.035); d=min(d,rb(p-vec3(0,.06,-.03),vec3(.36,.07,.34),.03));
    r=u2(r,vec2(d,2.)); vec3 q=p-HW; float b=length(q)-.3; r=u2(r,b>.1?vec2(b,3.):vec2(lamp(q),3.)); }
  if(p.z<12.6){
    float sd=sign(p.x),ax=abs(p.x),c=clamp(floor((p.z-Z0)/L+.5),-3.,6.),z=p.z-Z0-L*c,h=h1(c*2.+sd+20.);
    float top=3.0+1.5*h; float w=max(max(W-ax,p.y-top),abs(z)-.86);
    vec3 q=vec3(ax-W,p.y,z);
    w=max(w,-box(q-vec3(0,.85,.42),vec3(.13,.56,.24)));
    w=max(w,-box(q-vec3(0,1.12,-.36),vec3(.12,.27,.21)));
    w=max(w,-box(q-vec3(0,2.3,.0),vec3(.12,.34,.26)));
    r=u2(r,vec2(w*.9,4.));
    float g=rb(q-vec3(-.17,.165,.0),vec3(.22,.17,.70),.025);                    // otla
    g=min(g,rb(q-vec3(-.12,1.62+.35*q.x,.05),vec3(.2,.025,.76),.015));           // chhajja
    g=min(g,box(q-vec3(-.02,top,0),vec3(.09,.05,.86)));
    g=min(g,rb(q-vec3(-.03,1.93,0),vec3(.07,.03,.40),.01));
    r=u2(r,vec2(g*.9,5.));
    float dk=min(min(box(q-vec3(.10,.85,.42),vec3(.01,.56,.24)),box(q-vec3(.09,1.12,-.36),vec3(.01,.27,.21))),box(q-vec3(.09,2.3,0),vec3(.01,.34,.26)));
    r=u2(r,vec2(dk,6.));
    vec3 lq=vec3(p.x-sd*(W-.20),p.y-.445,z); float b=length(lq)-.3; if(c>=0.) r=u2(r,b>.1?vec2(b,3.):vec2(lamp(lq),3.));
  }
  if(p.z>10.){ vec3 q=p-vec3(0,0,14.2);                                            // temple
    float d=box(q-vec3(0,.2,0),vec3(1.5,.2,1.4)); d=min(d,box(q-vec3(0,1.2,0),vec3(1.15,.9,1.)));
    d=max(d,-box(q-vec3(0,1.02,-.9),vec3(.42,.62,.7))); d=max(d,-(length(vec3(q.x,q.y-1.6,max(abs(q.z+.9)-.7,0.)))-.42));
    float y=clamp((q.y-2.1)/2.9,0.,1.); float rr=.95*sqrt(1.-y*y*.96)-.0+.03*sin(q.y*22.);
    float k=max(max(abs(q.x),abs(q.z)),(abs(q.x)+abs(q.z))*.76)-rr; d=min(d,max(max(k*.6,2.0-q.y),q.y-5.));
    d=min(d,length(q-vec3(0,5.1,0))-.2); d=min(d,length(vec2(length(q.xz),max(abs(q.y-5.6)-.5,0.)))-.025);
    r=u2(r,vec2(d*.8,7.)); }
  return r;
}
vec3 nrm(vec3 p,float e){vec2 k=vec2(1,-1);return normalize(k.xyy*map(p+k.xyy*e).x+k.yyx*map(p+k.yyx*e).x+k.yxy*map(p+k.yxy*e).x+k.xxx*map(p+k.xxx*e).x);}
// light scattered by wet air along the ray, closed form of integral 1/(d2+s)
float air(vec3 ro,vec3 rd,vec3 l,float t){vec3 q=ro-l;float b=dot(rd,q),c=dot(q,q)+.004,s=1./sqrt(max(c-b*b,1e-4));return s*(atan((t+b)*s)-atan(b*s));}
const vec3 FC=vec3(1.,.47,.13);
vec3 airAll(vec3 ro,vec3 rd,float t){ vec3 a=vec3(0); a+=FC*HI*.9*air(ro,rd,HW+vec3(0,HH*.5,0),t);
  for(int i=0;i<14;i++) if(LI[i]>.001) a+=FC*LI[i]*air(ro,rd,lp(i)+vec3(0,.07,0),t);
  a+=vec3(1.,.55,.2)*TEMPLE*3.2*air(ro,rd,vec3(0,1.2,12.7),t); return a;}
// a living flame on a camera-facing card; returns premultiplied glow + coverage
vec4 flame(vec3 ro,vec3 rd,vec3 w,float H,float B,float E,float sd,float maxt,float look){
  if(H<.004) return vec4(0); vec3 d=w-ro; float t=dot(d,CF)/dot(rd,CF); if(t>maxt+.12||t<0.) return vec4(0);
  vec3 q=ro+rd*t-w; vec2 p=vec2(dot(q,CR),dot(q,CU)); if(length(p)>H*1.5+.02) return vec4(0);
  float r=length(p)/H; float a=B*r*.95; p=mat2(cos(a),sin(a),-sin(a),cos(a))*p;
  p.x+=H*.055*sin(T*17.+sd-r*5.)*r*r; float v=(p.y/H+.09)/1.09; 
  if(v<0.||v>.995) return vec4(0); v=clamp(v,0.,1.);
  v=clamp(v,1e-4,.9999); float wd=mix(.30,.40,smoothstep(.12,.05,H))*H*pow(v,.42)*pow(1.-v,.78)*2.05; float x=abs(p.x); float aa=.0022*t+.0015;
  float m=smoothstep(aa,-aa,x-wd)*smoothstep(0.,.03,v); float in1=clamp(1.-x/max(wd,1e-4),0.,1.);
  vec3 c=mix(vec3(2.2,.42,.03),vec3(3.1,1.25,.20),smoothstep(0.,.45,in1)); c=mix(c,vec3(3.3,1.95,.62),smoothstep(.35,.9,in1)*smoothstep(1.,.25,v));
  c=mix(vec3(.25,.45,1.5),c,smoothstep(.02,.20,v)); 
  vec2 e=vec2(abs(p.x-look*.03*H)-.105*H,p.y-.33*H); e/=H*vec2(.040,.075*max(E,.12)); float ey=smoothstep(1.25,.8,length(e)); if(E>1.5){vec2 k=(vec2(abs(p.x-look*.03*H)-.105*H,p.y-.31*H))/H; ey=smoothstep(.016,.009,abs(length(k)-.052))*smoothstep(-.004,.008,k.y);}
  vec2 g=vec2(abs(p.x-look*.03*H)-.105*H-.012*H,p.y-.365*H)/(H*.017); float gl=smoothstep(1.3,.6,length(g))*step(.6,E)*step(E,1.5);
  c=mix(c,vec3(.10,.018,.004),ey*step(.03,H)); c=mix(c,vec3(5.),gl*.9);
  return vec4(c*m,m);
}
float rain(vec2 uv,float s,float sp,float sl){uv.x+=uv.y*sl;uv*=vec2(s,s*.13);float id=floor(uv.x);uv.y+=T*sp+h1(id)*17.;float r=h2(vec2(id,floor(uv.y)));vec2 f=fract(uv);
  return step(.72,r)*smoothstep(.09,.0,abs(f.x-.5))*smoothstep(0.,.5,f.y)*smoothstep(.9,.6,f.y);}
void main(){
  vec2 uv=(gl_FragCoord.xy*2.-R)/R.y; vec3 ro=CP,rd=normalize(uv.x*CR+uv.y*CU+FOC*CF);
  float t=.02,id=0.; for(int i=0;i<130;i++){vec2 m=map(ro+rd*t); if(m.x<.0007*t){id=m.y;break;} float adv=m.x; vec3 pp=ro+rd*t; if(pp.z<12.6&&abs(rd.z)>.05&&m.x>.05){float c=floor((pp.z-Z0)/L+.5)+(rd.z>0.?.5:-.5); adv=min(adv,(Z0+L*c-pp.z)/rd.z+.012);} t+=adv; if(t>30.)break;}
  vec3 moon=vec3(.075,.14,.34)*.20, col; 
  vec3 sky=mix(vec3(.030,.050,.100),vec3(.006,.010,.028),clamp(rd.y*1.6,0.,1.)); float cl=fb(rd.xy/(rd.y+.35)*2.+vec2(T*.25,0)); sky*=.15+1.1*cl*cl*1.6;
  sky+=FLASH*vec3(.38,.50,1.)*(.10+.75*cl*cl); sky+=vec3(.045,.018,.008)*TEMPLE*smoothstep(.8,.0,rd.y);
  if(id<.5){col=sky;t=30.;}
  else{ vec3 p=ro+rd*t,n=nrm(p,.0008+.0006*t); vec3 al=vec3(.3); float spec=0.; float ao=1.;
    float sd=sign(p.x),c=floor((p.z-Z0)/L+.5),z=p.z-Z0-L*c,h=h1(c*2.+sd+20.);
    vec3 paint=h<.25?vec3(.13,.45,.50):h<.5?vec3(.72,.42,.13):h<.75?vec3(.66,.24,.25):vec3(.30,.42,.24); vec3 emit=vec3(0);
    float lit=0.; int li=int(c)*2+(sd>0.?1:0); if(c>=0.&&c<7.&&li>=0&&li<14) lit=clamp(LI[li]*1.3,0.,1.3);
    if(id<1.5){ vec2 q=p.xz*vec2(3.6,2.7); q.x+=.5*mod(floor(q.y),2.); vec2 f=fract(q)-.5; float st=h2(floor(q)); float e=length(max(abs(f)-.30,0.))/.17;
      al=vec3(.20,.17,.15)*(.6+.7*st)*(1.-.7*smoothstep(.5,1.,e)); float pud=smoothstep(.45,.62,fb(p.xz*1.3+4.));
      n=normalize(vec3((st-.5)*.10-f.x*.30*smoothstep(.3,1.,e),1.,(h1(st)-.5)*.10-f.y*.30*smoothstep(.3,1.,e))); 
      vec2 rp=p.xz*14.; n.xz+=.05*pud*vec2(sin(rp.x+T*19.+3.*ns(rp)),cos(rp.y-T*17.))*WET; n=normalize(mix(n,vec3(n.x*.3,1,n.z*.3),pud)); al*=1.-.5*pud; spec=.45+.55*pud; }
    else if(id<2.5){ al=vec3(.40,.34,.29)*(.55+.7*fb(p.xy*9.+p.z*7.)); spec=.10; vec2 k=p.xz-HW.xz; if(p.y>.5&&n.y>.5){ao=mix(.25,1.,smoothstep(.06,.17,length(k-vec2(0,.05))));
        float rg=length(k-vec2(0,.05)); float an=atan(k.y-.05,k.x); float pet=smoothstep(.012,.0,abs(rg-.205-.016*cos(an*12.)));al=mix(al,vec3(.95,.90,.82),pet*.75);} }
    else if(id<3.5){ al=vec3(.50,.17,.07)*(.75+.45*fb(p.xy*30.+p.z*20.)); spec=.15; }
    else if(id<4.5){ float g=fb(vec2(p.z*2.3,p.y*1.6)+h*30.); al=paint*(.62+.55*g); al=mix(al,vec3(.40,.30,.24),smoothstep(.62,.72,g)*.8); al*=mix(.55,1.,smoothstep(.0,.7,p.y));
      vec3 q=vec3(0,p.y,z); float fr=min(max(abs(q.y-.85)-.56,abs(q.z-.42)-.24),max(abs(q.y-1.12)-.27,abs(q.z+.36)-.21)); fr=min(fr,max(abs(q.y-2.3)-.34,abs(q.z)-.26)); al=mix(al,vec3(.78,.70,.56),smoothstep(.055,.045,fr)); }
    else if(id<5.5){ al=mix(vec3(.42,.36,.31),paint*1.1,step(1.,p.y)*.6)*(.65+.5*fb(p.xz*7.+p.y*5.)); spec=.08; }
    else if(id<6.5){ bool door=z>.1&&p.y<1.5; vec2 q=door?vec2(z-.42,p.y-.85):p.y<1.6?vec2(z+.36,p.y-1.12):vec2(z,p.y-2.3); 
      if(door){ al=vec3(.22,.11,.06)*(1.-.6*smoothstep(.012,.004,abs(q.x))); al*=.7+.5*step(.03,abs(fract(q.y*3.)-.5)); }
      else { al=vec3(.03); float bar=step(.014,abs(fract(q.x*8.+.5)-.5)/8.)*step(.016,abs(q.y)); emit=vec3(1.0,.40,.085)*lit*bar*(.6+.5*ns(q*7.+h*9.))*(1.-.5*abs(q.x)*3.); } }
    else { al=vec3(.62,.50,.40)*(.7+.4*fb(p.xy*3.)); if(p.y>5.) al=vec3(.9,.55,.12); float in_=step(abs(p.x),.43)*step(p.y,2.05)*step(.35,p.y)*step(13.3,p.z); emit=vec3(1.1,.45,.10)*TEMPLE*in_;
      emit+=vec3(1.,.40,.10)*TEMPLE*.30*smoothstep(1.,.0,abs(sin(p.y*11.))*2.)*step(2.1,p.y); }
    ao*=clamp(.35+.65*map(p+n*.12).x/.12,0.,1.);
    vec3 r=reflect(rd,n); vec3 D=moon*(.35+.65*n.y)*ao; vec3 fl=vec3(.6,.72,1.)*FLASH*.62*max(dot(n,normalize(vec3(.35,.8,-.5))),.08); D+=fl;
    { vec3 l=HW+vec3(HH*.35*sin(HB),HH*.6+.015,-.02)-p; float d2=dot(l,l),d=sqrt(d2); l/=d; float sh=1.;
      if(id>1.5&&id<3.5&&p.z<.6){ if(p.y<HW.y-.03) sh=clamp(1.-(HW.y-p.y)*0.+0.,0.,1.); } 
      float ed=1.; if(p.z<.6&&p.y<.5) ed=smoothstep(.27,.42,length(p.xz-vec2(0,-.03))+(.0));   // step hides light from its own foot
      D+=FC*HI*.115*sh*mix(.12,1.,ed)*(max(dot(n,l),0.)*.85+.15)/(d2+.012); }
    for(int i=0;i<14;i++){ if(LI[i]<.001)continue; vec3 l=lp(i)+vec3(0,.12,0)-p; float d2=dot(l,l); if(d2>16.)continue; l/=sqrt(d2); D+=FC*LI[i]*.165*(max(dot(n,l),0.)*.8+.2)/(d2+.03)*smoothstep(16.,6.,d2); }
    { vec3 l=vec3(0,1.6,12.0)-p; float d2=dot(l,l); D+=vec3(1.,.55,.2)*TEMPLE*1.3*(max(dot(n,l)/sqrt(d2),0.)*.8+.2)/(d2+.4); }
    col=al*D*2.2+emit; if(spec>.0){ float F=spec*(1.-.45*TEMPLE*.7)*(.12+.88*pow(1.-max(dot(n,-rd),0.),4.)); vec3 a=vec3(0); a=airAll(p+n*.01,r,6.)*.055; col+=F*(a*1.7+ (r.y>0.?sky*.8:vec3(0))); }
    float fg=1.-exp(-t*.045); col=mix(col,vec3(.0035,.007,.019)+FLASH*vec3(.05,.07,.15),fg);
  }
  col+=airAll(ro,rd,min(t,16.))*mix(.0050,.0034,TEMPLE*.6);
  for(int j=13;j>=0;j--) if(LH[j]>.004){ vec4 f=flame(ro,rd,lp(j)+vec3(0,-.005,0),LH[j],LB[j],1.,float(j)*2.,t,(j%2==0?1.:-1.)); col=mix(col,f.rgb*.7,f.a); }
  vec4 f=flame(ro,rd,HW+vec3(0,-.008,0),HH,HB,HE,0.,t,.6*sin(T*1.1)); float br=smoothstep(.02,.13,HH); col=mix(col,f.rgb*mix(vec3(.42,.17,.07),vec3(.8),br),f.a);
  if(WET>.01){ float w=WET; float r=rain(uv,26.,3.6,.34)*.5+rain(uv+3.,44.,3.0,.30)*.35+rain(uv+7.,13.,4.6,.40)*.55; vec3 a=airAll(ro,rd,min(t,5.)); col+=r*w*(vec3(.010,.016,.032)+a*.016+FLASH*vec3(.25,.3,.4)); }
  if(any(isnan(col))||any(isinf(col))) col=vec3(0); O=vec4(col,t);
}
