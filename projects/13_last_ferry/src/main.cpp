// THE LAST FERRY. usage: render - width height firstFrame frameCount > rgb24   (24 fps, 288 frames)
// Wet-ground optics, print curve and rasteriser adapted from C++ 3D Styles #503 "Wet streets at night" (MIT).
#include "ferry.hpp"
#include "bicycle.hpp"
#include "pier.hpp"
#include "water.hpp"
#include "rain.hpp"
struct Ground{float x,z,dx,dy,rough,fres,base,line,pool;bool sea;};
struct Film{
 int w,h,W,H;float cy,mcy;Frame still,mirror,r,m;vector<Ground> g;
 Film(int w,int h):w(w),h(h),W(2*w),H(2*h),cy(H*horiz),mcy(H*(1-horiz)),still(W,H),mirror(W,H),r(W,H),m(W,H),g(size_t(W)*H){
  // The second lens sits as far below the pier as the first is above it, and looks up at the same world.
  for(Frame*b:{&still,&mirror}){bool up=b==&still;b->eye={0,up?eyeY:-eyeY,0};b->dir=Z;b->up=Y;b->rt=X;b->cx=W*.5f;b->cy=up?cy:mcy;b->focal=lens*W;Pier(*b).render();}
  surface();
 }
 void surface(){
  for(int i=0;i<H;i++)for(int j=0;j<W;j++){
   float v=(i+.5f-cy)/(lens*W),u=(j+.5f-.5f*W)/(lens*W);Ground &q=g[size_t(i)*W+j];q={};if(v<.002f)continue;
   float z=eyeY/v,x=z*u;q.sea=z>pierEnd||fabsf(x)>pierHalf;if(q.sea){z=(eyeY-sea)/v;x=z*u;q.x=x;q.z=z;continue;}
   float grit=S(.12f,.88f,n2(x*(z<1.4f?760:430),z*(z<1.4f?700:390))),grain=n2(x*90,z*78),broad=fb(x*.9f+3.1f,z*.62f+1.7f,5),fine=fb(x*5.1f,z*4.3f,3);
   // one long puddle down the middle, with a ragged shore
   float d=hypotf((x-.03f-.12f*sinf(z*.8f))/(.62f+.19f*z),(z-3.9f)/6.6f),pool=S(.13f,-.05f,d-1+.95f*(broad-.5f)+.24f*(fine-.5f)+.03f*(grit-.5f));
   pool=max(pool,.92f*S(.53f,.63f,broad+.05f*(grain-.5f)));
   float base=.34f+.5f*grain+.55f*grit;
   float joint=min(fabsf(fr(z/2.6f+.18f)-.5f)*2.6f,99.f);joint=S(.03f,.012f,joint);base*=1-.7f*joint*(1-pool*.6f);
   float rough=(.0045f+.036f*(1-pool))*base;
   float dx=(n2(x*6.4f,z*5.2f)-.5f)*.006f+(grain-.5f)*rough*.8f+(grit-.5f)*rough*.5f,dy=(n2(x*5,z*12.1f)-.5f)*.007f+(n2(x*16,z*26)-.5f)*.005f+(grit-.5f)*rough*2.f;
   float cs=v/sqrtf(1+u*u+v*v),wet=.075f+.80f*pool+.12f*grit;
   float fres=(.13f+.87f*f5(1-cs))*wet;
   float line=0;if(fabsf(fabsf(x)-2.45f)<.07f)line=.75f*S(.35f,.6f,grit*.5f+grain*.6f+broad*.3f);
   q={x,z,dx,dy,rough,fres,base,line,pool,false};
  }
 }
 void air(Frame&b,const Story&c){
  // fog on every surface, night sky behind, and the ferry's light held in the fog around it
  V q=b.project({c.ferryX,sea+6.5f,c.ferryZ}),lp=b.project({2.3f,6.29f,8.6f}),sp=b.project({-1.98f,3.02f,7.4f});float T=c.clear(c.ferryZ),px=b.focal/c.ferryZ;
  V sl=b.project({c.ferryX,sea+10.95f,c.ferryZ});
  for(int j=0;j<H;j++){float el=fabsf(j+.5f-b.cy)/b.focal;V sky=mix(V(.013f,.034f,.050f),V(.004f,.010f,.019f),S(0,.9f,el));
   for(int i=0;i<W;i++){size_t k=size_t(j)*W+i;float d=b.depth[k],f=d>1e6?0:c.clear(d);
    float u=(i-q.x)/(px*13),v=(j-q.y)/(px*8);V a=sky+amber*(T*(.16f*expf(-(u*u+v*v))+.05f*expf(-.12f*(u*u+v*v))));
    float ld=hypotf(i-lp.x,j-lp.y)/b.focal;a+=V(.32f,.62f,.85f)*(.075f*expf(-ld*7)+.03f*expf(-ld*2.4f));
    float sd=hypotf(i-sp.x,j-sp.y)/b.focal;a+=aqua*(.022f*expf(-sd*7));
    if(c.beam>0){float bd=hypotf(i-sl.x,(j-sl.y))/b.focal;a+=V(1,.80f,.52f)*(c.beam*T*(1.5f*expf(-bd*22)+.42f*expf(-bd*5)));}
    b.c[k]=d>1e6?a:b.c[k]*f+a*(1-f);if(d<=1e6&&d>20&&c.beam>0){float bd=hypotf(i-sl.x,j-sl.y)/b.focal;b.c[k]+=V(1,.8f,.52f)*(c.beam*T*1.1f*expf(-bd*22));}}}
 }
 V ground(int i,int j,const Story&c,const Buffer&smear,const Buffer&tall){
  Ground s=g[size_t(j)*W+i];float my=mcy-(j+.5f-cy);
  if(s.sea){// swell below the pier: same mirror, shifted to the lower water level at the ferry's distance
   float n=n2(s.x*.9f+c.t*.5f,s.z*.55f-c.t*.8f)-.5f,n1=n2(s.x*2.7f-c.t*.6f,s.z*1.3f+c.t)-.5f;float off=2*sea*m.focal/max(20.f,c.ferryZ);
   V a{};for(int e=0;e<5;e++)a+=m.sample(i+(n*30+n1*22)*W/2160.f,my+off-(e-1.2f)*H*.011f*(1+n)-n1*H*.02f)*.2f;
   float f=c.clear(s.z);return a*(.62f+.5f*n+.3f*n1)*.8f+V(.006f,.017f,.025f)*(1-f);}
  float ddx=0,ddy=0;if(s.pool>.12f&&s.z<9){ripples(s.x,s.z,c,ddx,ddy);s.dx+=ddx*s.pool;s.dy+=ddy*s.pool;}
  float mx=i+s.dx*W*1.9f;my-=s.dy*W*1.9f;float rx=s.rough*W*.2f,ry=s.rough*W*1.3f;
  V spec=m.sample(mx,my)*.5f;for(int n=0;n<5;n++)spec+=m.sample(mx+(n%2?rx:-rx),my+(n-2.1f)*ry*.45f)*.1f;
  V wide=smear.sample((mx+s.dx*W*2)/4,(my-s.dy*W*5)/4);// long vertical glint of tall lights on a thin wet film
  spec=mix(spec,wide,.16f+.42f*(1-s.pool));
  // Broken column: wind ripples tilt small facets toward each tall light, most often straight up and down.
  float U=float(i)/W,Q=float(j)/W,chop=n2(U*30+c.t*.35f,Q*120-c.t*1.1f)*.42f+n2(U*85-c.t*.5f,Q*290+c.t*.8f)*.36f+n2(U*8,Q*22-c.t*.25f)*.22f;
  V column=tall.sample((mx+(chop-.5f)*W*.035f)/8,my/8)*(.10f+4.6f*S(.50f,.74f,chop));spec+=column*(.5f+.5f*s.pool);
  float w=c.warm(),lamp=1/(1+.16f*(sq(s.x-2.3f)+sq(s.z-8.6f)));
  V light=V(.010f,.021f,.030f)+V(.5f,.78f,1)*(.17f*lamp)+aqua*(.012f*bump((s.x+2.f)*.6f)*bump((s.z-6.9f)*.5f))+amber*(w*(.075f+.12f*c.beam)*(.35f+s.z*.09f));
  V dif=light*s.base*(.30f+2.6f*s.line)*(1-.55f*s.pool);
  float X0=s.x-c.wheel,ao=1-.9f*bump(X0/.05f)*bump((s.z-wheelZ)/.022f)-.38f*bump(X0/.2f)*bump((s.z-wheelZ)/.05f);
  float foam=0;if(c.speed>.05f)foam=.05f*c.speed*bump((X0+.10f)/.13f)*bump((fabsf(s.z-wheelZ)-.02f-max(0.f,-X0)*.18f)/.012f)*(X0<.03f);
  return dif*ao+spec*s.fres*2.1f*(.35f+.65f*ao)*(1-.5f*s.line)+V(.5f,.7f,.8f)*foam;
 }
 void print(Buffer&b,const Buffer&far,const Story&c,int f){
  Buffer soft=b,wide=b;soft.blur(max(1,w/300));soft.blur(max(1,w/300));wide.blur(max(2,w/120));wide.blur(max(2,w/120));
  float focus=mix(1/40.f,1/wheelZ,c.focus);
  for(int k=0;k<w*h;k++){float coc=clamp(fabsf(1/far.c[k].x-focus)*.85f,0.f,1.f);V a=b.c[k];b.c[k]=coc<.4f?mix(a,soft.c[k],coc/.4f):mix(soft.c[k],wide.c[k],(coc-.4f)/.6f);}
  b.glow(.20f,max(4,w/80),.30f);b.glow(.20f,max(6,w/22),.26f);b.glow(.13f,max(8,w/7),.2f);
  vector<unsigned char>o(size_t(w)*h*3);
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){float vig=1-.62f*sq(float(x)/w-.5f)-.42f*sq(float(y)/h-.45f);int k=x+w*y;V l=hi(b.c[k]*vig-V(.0016f),V(0));
   float grain=(hash1(k+67307u*f)+hash1(k*13u+9731u*f)-1)*.012f;
   for(int n=0;n<3;n++){float z=l[n]*1.75f,q=powf(sat(z*(2.47f*z+.085f)/(z*(2.39f*z+.761f)+.201f)),.493f);o[size_t(k)*3+n]=int(255*sat(q+.010f+grain)+.5f);}}
  fwrite(o.data(),1,o.size(),stdout);
 }
 void frame(int f){
  Story c(f/24.f);Buffer far(w,h);
  auto shoot=[&](Frame&a,const Frame&back){
   a=back;Ferry(a).render(c);air(a,c);// fog first, so the shutter average below blends finished light
   if(c.wheel<-1.3f)return;
   int passes=c.speed>1.2f?7:c.speed>.35f?5:c.speed>.02f?3:1;Frame base=a;Buffer avg(W,H);
   for(int j=0;j<passes;j++){if(j)a=base;Story q(c.t+.45f*((j+.5f)/passes-.5f)/24);Bicycle(a,q).render();for(size_t k=0;k<avg.c.size();k++)avg.c[k]+=a.c[k]*(1.f/passes);}
   swap(a.c,avg.c);
  };
  shoot(r,still);shoot(m,mirror);
  Buffer sm=m.half().half();sm.blur(max(1,W/700),max(2,H/90));sm.blur(max(1,W/700),max(2,H/90));sm.blur(1,max(2,H/60));
  Buffer tl=sm.half();for(V&v:tl.c){float l=lum(v);v*=sat((l-.32f)/(l+.02f));}tl.blur(max(1,W/900),max(3,H/64));tl.blur(max(1,W/900),max(3,H/64));tl.blur(1,max(3,H/40));
  Buffer b(w,h);
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){size_t k=size_t(j)*W+i;V col=r.c[k];float d=min(r.depth[k],90.f);const Ground&s=g[k];
   if(s.z>0&&s.z<r.depth[k]){col=ground(i,j,c,sm,tl);int my=clamp(int(mcy-(j+.5f-cy)),0,H-1);float md=min(m.depth[size_t(my)*W+i],90.f);d=s.sea?60:mix(s.z,md,s.pool);}
   b(i/2,j/2)+=hi(col,V(0))*.25f;far(i/2,j/2).x+=d*.25f;}
  Shower{r,b}.run(c);print(b,far,c,f);
 }
};
int main(int n,char**v){if(n!=6)return 2;Film film(atoi(v[2]),atoi(v[3]));int first=atoi(v[4]),count=atoi(v[5]);for(int i=0;i<count;i++)film.frame(first+i);}
