#pragma once
#include "story.hpp"
// Everything on the pier that never moves.
struct Pier:Set{
 Pier(Frame&r):Set(r){lamps={{{2.3f,6.2f,8.6f},V(.55f,.8f,1)*24,1.2f},{{-2.f,3.f,7.f},aqua*3,.8f}};}
 void render(){
  const V steel{.05,.075,.09},stone{.13,.15,.16};
  // edge kerb, bollards, chain rails
  for(float x=-pierHalf;x<pierHalf;x+=1.1f)block({x+.55f,.09f,pierEnd-.12f},{1.06f,.18f,.26f},stone,.2f);
  for(int k:{-1,1}){for(float z=2.4f;z<pierEnd;z+=1.45f){block({k*(pierHalf-.1f),.05f,z+.7f},{.2f,.1f,1.41f},stone,.2f);
    rod({k*(pierHalf-.12f),.1f,z},{k*(pierHalf-.12f),1.02f,z},.032f,steel*1.6f,9);orb({k*(pierHalf-.12f),1.05f,z},{.05f,.05f,.05f},steel*2.4f,9);
    for(float h:{.52f,.96f}){V l;for(int i=0;i<=10;i++){float u=i/10.f;V p={k*(pierHalf-.12f),h-.15f*4*u*(1-u),z+1.45f*u};if(i)wire(l,p,.012f,steel*1.8f);l=p;}}}}
  for(float x:{-2.1f,2.35f}){rod({x,0,12.6f},{x,.5f,12.6f},.15f,steel*1.2f,14);rod({x,.5f,12.6f},{x,.58f,12.6f},.22f,steel*2.1f,14);}
  V l;for(int i=0;i<=60;i++){float A=i*.42f,R=.42f-.0035f*i;V p={-2.1f+R*cosf(A),.05f+.004f*i,11.3f+R*sinf(A)*.9f};if(i)rod(l,p,.028f,V(.05f,.045f,.035f),6);l=p;}
  // lamp post on the right
  float x=2.3f,z=8.6f;rod({x+.55f,0,z},{x+.55f,6.5f,z},.055f,steel*1.4f,11);rod({x+.55f,0,z},{x+.55f,.5f,z},.1f,steel*1.4f,11);rod({x+.55f,6.5f,z},{x-.05f,6.42f,z},.035f,steel*1.4f);box({x,6.37f,z},{.62f,.1f,.26f},steel*2);orb({x,6.29f,z},{.25f,.045f,.1f},V(.62f,.86f,1)*17,12);
  // timetable shelter on the left with a sign that reads in the water
  x=-1.98f;z=7.4f;for(float q:{-.7f,.7f})rod({x+q,0,z},{x+q,3.45f,z},.04f,steel*1.5f,9);box({x,3.02f,z},{1.62f,.62f,.12f},steel*.8f);
  for(int k:{-1,1})box({x,3.02f+k*.29f,z-.07f},{1.6f,.022f,.03f},aqua*1.5f);word("FERRY",{x,3.02f,z-.09f},.33f,aqua*2.1f);
  box({x,1.55f,z},{1.3f,1.1f,.05f},V(.012f,.02f,.026f));for(int i=0;i<7;i++)box({x-.1f,2.f-i*.14f,z-.05f},{.62f,.022f,.02f},V(.05f,.08f,.09f));
  // life ring
  a={{-(pierHalf-.16f),.72f,5.3f},Z,Y,X};for(int i=0;i<24;i++){float A=i*TAU/24,B=A+TAU/24;rod({.24f*cosf(A),.24f*sinf(A),0},{.24f*cosf(B),.24f*sinf(B),0},.045f,i%6<2?V(.42f,.45f,.46f):V(.42f,.06f,.02f),8);}a={};
 }
};
