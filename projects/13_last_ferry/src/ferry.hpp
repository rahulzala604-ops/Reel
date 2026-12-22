#pragma once
#include "story.hpp"
// A double-ended car ferry seen end-on. The same body is drawn for the lens and for its mirror.
struct Ferry:Set{
 Ferry(Frame &r):Set(r){}
 void render(const Story &c){
  a={{c.ferryX,sea+.05f*sinf(c.t*1.3f),c.ferryZ},X.rz(.006f*sinf(c.t*.9f)),Y.rz(.006f*sinf(c.t*.9f)),Z};
  const V paint{.20,.23,.25},dark{.016,.028,.04},glow=V(1,.52f,.17f)*2.4f,lampc=V(1,.60f,.24f);
  box({0,1.1f,6},{12.4f,2.3f,12},dark);box({0,2.32f,5.9f},{12.7f,.22f,12.2f},paint*1.3f);box({0,.35f,5.95f},{12.42f,.35f,12},V(.18f,.02f,.012f));
  // car deck, lit from inside
  box({0,3.9f,8.5f},{11.4f,2.9f,.2f},glow*.34f);box({0,2.48f,4.4f},{11.6f,.06f,8.4f},glow*.13f);box({0,5.24f,4.4f},{12,.16f,8.6f},glow*.2f);
  for(int i=0;i<4;i++)for(int k:{-1,0,1})box({k*3.5f,5.08f,1.f+i*2.f},{1.7f,.08f,.16f},lampc*7);
  for(int k:{-1,1}){box({k*5.85f,3.8f,4.2f},{.5f,2.9f,8.4f},dark*2+glow*.05f);box({k*1.75f,3.8f,.9f},{.2f,2.9f,.2f},dark*1.5f);}
  for(int k:{-1,1}){float x=k*3.5f;box({x,3.05f,5.4f},{1.7f,.7f,2.4f},ink*4);box({x,3.62f,5.6f},{1.36f,.5f,1.4f},ink*6);for(int e:{-1,1})box({x+e*.62f,3.1f,4.17f},{.26f,.13f,.05f},cherry*.9f);}
  // passenger deck and its windows
  box({0,6.55f,4.8f},{11.5f,2.5f,8},paint*.62f);
  for(int i=0;i<9;i++){float x=(i-4)*1.2f;box({x,6.72f,.74f},{.9f,1.12f,.1f},lampc*(i==6?1.1f:3.1f+.8f*sinf(i*2.3f)));box({x,6.72f,.67f},{.05f,1.12f,.05f},dark);
   if(i==2||i==5)box({x+.12f,6.52f,.66f},{.3f,.7f,.05f},dark*2);}
  box({0,7.88f,4.6f},{12.2f,.18f,8.6f},paint*1.1f);
  for(int i=0;i<15;i++)orb({(i-7)*.83f,7.66f,.32f},{.105f,.105f,.105f},lampc*11,8);
  for(int i=0;i<=24;i++)rod({(i-12)*.5f,5.35f,.16f},{(i-12)*.5f,6.02f,.16f},.018f,paint,5);
  rod({-6,6.02f,.16f},{6,6.02f,.16f},.03f,paint*1.5f);
  // bridge, funnel, mast
  box({0,9.15f,4.2f},{5.2f,2.3f,4},paint*.75f);for(int i=0;i<5;i++)box({(i-2)*.94f,9.45f,2.16f},{.8f,.82f,.08f},V(.25f,.62f,.55f)*.75f);
  box({0,10.38f,4.2f},{5.8f,.16f,4.6f},paint);box({3.9f,9.f,6.6f},{1.2f,2.5f,1.6f},V(.22f,.03f,.02f));
  rod({0,10.4f,4},{0,13.1f,4},.07f,paint);rod({-1.2f,12.1f,4},{1.2f,12.1f,4},.04f,paint);orb({0,13.15f,3.9f},{.17f,.17f,.17f},snow*19,10);
  float port=c.inbound?1:-1;orb({port*5.7f,8.35f,.8f},{.19f,.19f,.19f},cherry*17,10);orb({-port*5.7f,8.35f,.8f},{.19f,.19f,.19f},V(.05f,1,.42f)*11,10);
  word("TARINI",{0,1.86f,-.06f},.56f,paint*2.6f);
  orb({0,10.95f,2.1f},{.42f,.42f,.3f},mix(paint,V(1,.86f,.62f)*150,c.beam),14);
 }
};
