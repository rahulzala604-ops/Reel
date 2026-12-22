#pragma once
#include "story.hpp"
// Front half of a town bicycle, side on. Hub height equals tyre radius, so the tyre always meets the water at y=0.
struct Bicycle:Set{
 const Story &c;float roll;
 Bicycle(Frame&r,const Story&c):Set(r),c(c),roll(-c.wheel/wheelR){
  lamps={{{2.3f,6.2f,8.6f},V(.55f,.8f,1)*15,1.2f},{{c.ferryX*.3f,2.4f,4.6f},V(1,.62f,.26f)*(46*c.warm()),1.f},{{-.9f,.12f,.75f},V(1,.6f,.25f)*(.9f*c.warm()),.5f},{{-2.5f,2.6f,-.6f},V(.22f,.4f,.55f)*2.4f,1}};
  a={{c.wheel,0,wheelZ},X,Y,Z};
 }
 void hoop(float R,float rad,float flat,V col,float gloss,float from=0,float to=TAU,int n=120,V o={}){
  r.mesh(n,12,[&](float u,float v){float A=mix(from,to,u),B=v*TAU;V e{cosf(A),sinf(A),0},n0=norm(e*(cosf(B)/rad)+Z*(sinf(B)/flat));
   V p=a.p(o+V(0,wheelR,0)+e*(R+rad*cosf(B))+Z*(flat*sinf(B)));return r.pt(p,light(p,n0,col,gloss));});
 }
 void bar(V p,V q,float r0,float r1,V col,float gloss,int n=18){p=a.p(p);q=a.p(q);r.tube(p,q,r0,r1,[&](V w,V n,float){return light(w,n,col,gloss);},n);}
 void render(){
  const V rubber{.034,.036,.04},alloy{.19,.205,.22},steel{.17,.185,.2},paint{.30,.018,.014};V hub{0,wheelR,0};
  hoop(wheelR-.0175f,.0175f,.0175f,rubber,.16f);hoop(wheelR-.0185f,.0125f,.0184f,V(.30f,.2f,.11f),.05f);hoop(wheelR-.041f,.0105f,.0125f,alloy,.85f);
  // 36 crossed spokes. The turn is exactly distance / radius.
  for(int i=0;i<36;i++){float A=roll+i*TAU/36,B=A+(i%4<2?1:-1)*1.13f;int side=i%2?1:-1;V p=hub+V(cosf(B)*.026f,sinf(B)*.026f,side*.031f),q=hub+V(cosf(A)*.296f,sinf(A)*.296f,side*.002f);
   V w=a.p(mix(p,q,.6f)),n=norm(cross(q-p,cross(r.eye-w,q-p)));r.line(a.p(p),a.p(q),.00135f,light(w,n,steel,.9f)*1.5f+amber*(.10f*c.warm()));}
  bar(hub-Z*.036f,hub+Z*.036f,.017f,.017f,alloy,.8f);for(int k:{-1,1}){bar(hub+Z*(k*.028f),hub+Z*(k*.033f),.03f,.03f,alloy,.8f,24);bar(hub+Z*(k*.036f),hub+Z*(k*.064f),.0085f,.0085f,steel,.7f);}
  {float A=roll+.9f;V p=hub+V(cosf(A)*.19f,sinf(A)*.19f,-.013f),e{cosf(A),sinf(A),0},s{-sinf(A),cosf(A),0};V col=V(1,.36f,.04f)*(.09f+2.6f*c.warm()*c.warm()+3.f*c.beam*c.clear(c.ferryZ));r.face(a.p(p),s*.027f,e*.0095f,col);r.face(a.p(p+Z*.004f),s*.030f,e*.0125f,V(.03f));}
  {float A=roll+2.6f;V e{cosf(A),sinf(A),0};bar(hub+e*.291f,hub+e*.262f,.003f,.0026f,steel,.7f,8);}
  // fork with rake, crown, mudguard and stays
  V crown{-.098f,.735f,0},head{-.152f,.905f,0};
  for(int k:{-1,1}){V top=crown+Z*(k*.034f),mid{-.052f,.565f,k*.05f},drop=hub+Z*(k*.052f);bar(top,mid,.0135f,.012f,paint,.75f);bar(mid,drop,.012f,.0075f,paint,.75f);
   for(float A:{-.12f,.62f})bar(hub+Z*(k*.056f),hub+V(cosf(A),sinf(A),0)*.366f+Z*(k*.022f),.0021f,.0021f,steel,.8f,6);}
  bar(crown-Z*.048f,crown+Z*.048f,.016f,.016f,paint,.75f);bar(crown,head,.0185f,.0185f,paint,.75f);bar(crown+V(.002f,-.004f,0),crown+V(-.006f,.02f,0),.0225f,.0225f,alloy,.8f);
  hoop(.366f,.0035f,.027f,V(.05f,.055f,.06f),.7f,-.2f,2.75f,70);
  bar(crown+V(-.012f,.035f,0),{-.64f,.285f,0},.0165f,.0165f,paint,.75f);bar(head+V(.012f,-.045f,0),{-.70f,.80f,0},.0145f,.0145f,paint,.75f);
  // brake caliper and cable
  for(int k:{-1,1})bar({-.062f,.722f,k*.012f},{-.045f,.655f,k*.03f},.006f,.005f,alloy,.8f,8);
  V l{-.05f,.74f,-.02f};for(int i=1;i<=10;i++){float u=i/10.f;V q={-.05f+.05f*sinf(u*2.4f)-.08f*u,.74f+.33f*u,-.02f-.03f*u};bar(l,q,.0024f,.0024f,ink*8,0,6);l=q;}
 }
};
