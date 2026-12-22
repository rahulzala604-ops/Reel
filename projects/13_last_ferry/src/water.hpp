#pragma once
#include "story.hpp"
inline void ring(float x,float z,float ox,float oz,float age,float amp,float &dx,float &dy){
 if(age<=0||age>2.2f||amp<1e-5f)return;float tx=x-ox,tz=z-oz,R=.30f*age,d2=tx*tx+tz*tz;if(d2>sq(R+.09f)||(R>.16f&&d2<sq(R-.15f)))return;
 float d=sqrtf(d2+1e-6f),f=d-R,g=amp*sinf(105*f)*bump((f+.03f)*17)*expf(-1.7f*age)/d;dx+=tx*g;dy+=tz*g;
}
// Slope of the standing water: drizzle, the tyre's wake and three drips from the mudguard during the pause.
inline void ripples(float x,float z,const Story &c,float &dx,float &dy){
 float t=c.t;
 for(int k=0;k<2;k++){
  float scale=k?2.6f:1.7f,fx=x*scale+2.37f*k,fz=z*scale+.74f*k;int a=floorf(fx),b=floorf(fz);
  float cyc=.62f*t+h2(a-712,b+381),phase=fr(cyc);int n=int(cyc);if(h2(a+n*31,b-n*17)>.6f||phase>.8f)continue;
  float u=fr(fx)-.5f+.3f*(h2(a+n,b+118)-.5f),v=fr(fz)-.5f+.3f*(h2(a+162,b+n)-.5f),l=sqrtf(u*u+v*v+1e-7f),f=l-.47f*phase;if(f>.086f||f<-.132f)continue;
  float g=.010f*(1-S(.13f,.8f,phase))*S(0,.04f,phase)*bump((f+.021f)*16)*sinf(f*97)/l;dx+=g*u;dy+=g*v;
 }
 if(t>rollIn-.6f&&t<rollStop+2.2f&&fabsf(z-wheelZ)<.8f)for(int i=0;i<30;i++){float tk=rollIn-.2f+i*.068f;if(tk>t||tk>rollStop)break;Story q(tk);ring(x,z,q.wheel,wheelZ+(i%2?.02f:-.02f),t-tk,.012f*min(1.f,q.speed),dx,dy);}
 ring(x,z,-.03f,wheelZ-.03f,t-rollStop,.02f,dx,dy);
 for(auto d:{V(6.75f,.32f,1.30f),V(7.9f,-.13f,1.31f),V(9.0f,.33f,1.33f)})ring(x,z,d.y,d.z,t-d.x,.024f,dx,dy);
}
