#!/usr/bin/env python3
# Wildlife and moving water (2026-12-17): herons, kingfisher, wind gusts in trees/reeds/water, wakes lapping the banks.
# Usage: python3 apply.py index.html   (patches in place; refuses to run twice)
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1]
s = open(fn).read()
if 'WILDK=' in s:
    sys.exit('already applied')
def rep(old, new, cnt=1):
    global s
    n = s.count(old); assert n == cnt, (old[:90], n); s = s.replace(old, new)
wild = open(os.path.join(here, 'wild.js')).read().rstrip()

GUST = ("uniform vec4 uWV; float gustF(vec2 p){ vec2 d=uWV.xy; float a=dot(p,d), c=dot(p,vec2(-d.y,d.x)), v=max(uWV.w,1.)*uTime; "
        "return clamp(0.5+0.3*sin((a-v)*0.05+sin(c*0.021)*1.7)+0.2*sin((a-v*1.15)*0.13+c*0.043+1.3)+0.12*sin((a-v*0.8)*0.021+c*0.011+4.),0.,1.); }\n")

# renderer: the drawing code and the wind uniforms live inside the renderer, the game calls them through GLR
rep("function birdsGL(lo,hi,dOf,sl){", wild + "\nR_.wildTick=wildTick; R_.kfSpawn=kfSpawn; R_.WILDK=WILDK; R_.heronSpot=heronSpot;\nfunction birdsGL(lo,hi,dOf,sl){")
rep("tbirdGL(frame3(b.s,b.l,b.h,Math.atan2(b.dl,b.ds),1),b); } }",
    "tbirdGL(frame3(b.s,b.l,b.h,Math.atan2(b.dl,b.ds),1),b); } try{ wildGL(dOf); }catch(e){ if(!window.__wgE){ window.__wgE=1; console.warn('wild gl',e); } } }")
# game: tick herons and the kingfisher; a kingfisher chosen by the wildlife roll is now drawn instead of only logged
rep("function updateBirds(dt){ const day=sunlight()>0.12; if(!(GLR.ok&&S.gfx!==0)){ skein=null; tbirds=[]; return; }",
    "function updateBirds(dt){ const day=sunlight()>0.12; if(!(GLR.ok&&S.gfx!==0)){ skein=null; tbirds=[]; return; } if(GLR.wildTick&&!tunAt(S.x)) GLR.wildTick(dt);")
rep("if(GLR.ok&&S.gfx!==0){ if(R()<0.5) spotWild(id); return; }",
    "if(GLR.ok&&S.gfx!==0){ if(id==='kingfisher'&&GLR.kfSpawn){ GLR.kfSpawn(); return; } if(R()<0.5) spotWild(id); return; }")
rep("heron:'Not on this water at present.'", "heron:'Watch the banks a few boat lengths ahead.'")

# trees: whole crowns lean and sway with gusts that travel across the land in the wind direction, leaves flutter; the base never moves
rep("out vec3 vK; out float vVar;\nvoid main(){ vVar=", "out vec3 vK; out float vVar;\n" + GUST + "void main(){ vVar=")
rep("float ph=uTime*1.1+w.x*0.21+w.z*0.17+w.y*0.3; w.xz+=vec2(sin(ph)+0.4*sin(ph*2.7+1.),cos(ph*0.9)+0.4*sin(ph*3.1))*aK.z*uWind;",
    "float ph=uTime*1.1+w.x*0.21+w.z*0.17+w.y*0.3, gu=gustF(iPS.xz), st=uWV.z, kz=min(aK.z,2.); w.xz+=vec2(sin(ph)+0.4*sin(ph*2.7+1.),cos(ph*0.9)+0.4*sin(ph*3.1))*kz*uWind*(0.5+1.1*gu)*st+uWV.xy*kz*kz*(0.012+0.07*gu*gu)*st; "
    "if(aK.x>0.5){ float fl=sin(uTime*(6.5+3.*fract(iPS.x*0.37))+dot(aPos,vec3(17.,11.,13.)))*0.02*(0.25+gu)*st*min(aK.z,1.5); w+=vec3(fl,fl*0.6,-fl*0.7); }")
# reeds and grass: bend with each gust as it sweeps through (the travelling wave through a reed bed)
rep("uniform mat4 uVP; uniform float uTime,uWind; out vec3 vW; out vec3 vTint; out vec2 vUV; out float vMode; out float vY;\n",
    "uniform mat4 uVP; uniform float uTime,uWind; out vec3 vW; out vec3 vTint; out vec2 vUV; out float vMode; out float vY;\n" + GUST)
rep("float ph=uTime*1.7+iPS.x*0.6+iPS.z*0.5; p.xz+=vec2(sin(ph)+0.3*sin(ph*2.3),cos(ph*1.3))*aP.y*aP.y*iSC.y*0.14*uWind; }",
    "float ph=uTime*1.7+iPS.x*0.6+iPS.z*0.5, gu=gustF(iPS.xz), st=uWV.z, bw=aP.y*aP.y*iSC.y*(0.03+0.22*gu*gu)*st; p.xz+=vec2(sin(ph)+0.3*sin(ph*2.3),cos(ph*1.3))*aP.y*aP.y*iSC.y*0.11*uWind*(0.45+1.1*gu)*(0.45+0.7*st)+uWV.xy*bw; p.y-=bw*0.3; }")
rep("gl.uniform1f(P.u.uTime,animT); gl.uniform1f(P.u.uWind", "gl.uniform1f(P.u.uTime,animT); wildWV(P); gl.uniform1f(P.u.uWind")
rep("setCommon(P_grass,vp,eye,clipY);", "setCommon(P_grass,vp,eye,clipY); wildWV(P_grass);")

# water: the half-width of the cut rides in the water colour's green channel (it was always 1), so the shader knows where the banks are
rep("CB=BWAT; quad(pa[13],pb[13],pb[14],pa[14],0,[inCh?0.8:1,1,1],0); CB=BW;",
    "CB=BWAT; quad(pa[13],pb[13],pb[14],pa[14],0,[inCh?0.8:1,Math.min(0.995,canalHalf(sm)/20),1],0); CB=BW;")
rep("uniform float uRipple,uIce,uReflOn,uLeaf; uniform vec3 uWaterCol;\n",
    "uniform float uRipple,uIce,uReflOn,uLeaf; uniform vec3 uWaterCol; uniform vec4 uOB[3];\n" + GUST +
    # one boat's wake: the spreading V astern, and the wash where it reaches each bank, running up and sucking back for a long way behind
    "float wakeOne(vec4 B,vec2 uv,float hw,inout vec2 n,inout vec2 lap){ if(B.z<0.002) return 0.; float ds=(B.x-uv.x)*B.w, dl=uv.y-B.y, wk=0.; "
    # a Kelvin V from the bow (about 19 degrees each side): feathered crests along the two arms, faint transverse waves inside, churned water from the propeller
    "if(ds>-9.&&ds<80.){ float w0=0.9+max(ds+9.,0.)*0.33, e=abs(dl)/w0, fade=B.z*exp(-max(ds,0.)*0.03)*smoothstep(-9.,-5.,ds); "
    "float arm=exp(-(e-0.95)*(e-0.95)*30.)*(0.45+0.55*sin(ds*2.2-uTime*4.4+e*8.)), tr=smoothstep(1.,0.3,e)*0.3*sin(ds*1.25-uTime*3.2); wk=fade*(arm+tr); "
    "float pw=B.z*smoothstep(1.4,0.2,abs(dl))*exp(-max(ds,0.)*0.08)*step(-1.,ds); vec2 tb=texture(uNoise,uv*vec2(0.7,1.4)+vec2(uTime*0.11*B.w,uTime*0.05)).rg-0.5; "
    "n+=vec2(wk*0.9,sign(dl)*wk*0.9)+tb*pw*1.6; lap.x=max(lap.x,pw*0.35*smoothstep(0.35,0.75,texture(uNoise,uv*vec2(1.3,2.1)-vec2(uTime*0.07*B.w,0.)).b)); } "
    "if(hw>0.){ float sd=uv.y>=0.?1.:-1., bd=hw-abs(uv.y), reach=abs(sd*hw-B.y), x=ds-(max((reach-0.9)/0.33-9.,0.)+1.); "
    "if(bd<2.4&&x>-3.&&x<120.){ float A=min(1.,B.z*1.8)*smoothstep(-4.,1.5,x)*exp(-max(x,0.)*0.022), run=0.5+0.5*sin(ds*0.62-uTime*2.3+sd*1.7), run2=0.5+0.5*sin(ds*1.37-uTime*3.1+1.1); "
    "n+=vec2(cos(bd*6.5-uTime*3.6+ds*0.45),sin(ds*1.15-uTime*2.9))*A*exp(-bd*1.4)*0.9; lap.x=max(lap.x,A*(1.-smoothstep(0.0,0.2+(0.75*run+0.45*run2)*min(A*2.,1.),bd))); lap.y=max(lap.y,A*exp(-bd*0.9)*(0.6+0.4*run)); } } return wk; }\n")
rep("  // the boat's wake: a spreading V astern\n  float ds=(uBoat.x-vUV.x)*uBoat.w, dl=vUV.y-uBoat.y; float wk=0.; if(ds>-9.&&ds<70.){ float w0=0.9+max(ds+9.,0.)*0.22; float e=abs(dl)/w0; wk=uBoat.z*exp(-max(ds,0.)*0.035)*smoothstep(1.25,0.8,e)*(0.5+0.5*sin(ds*1.7-uTime*5.+e*5.)); n+=vec2(wk)*vec2(0.9,sign(dl)*0.9); }\n  float a=uRipple*(1.-uIce*0.9);",
    "  // the wakes of Merrily and up to three passing boats, and their wash lapping both banks\n  float hw=vCol.g<0.99?vCol.g*20.:-1., wk=0.; vec2 nw=vec2(0.), lap=vec2(0.); if(uIce<0.5){ wk=wakeOne(uBoat,vUV,hw,nw,lap); for(int i=0;i<3;i++) wk+=wakeOne(uOB[i],vUV,hw,nw,lap); }\n"
    "  // gusts: cat's-paws running across the water in the wind direction, with the same gust field that moves the trees and reeds\n"
    "  float gw=gustF(vW.xz), stw=clamp(uWV.z,0.,1.); n+=(texture(uNoise,vW.xz*0.45-uWV.xy*uTime*0.3).gb-0.5)*gw*gw*stw*0.75*(1.-uIce);\n  float a=uRipple*(1.-uIce*0.9)*(0.7+0.8*gw*stw);")
rep("vec3 N=normalize(vec3(n.x*a,1.,n.y*a));","vec3 N=normalize(vec3(n.x*a+nw.x*0.3,1.,n.y*a+nw.y*0.3));")
rep("vec3 body=uWaterCol*vCol*(", "vec3 body=uWaterCol*vec3(vCol.r)*(")
rep("c=mix(c,vec3(0.86,0.9,0.92)*tone(uAmbSky+uSunCol*0.3*sh),clamp(abs(wk)*1.6-0.25,0.,0.5));",
    "c=mix(c,vec3(0.86,0.9,0.92)*tone(uAmbSky+uSunCol*0.3*sh),clamp(wk*1.5-0.3,0.,0.42)); if(lap.y>0.01) c=mix(c,c*vec3(1.12,1.0,0.72)+vec3(0.012,0.008,0.0),clamp(lap.y*0.75,0.,0.45)); /* stirred-up silt along the bank after the wash */ if(lap.x>0.01){ float fz=texture(uNoise,vUV*vec2(0.8,2.4)+vec2(uTime*0.025,0.)).r*0.7+texture(uNoise,vUV*vec2(3.1,6.)-vec2(0.,uTime*0.06)).g*0.5; c=mix(c,vec3(0.8,0.83,0.8)*tone(uAmbSky+uSunCol*0.35*sh),clamp(lap.x*2.*(fz*1.25-0.12),0.,0.8)); }")
rep("setCommon(P_water,vp,[ex,ey,ez],-1e9); {", "setCommon(P_water,vp,[ex,ey,ez],-1e9); wildWV(P_water); wildOB(P_water); {")
open(fn, 'w').write(s); print('ok', len(s))
