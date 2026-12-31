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
ins('FRJS','\n'+rd('fellrock.js')+'\n'+rd('fellfern.js')+'\n'+rd('fellgrass.js')+'\n'+rd('fellmir.js')+'\n'+rd('fellcrag.js').replace('/*CGFS*/',rd('fellcrag.glsl'))+'\n'+rd('fellbeck.js')+'\n',"R_.l3Draw=function(L){ if(!L3G.ready) return;")
ins('FRSK','if(!frOn()) ',"{ const R=110, CS=3.2, i0=Math.floor((cx-R)/CS)")
ins('FRST','if(k<7&&frOn()) frStone(px,y,pz,tx,tz,rx,ry,rz,rz*(1-sink),l3ih(hi+k*3,hj+k)); else if(k>=10&&frOn()) frStone(px,y,pz,tx,tz,rx,ry,rz,rz*(1-sink),0.5+0.5*l3ih(hi+k*3,hj+k)); else ',"ball(F,0,0,rz*(1-sink),rx,ry,rz,k>=7?49:10,")
ins('FRSB','if(frOn()) frStone(px,l3ground(px,pz),pz,Math.cos(t*40),Math.sin(t*40),0.18+t*0.2,0.15+t*0.15,0.12,0.05,t); else ',"ball(F,0,0,0.05,0.18+t*0.2,0.15+t*0.15,0.12,10,")
ins('FRGA',' if(frOn()) frGather(ex,ez,CX.fx,CX.fz); else FR.count=0; if(fnOn()) fnUp(); else FN.a=FN.b=0; if(gbOn()) gbGather(ex,ez,CX.fx,CX.fz); else GB.vis=[];',"  l3WorldGL(ex,ez,E.season);",True)
ins('FRSH',' frDraw(E.lvp,null,0,1); fnDraw(E.lvp,null,0,1);',"gl.uniformMatrix4fv(P_depth.u.uVP,false,E.lvp); drawBatch(BW); drawVeg(E.lvp,[0,0,0],-1e9,false,true);",True)
ins('FRRF',' frDraw(vpR,eR,wlB-0.05,2);',"const eR=[ex,2*wlB-ey,ez]; drawTerrain(vpR,eR,wlB-0.05);",True)
ins('FRVW',' frDraw(vp,[ex,ey,ez],-1e9,0); fnDraw(vp,[ex,ey,ez],-1e9,0); gbDraw(vp,[ex,ey,ez]);',"  drawTerrain(vp,[ex,ey,ez],-1e9); l3BldDraw(vp,[ex,ey,ez],-1e9,false);",True)
ins('FRFN','if((kd===2||kd===5)&&fnOn()){ if(kd===2) fnAdd(g,(0.62+q*0.42)*(0.35+0.65*fade),(s===3?0.35:s===0?0.7:0.92),au||s===3?1:0,T(s===3?(hv<0.5?[0.19,0.115,0.058]:[0.24,0.17,0.10]):btq,k*0.8),ex,ez); else fnAdd(g,(0.42+q*0.3)*(0.35+0.65*fade)*(s===3?0.75:1),0.95,au?0.5:0.1,T(ftq,k*0.85),ex,ez); } else if(kd!==2&&kd!==5&&gbOn()) continue; else ',"if(kd===0) addGrass(g[0],g[1],g[2],g[3],0.5+q*0.32,")
# hillsides and mist
if os.path.exists(os.path.join(here,'fellgl.glsl')): ins('FRGL','\n'+rd('fellgl.glsl')+'\n',"  // wet ground shine and snow\n")
if os.path.exists(os.path.join(here,'fellmist.glsl')): ins('FRMI',rd('fellmist.glsl')+' else ',"if(uFellM>0.001){ vec2 q=w.xz/230.;")
# the mossy strip beside the stones is narrower, because real grass now grows up to them
ins('FRPE',' if(uHx.x>0.5) ed=ed*1.18+(e2-0.5)*0.22;'," if(ed>1.) discard;\n      float s2=texture(uNoise,vG.xz*4.1).g")
ins('FRPT','\n        '+rd('fellpath.glsl')+'\n        ','c_=c; stone_=stn; jm_=jm; peb_=peb; }')
ins('FRRN','if(uHx.x>0.5) rn=0.5; ','al*=1.-farK*stp2*smoothstep(0.52,0.72,rn)*0.4;')
ins('FRWL','\n'+rd('fellwall.glsl')+'\n','/*</HXW>*/',True)
# the mirror is drawn only when its water can be seen, and more plainly
ins('FRMO','&&mirOn(vp,WL,ex,ey,ez)','const doRefl=quality>0.6&&WL',True)
ins('FRMB','mirBeg(w===WL); ','gl.drawArrays(gl.TRIANGLES,i*6,6); } };')
ins('FRME',' mirEnd();','gl.drawArrays(gl.TRIANGLES,i*6,6);',True)
# bracken beds from far off: wandering outlines, not a grid of round patches; close to, they stay where the plants stand
ins('FRBR','if(uHx.x>0.5){ float bd_=smoothstep(70.,220.,dist); if(bd_>0.){ vec2 q_=mat2(0.80,0.60,-0.60,0.80)*vW.xz; q_+=(vec2(vn(q_*0.017+3.1),vn(q_*0.017+vec2(47.,9.)))-0.5)*70.+(vec2(vn(q_*0.061),vn(q_*0.061+19.))-0.5)*20.; bkN=mix(bkN,0.5+1.45*(vn(q_*0.0083)*0.42+vn(q_.yx*0.023+7.)*0.33+vn(q_*0.071)*0.25-0.5)+(n5-0.5)*0.05,bd_); } } ','/* Beau 2026-12-04: ferns on the high fells too')
# cloud edges: less scatter from pixel to pixel, so no rows of dots
ins('FRCL','ig=mix(ig,0.5+(ig-0.5)*0.35,step(0.5,uHx.w)); ','vec3 lum3=vec3(dot(uAmbSky,vec3(0.3,0.59,0.11))), acc=vec3(0.);')
# trees on the fells: deeper leaf colour, darker hearts, less light added from nowhere
ins('FRTA','if(uHx.x>0.5&&uHx.w>0.5){ float l_=dot(al,vec3(0.3,0.59,0.11)); al=max(mix(vec3(l_),al,1.12),vec3(0.100,0.082,0.044)*smoothstep(0.92,1.12,al.r/max(al.g,1e-4)))*vec3(1.0,0.90,0.95)*(0.42+0.50*vK.y)*(0.72+0.56*texture(uNoise,vW.xz*0.37+vW.y*0.41).g); ao=ao*(0.58+0.46*vK.y*vK.y)+0.07; } ',"float nl=dot(N,uSunDir); float sh=shadow(vW,N*1.5); float wrap=clamp(nl*0.78+0.22,0.,1.); float back=")
ins('FRTB','if(uHx.x>0.5&&uHx.w>0.5) c*=(1.-0.50*pow(max(dot(-V,uSunDir),0.),2.))*mix(vec3(1.),mix(vec3(1.02,0.95,0.93),vec3(0.80,0.62,1.05),smoothstep(0.1,0.85,dot(-V,uSunDir))),smoothstep(0.80,1.0,al.r/max(al.g,1e-4)))*mix(0.74,0.88,vK.y)*(0.80+0.30*smoothstep(-0.5,0.7,N.y)); ','/*</HXT2>*/',True)
# trunks: bark in a wood is weathered and algae-stained, birch is not white paint
ins('FRTK','if(uHx.x>0.5&&uHx.w>0.5){ float lm_=dot(al,vec3(0.3,0.59,0.11)), b_=texture(uNoise,vec2(vUV.x*1.3,vUV.y*0.35)).g; al*=mix(1.,0.40/max(lm_,0.40)*0.80,smoothstep(0.30,0.55,lm_)); al=mix(al,al*vec3(0.62,0.66,0.48),smoothstep(0.42,0.68,b_)*0.75); } ','float sh=shadow(vW,N); float wr=clamp(dot(N,uSunDir)*0.8+0.2,0.,1.); c=al*(mix(uAmbGnd,uAmbSky,N.y*0.5+0.5)*0.7*(0.8+0.3*crev)')
# becks: pools and riffles by turns, dark water between, never one white ribbon from far away
# plants, walls and people close by are lit by the sun, so the ground they stand on is too, not black under them
ins('FRSU','if(uHx.x>0.5) tsh=mix(max(tsh,0.85),tsh,smoothstep(50.,260.,dist)); ','float sh=tsh*shadow(vW+vec3(0.,0.15,0.),N*0.2);')
ins('FRBN','if(uHx.x>0.5) nn*=mix(0.30,1.,smoothstep(0.015,0.09,sl)); ','vec3 N=normalize(vec3(nn.x,1.,nn.y)); float fr=0.02+0.98*pow(1.-max(dot(N,V),0.),5.);\n  vec3 R=reflect(-V,N); vec3 sky=skyBase(')
ins('FRBS','if(uHx.x>0.5) sky=mix(sky,vec3(0.042,0.055,0.022)*(uAmbSky*1.4+uSunCol*uSunVis*0.45)*(0.6+0.8*n1.b),smoothstep(0.55,0.10,abs(R.y)+(n2.r-0.5)*0.3)*0.88), fr*=mix(0.70,0.22,smoothstep(0.03,0.35,sl)); /* low down a beck mirrors its banks and the fells, not the open sky */ ','  // the bed: cobbles and gravel seen through clear, faintly peaty water')
ins('FRBK','if(uHx.x>0.5){ float pr_=texture(uNoise,vec2(p.y*0.071,u*0.12+0.5)).r*0.6+texture(uNoise,vW.xz*0.23).g*0.4, fk_=smoothstep(25.,120.,dist), rg_=texture(uNoise,vW.xz*0.61+vW.y*0.4).b, dk_=smoothstep(0.40,0.62,rg_*0.6+pr_*0.4); foam*=mix(0.12,1.,dk_)*mix(1.,0.62,fk_)*mix(0.30,1.,smoothstep(0.40,0.60,rg_*0.35+st2*0.40+st3*0.25)); c=mix(c,(mix(vec3(0.030,0.034,0.020),vec3(0.115,0.120,0.095),smoothstep(0.35,0.7,rg_*0.5+pr_*0.5)))*lit*1.3,0.80*max(fk_,max(max(veil,k),1.-smoothstep(0.015,0.09,sl)))); a*=smoothstep(1.04,0.55,au+(rg_-0.5)*1.5+(pr_-0.5)*0.4); if(a<0.02) discard; } ','/*</HXB>*/',True)
# the tarn's low mist lies on the tarn: ground below its level was counted as deep in it, which laid white sheets over every hillside further down
ins('FRMT',"if(uFellM>0.001&&uHx.x>0.5&&uMist.y>500.) avg*=min(1.,800./max(d,1.))*smoothstep(-40.,-2.,w.y-uMist.y)*(1.-smoothstep(500.,1050.,length(w.xz-vec2(4930.,9080.)))); ","float fm=1.-exp(-d*avg*uMist.x*0.03);")
# random flecks: an eighth surface, made in the page
ins('FRF8','+1','t=mk(1024,1024,7',True)
ins('FRFK','\n      '+rd('fellfleck.js')+'\n      ','gl.activeTexture(gl.TEXTURE27); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); gl.generateMipmap(gl.TEXTURE_2D_ARRAY);')
# the great fell above the path
ins('CGH','(CG.on?cgH(x,z):0)+','l3det(x,z)*(1-L3D1W)+dr; }')
ins('CGT','cgTick(); ','const inst=L3G.inst; let ni=0; const fpl=frustumPlanes(vp)')
ins('CGV','const cg_=CG.on?cgHit(x0,z0,size):0; if(cg_) hi+=180; ','if(!boxIn(fpl,x0,lo-30,z0,x0+size,hi+30,z0+size)) return; const dx=')
ins('CGS',' if(cg_&&lev>0&&(size>512||d<r*0.85+size*0.15)){ const h=size/2; visit(x0,z0,h,lev-1); visit(x0+h,z0,h,lev-1); visit(x0,z0+h,h,lev-1); visit(x0+h,z0+h,h,lev-1); return; }','d=Math.hypot(dx,dz,dy*0.5), r=base*Math.pow(2,lev);',True)
ins('CGI',' if(cg_&&lev<MAXL) inst[ni*4+3]*=1.7; CG.fl[ni]=cg_;','inst[ni*4+3]=lev>=MAXL?1e9:base*Math.pow(2,lev)*0.5;',True)
ins('CGO',' cgSort(inst,ni);','for(let j=0;j<8;j++) for(let i=0;i<8;i++) visit(i*2048,j*2048,2048,MAXL);',True)
ins('CGD','if(CG.on&&CG.nk){ if(ni>CG.nk){ gl.bindVertexArray(L3G.vao); gl.drawElementsInstanced(gl.TRIANGLES,L3G.nIdx,gl.UNSIGNED_INT,0,ni-CG.nk); } cgDraw(vpX,eye,clipY,L,ex,ey,ez,canopy,ni); cgwDraw(vpX,eye,clipY); cgRockDraw(vpX,eye,clipY); return; } ','gl.bindVertexArray(L3G.vao); gl.drawElementsInstanced(gl.TRIANGLES,L3G.nIdx,gl.UNSIGNED_INT,0,ni); };')
ins('CGL','if(!CG.st) setTimeout(()=>{ try{ if(frOn()) cgLoad(); }catch(e){} },0); ','  if(L3G.ready) return true;\n  try{ P_l3t=prog(VS_L3T,')
# becks: the pattern is laid out in travel time and carried at one steady rate, so it never shears into dashes however long the game has run (it used to move at a different speed at every point)
ins('FRTT','if(frOn()){ let q=0; for(let i=0;i<n;i++){ if(i){ const g=Math.min(1.2,(pts[i][4]+pts[i-1][4])/2), v=(0.35+3.4*Math.sqrt(g))/1.4; q+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1])/v; } pts[i][8]=q; } } else for(const q of pts) q[8]=q[2];\n    ','for(let i=0;i+1<n;i++){ const a=pts[i], b=pts[i+1]; if(Math.hypot((a[0]+b[0])/2-x')
ins('FRTU','if(cgwSmall(vp,eye)) return; ','setCommon(P_l3s,vp,eye,-1e9); const u=P_l3s.u;')
# the far horizon: ridge behind ridge, softening with distance, not a flat blue band with a hard edge
ins('FRHA','vec3 c0_=c; ','if(d.y<h1) c=mix(hc*0.55,uFogCol,0.78);')
ins('FRHZ',' if(uHx.x>0.5&&uHx.w>0.5&&d.y<0.09){ c=c0_; vec2 cr_=normalize(d.xz+1e-5); for(int i=0;i<6;i++){ float f=float(i), s_=1.+f*0.45; float n_=texture(uNoise,cr_*(0.21*s_)+f*0.173).r*0.60+texture(uNoise,cr_*(0.63*s_)+f*0.31).g*0.28+texture(uNoise,cr_*(1.9*s_)+f*0.47).b*0.12, h_=0.030-f*0.020+(n_-0.42)*(0.075-f*0.006); float e_=smoothstep(h_+0.0007,h_-0.0007,d.y); if(e_<=0.) continue; vec3 g_=mix(uFogCol,mix(vec3(0.10,0.15,0.13),vec3(0.055,0.105,0.045),f/5.)*(uAmbSky*1.1+uSunCol*0.35*uSunVis),0.20+0.10*f); g_*=0.93+0.14*texture(uNoise,vec2(dot(cr_,vec2(3.1,1.7)),d.y*9.)+f*0.2).g; g_=mix(g_,uFogCol,0.35*smoothstep(0.,0.05,h_-d.y)); c=mix(c,g_,e_); } }','if(d.y<0.) c=mix(hc,uFogCol,0.55);',True)
s=s.replace("out.push(px,y+0.07,pz,sd,q[2],q[4],hw,q[7],dir)","out.push(px,y+0.07,pz,sd,q[8],q[4],hw,q[7],dir)")
open(f,'w',encoding='utf-8').write(s); print('fells ok',len(s))
