#pragma once
#include "set.hpp"
// One clock for picture and sound. Every moving thing in the film is a function of t (seconds, 0..12).
constexpr float rollIn=3.85f,rollStop=5.55f,turnBack=8.55f,lampOn=10.05f,wheelZ=1.35f,wheelR=.342f;
struct Story{
 float t,ferryZ,ferryX,beam,wheel,speed,bank,focus;bool inbound;
 Story(float t):t(t){
  inbound=t>7.2f;
  // Outbound at 6.2 m/s (12 knots), coasting to a halt inside the fog bank. Double-ended, so it returns without turning.
  float out=t<5.4f?6.6f*t:35.64f+6.6f*1.1f*(1-expf(-(t-5.4f)/1.1f));
  float u=max(0.f,t-turnBack),back=u<1.4f?7.4f*u*u/2.8f:5.18f+7.4f*(u-1.4f);
  ferryZ=20.5f+out-back;ferryX=mix(1.3f,.35f,S(0,6,t));
  bank=41+15*S(turnBack-.2f,11.2f,t);
  beam=S(lampOn,lampOn+.16f,t)*(.55f+.45f*S(lampOn+.1f,lampOn+.9f,t));
  // Constant braking, then the tyre rocks back a centimetre as the fork unloads.
  float T=rollStop-rollIn,v0=2.15f,q=clamp(rollStop-t,0.f,99.f),dist=q<T?.5f*v0/T*q*q:.5f*v0*T+v0*(q-T);
  float e=max(0.f,t-rollStop);wheel=-.015f-dist-.011f*(1-expf(-e*9))*cosf(e*11)*expf(-e*4.5f);
  speed=q<T?v0*q/T:v0;if(q<=0)speed=0;
  // 0 holds the lights sharp, 1 holds the wheel sharp.
  focus=S(4.1f,5.3f,t)*(1-.33f*S(9.1f,10.7f,t));
 }
 float clear(float d)const{return expf(-.028f*max(0.f,d-3)-.18f*max(0.f,d-bank));}
 float warm()const{return clear(ferryZ)*(1+1.6f*beam);}// ferry light arriving at the pier
};
