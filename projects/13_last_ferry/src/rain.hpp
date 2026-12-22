#pragma once
#include "story.hpp"
struct Shower{
 Frame &cam;Buffer &out;
 void streak(V p,V end,V c,float gainR){
  V q=cam.project(p)*.5f,u=cam.project(end)*.5f;int n=int(max(fabsf(q.x-u.x),fabsf(q.y-u.y)))+1;if(q.x<-30||q.y<-60||q.x>out.w+35||q.y>out.h+5)return;
  for(int i=0;i<n;i++){float f=(i+.5f)/n;V x=mix(q,u,f);int a=floorf(x.x),b=floorf(x.y);if(a<0||a>=out.w-1||b<0||b>=out.h-1)continue;if(cam.depth[(2*b)*cam.w+2*a]<p.z-.018f)continue;
   float g=.29f+.71f*(1-sq(2*f-1)),dx=fr(x.x),dy=fr(x.y);V l=c*(g*gainR);out(a,b)+=l*((1-dx)*(1-dy));out(a+1,b)+=l*(dx*(1-dy));out(a,b+1)+=l*((1-dx)*dy);out(a+1,b+1)+=l*(dx*dy);}
 }
 void run(const Story &c){
  RNG rand{6149};float w=c.warm();
  for(int k=0;k<5200;k++){float z=rand(.9f,24.f),x=rand(-.46f,.46f)*z,v=rand(4.2f,8.4f),wind=rand(-.9f,-.2f),y=fr(rand()-c.t*v/7)*7;x+=wind*(.24f-y/v);if(y>eyeY+z*.2f)continue;
   V p={x,y,z},hue=V(.05f,.10f,.14f)*.55f+amber*(.42f*w)+V(.5f,.8f,1)*(.5f/(1+sq(x-2.3f)+sq(z-8.6f)));streak(p,p+V(wind,-v,.2f)*min(.017f,y/v),hue,rand(.15f,.6f)*out.w/900.f);}
  // water thrown by the braking tyre, and the three drips
  if(c.speed>.05f)for(int i=0;i<90;i++){float dt=fr(rand()+c.t*4.4f)*.2f,rise=rand(.2f,1.3f),v=rand(.2f,1.3f),s=rand(-1,1);V p={c.wheel-.06f-dt*v,dt*(rise-4.9f*dt)+.008f,wheelZ+s*(.015f+.9f*dt)};if(p.y>0)streak(p,p+V(-v,rise-9.8f*dt,s)*.006f,mix(V(.4f,.6f,.75f),amber,rand())*.5f,rand(.1f,.5f)*c.speed);}
  for(auto d:{V(6.75f,.32f,.12f),V(7.9f,-.13f,.63f),V(9.f,.33f,.14f)}){float fall=sqrtf(2*d.z/9.8f),q=c.t-(d.x-fall);if(q<0||q>fall)continue;float y=d.z-4.9f*q*q;V p={d.y,y,wheelZ-.035f};for(int e=-1;e<=1;e++)streak(p+X*(e*.0016f),p+V(e*.0016f,-.024f,0),V(.5f,.7f,.85f),1.1f);}
 }
};
