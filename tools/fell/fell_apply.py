#!/usr/bin/env python3
"""The fells (Beau, 2026-12-31: "Work on the fells"): boulders, crags on the far hillsides, mist in the air.
   python3 fell_apply.py index.html   (fellrock.js, fellgl.glsl, fellmist.glsl beside it). After scn3_apply.py, before pie_apply.py; safe to run twice."""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read(); rd=lambda n:open(os.path.join(here,n),encoding='utf-8').read().strip('\n')
def ins(tag,text,anchor,after=False):
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
# boulders
ins('FRJS','\n'+rd('fellrock.js')+'\n'+rd('fellfern.js')+'\n',"R_.l3Draw=function(L){ if(!L3G.ready) return;")
ins('FRSK','if(!frOn()) ',"{ const R=110, CS=3.2, i0=Math.floor((cx-R)/CS)")
ins('FRST','if(k<7&&frOn()) frStone(px,y,pz,tx,tz,rx,ry,rz,rz*(1-sink),l3ih(hi+k*3,hj+k)); else if(k>=10&&frOn()) frStone(px,y,pz,tx,tz,rx,ry,rz,rz*(1-sink),0.5+0.5*l3ih(hi+k*3,hj+k)); else ',"ball(F,0,0,rz*(1-sink),rx,ry,rz,k>=7?49:10,")
ins('FRSB','if(frOn()) frStone(px,l3ground(px,pz),pz,Math.cos(t*40),Math.sin(t*40),0.18+t*0.2,0.15+t*0.15,0.12,0.05,t); else ',"ball(F,0,0,0.05,0.18+t*0.2,0.15+t*0.15,0.12,10,")
ins('FRGA',' if(frOn()) frGather(ex,ez,CX.fx,CX.fz); else FR.count=0; if(fnOn()) fnUp(); else FN.a=FN.b=0;',"  l3WorldGL(ex,ez,E.season);",True)
ins('FRSH',' frDraw(E.lvp,null,0,1); fnDraw(E.lvp,null,0,1);',"gl.uniformMatrix4fv(P_depth.u.uVP,false,E.lvp); drawBatch(BW); drawVeg(E.lvp,[0,0,0],-1e9,false,true);",True)
ins('FRRF',' frDraw(vpR,eR,wlB-0.05,2);',"const eR=[ex,2*wlB-ey,ez]; drawTerrain(vpR,eR,wlB-0.05);",True)
ins('FRVW',' frDraw(vp,[ex,ey,ez],-1e9,0); fnDraw(vp,[ex,ey,ez],-1e9,0);',"  drawTerrain(vp,[ex,ey,ez],-1e9); l3BldDraw(vp,[ex,ey,ez],-1e9,false);",True)
ins('FRFN','if((kd===2||kd===5)&&fnOn()){ if(kd===2) fnAdd(g,(0.62+q*0.42)*(0.35+0.65*fade),(s===3?0.35:s===0?0.7:0.92),au||s===3?1:0,T(btq,k*0.8),ex,ez); else fnAdd(g,(0.42+q*0.3)*(0.35+0.65*fade)*(s===3?0.75:1),0.95,au?0.5:0.1,T(ftq,k*0.85),ex,ez); } else ',"if(kd===0) addGrass(g[0],g[1],g[2],g[3],0.5+q*0.32,")
# hillsides and mist
if os.path.exists(os.path.join(here,'fellgl.glsl')): ins('FRGL','\n'+rd('fellgl.glsl')+'\n',"  // wet ground shine and snow\n")
if os.path.exists(os.path.join(here,'fellmist.glsl')): ins('FRMI',rd('fellmist.glsl')+' else ',"if(uFellM>0.001){ vec2 q=w.xz/230.;")
# the tarn's low mist lies on the tarn: ground below its level was counted as deep in it, which laid white sheets over every hillside further down
ins('FRMT',"if(uFellM>0.001&&uHx.x>0.5&&uMist.y>500.) avg*=min(1.,800./max(d,1.))*smoothstep(-40.,-2.,w.y-uMist.y)*(1.-smoothstep(500.,1050.,length(w.xz-vec2(4930.,9080.)))); ","float fm=1.-exp(-d*avg*uMist.x*0.03);")
open(f,'w',encoding='utf-8').write(s); print('fells ok',len(s))
