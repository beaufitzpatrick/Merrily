#!/usr/bin/env python3
"""The enhancement layer (Beau's graphics and cinematics brief, 2026-12-26). Run LAST on both stamped pages:
   python3 fx_apply.py index.html      (fxpre.js, fxgl.js and fx.js beside it; safe to run twice)"""
import sys,os,re
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read()
rd=lambda n:open(os.path.join(here,n),encoding='utf-8').read().strip('\n')
def block(tag,body,anchor,after=False):
    """put a marked block beside the anchor, or replace the one already there"""
    global s
    a,b='//<%s>'%tag,'//</%s>'%tag
    if a in s:
        i=s.index(a); j=s.index(b)+len(b); s=s[:i]+body+s[j:]; return
    assert s.count(anchor)==1,(tag,s.count(anchor))
    s=s.replace(anchor,(anchor+'\n'+body) if after else (body+'\n'+anchor))
def rep(old,new,n=1):
    global s
    if new in s: return
    assert s.count(old)==n,(s.count(old),old[:90])
    s=s.replace(old,new)
first='//<FXPRE>' not in s
block('FXPRE',rd('fxpre.js'),"const GLR=(()=>{")
block('FXGL',rd('fxgl.js'),"let lastT=0, slowN=0;\nR_.draw=function(){")
# ---- renderer hooks
rep("uniform mat4 uLVP; uniform sampler2DShadow uShadow;","uniform vec4 uFx; uniform mat4 uLVP; uniform sampler2DShadow uShadow;")
rep("gl.uniform1f(u.uFogD,E.fogD); gl.uniform1f(u.uTime,animT);","if(u.uFx) gl.uniform4fv(u.uFx,E.go?FXZ:FXU); gl.uniform1f(u.uFogD,E.fogD); gl.uniform1f(u.uTime,animT);")
rep("buildView(); environment(); upl=SB?0","buildView(); environment(); fxEnv(); upl=SB?0")
rep("if(GLR.ok&&S.gfx!==0) leavesGL(); }","if(GLR.ok&&S.gfx!==0) leavesGL(); fxBits(); }")
i_=s.index("R_.draw=function(){"); h_,t_=s[:i_],s[i_:]; o_="  // 3: the view\n  gl.bindFramebuffer(gl.FRAMEBUFFER,null);"; n_=o_.replace("null","fxView()")
if n_ not in t_: s=h_+t_.replace(o_,n_,1)   # the first one is the canal; Level 3's own view further down is left alone
rep("  drawFX(vp,[ex,ey,ez]);\n  gl.bindVertexArray(null);\n  // 2D overlay","  drawFX(vp,[ex,ey,ez]);\n  gl.bindVertexArray(null); fxFinish(nr,fr);\n  // 2D overlay")
block('FXSCN',rd('fxscn.js'),"let lastT=0, slowN=0;\nR_.draw=function(){")
block('FXUI',rd('fx.js'),"// idle background behind the title\n")
# ---- figures: heads that turn, hands that can be put where they belong. All of it is idle unless a pose asks for it
rep("B[1]=fgMul(torso,fgRot(0,-(((o.lean||0)+0.3*run)*0.8+0.1*kn)+(o.nod||0),J.neck));","B[1]=fgMul(torso,fgRot(0,-(((o.lean||0)+0.3*run)*0.8+0.1*kn)+(o.nod||0),J.neck)); if(o.hy||o.hr){ B[1]=fgMul(torso,fgMul(fgRot(1,o.hy||0,J.neck),fgMul(fgRot(2,o.hr||0,J.neck),fgRot(0,-(((o.lean||0)+0.3*run)*0.8+0.1*kn)+(o.nod||0),J.neck)))); }")
rep("  const r=meshDraw(Mh,F,q); if(!r) return false;","  if(ps.ik||ps.hy||ps.np||ps.ln||ps.hr||ps.bd) fxPose(q,ps,Mh,F); const r=meshDraw(Mh,F,q); if(!r) return false; if(ps.post) ps.post(r,kH);")
rep("K=window.__FIGK||1, P=(x,y,z)=>F0(a+f*x*K,b+y*K,c+z*K),","K=window.__FIGK||1, P=(x,y,z)=>{ if(P.hr){ const h_=P.hr(x,y,z); x=h_[0]; y=h_[1]; z=h_[2]; } return F0(a+f*x*K,b+y*K,c+z*K); },")
rep("const sx=lean*3, sz=hh+0.35,","const sx=(lean+(o.pose&&o.pose.lean||0))*3, sz=hh+0.35,")
rep("if(PO.tp&&m===tm){ tg=","if(PO.tps&&PO.tps[m>0?1:0]){ const h_=PO.tps[m>0?1:0]; tg=[h_[0]/K,h_[1]/K,h_[2]/K]; k=h_[3]==null?1:h_[3]; } else if(PO.tp&&m===tm){ tg=")
rep("  const nod=mv?0.008*Math.sin(t*2):0.006*idl, hx=sx+0.012,","  if(PO&&(PO.hy||PO.np||PO.hr)){ const y_=PO.hy||0, p_=PO.np||0, r_=PO.hr||0, cy_=Math.cos(y_), sy_=Math.sin(y_), cp_=Math.cos(p_), sp_=Math.sin(p_), cr_=Math.cos(r_), sr_=Math.sin(r_), pz_=sz+0.05; P.hr=(x,y,z)=>{ x-=sx; z-=pz_; let q=y*cr_+z*sr_; z=z*cr_-y*sr_; y=q; q=x*cp_+z*sp_; z=z*cp_-x*sp_; x=q; return [sx+x*cy_-y*sy_,x*sy_+y*cy_,pz_+z]; }; } const bl_=PO&&PO.bl!=null?PO.bl:1, bw_=PO&&PO.brow||0;\n  const nod=mv?0.008*Math.sin(t*2):0.006*idl, hx=sx+0.012,")
rep("0.02+Math.sin(an)*0.03),0.006,0.0085,0.0085,12,eg,4);","0.02+Math.sin(an)*0.03*bl_),0.006,0.0085,0.0085,12,eg,4);")
rep("Bl(H(ex,m*0.062+u*0.07,0.078-u*u*0.05+m*u*0.012)","Bl(H(ex,m*0.062+u*0.07,0.078+bw_-u*u*0.05+m*u*0.012)")
rep("mc3(mou,0.85),5); }\n  CYLK=k0; return true; }","mc3(mou,0.85),5); }\n  P.hr=null; CYLK=k0; return true; }")
rep("if(cm!==1&&!(S.inside&&!S.auto&&!onR)){ const me=","if(MM.live&&MM.S===S&&MM.sc) R_.mmDraw(F); else if(cm!==1&&!(S.inside&&!S.auto&&!onR)){ const me=")
rep("  if(window.__PM){ const q=window.__PM; Pm=","  if(FXCAM.pm){ FXCAM.game=[Pm.slice(),VD,camS]; Pm=FXCAM.pm.slice(); VD=Pm[3]>=Pm[0]?1:-1; camS=Pm[0]-VD*(40+30*Math.min(4,Math.abs((Pm[4]-Pm[1])/((Pm[3]-Pm[0])||0.1)))); }\n  if(window.__PM){ const q=window.__PM; Pm=")
rep("al=mix(al,al*0.55,step(0.72,n3)*clamp(1.-dist/40.,0.,1.));","al=mix(al,al*0.55,step(0.72,n3)*clamp(1.-dist/40.,0.,1.)*(uFx.y>0.5?0.:1.));")
# ---- water
rep("  float fr=0.03+0.97*pow(1.-max(dot(N,V),0.),5.); float sh=shadow(vW,vec3(0.,1.,0.));\n  vec3 body=","""  float fxs=0.; if(uFx.x>0.5){ // the enhancement layer: fine crossing ripples, rings from rain and from the odd fish, a little movement along the edges
    vec2 q=vW.xz, m=vec2(0.); float nr=1./(1.+dist*0.05); m+=(texture(uNoise,q*0.83+uTime*vec2(0.031,-0.017)).rg-0.5)*0.55*nr; m+=(texture(uNoise,q*0.61-uTime*vec2(0.022,0.029)).gb-0.5)*0.5*nr; m+=(texture(uNoise,q*4.7+uTime*vec2(0.07,0.05)).rg-0.5)*0.3*nr*nr; float calm=texture(uNoise,q*0.017+uTime*0.0011).r; m*=0.45+1.1*smoothstep(0.3,0.7,calm);
    float rn=uFx.w*(1.-uIce); int NL=rn>0.01?4:1; if(dist<48.) for(int L=0;L<NL;L++){ bool fish=L==0; float sc=fish?0.09:1.15+0.63*float(L), sp=fish?0.16:0.95+0.2*float(L); vec2 g=q*sc+float(L)*7.31, id=floor(g); float h=fract(sin(dot(id,vec2(127.1,311.7)))*43758.5453), ph=uTime*sp+h*9., k=floor(ph), t=ph-k; vec2 r2=fract(sin(vec2(dot(id+k,vec2(269.5,183.3)),dot(id-k,vec2(113.5,271.9))))*43758.5453); if(fish&&r2.x*r2.y<0.82) continue; if(!fish&&r2.y>rn) continue; vec2 d=(fract(g)-0.25-0.5*r2)/sc; float R=t*(fish?1.15:0.2), l=length(d), w=fish?0.075:0.022, a=exp(-(l-R)*(l-R)/(w*w))*sin((l-R)/w*2.4)*(1.-t)*smoothstep(0.,0.06,t); m+=d/max(l,0.01)*a*(fish?1.5:2.6)*smoothstep(48.,14.,dist); }
    N=normalize(N+vec3(m.x,0.,m.y)*(0.16+0.5*uRipple)*(1.-uIce)); fxs=texture(uNoise,q*0.045+3.1).g*0.6+texture(uNoise,q*0.16-uTime*0.004).r*0.4; }
  float fr=0.03+0.97*pow(1.-max(dot(N,V),0.),5.); float sh=shadow(vW,vec3(0.,1.,0.));
  vec3 body=""")
rep("+lights(vW,N)*uWaterCol*2.;\n","+lights(vW,N)*uWaterCol*2.; if(uFx.x>0.5) body*=mix(vec3(0.82,0.95,0.92),vec3(1.5,1.16,0.72),smoothstep(0.35,0.65,fxs)); // silt hangs in the water in slow clouds\n")
if 'clamp(wk*1.8-0.25' in s: # the wakes from the wildlife patch
    rep("  c+=uSunCol*gl*0.5; c=mix(c,vec3(0.86,0.9,0.92)*tone(uAmbSky+uSunCol*0.3*sh),clamp(wk*1.8-0.25,0.,0.62));","  c+=uSunCol*gl*0.5; if(uFx.x>0.5){ float vis=uSunVis<0.001?1.:uSunVis, gh=max(dot(N,Hh),0.); c+=uSunCol*vis*sh*(pow(gh,900.)*1.1+pow(gh,90.)*0.10); } c=mix(c,vec3(0.86,0.9,0.92)*tone(uAmbSky+uSunCol*0.3*sh),clamp(wk*1.8-0.25,0.,0.62)*(uFx.x>0.5?0.75*smoothstep(0.42,0.7,texture(uNoise,vUV*vec2(0.9,2.6)-vec2(0.,uTime*0.05)).r*0.6+texture(uNoise,vUV*vec2(4.1,5.3)+uTime*0.04).b*0.4):1.));")
else:
    rep("  c+=uSunCol*gl*0.5;","  c+=uSunCol*gl*0.5; if(uFx.x>0.5){ float vis=uSunVis<0.001?1.:uSunVis, gh=max(dot(N,Hh),0.); c+=uSunCol*vis*sh*(pow(gh,900.)*1.1+pow(gh,90.)*0.10); }")
# ---- the towpath, wet boards and paint, light off the water on the cabin ceiling
rep("al=mix(al,al*vec3(0.5,0.62,0.38),smoothstep(0.55,0.8,texture(uNoise,vUV*0.05).g)*0.6); spec=0.02+wt*0.25;","al=mix(al,al*vec3(0.5,0.62,0.38),smoothstep(0.55,0.8,texture(uNoise,vUV*0.05).g)*0.6); float pdl=0.; if(uFx.y>0.5){ float kn=clamp(1.-dist/55.,0.,1.), tr=texture(uNoise,vec2(vUV.x*0.021,vUV.y*0.62)).g*0.6+texture(uNoise,vec2(vUV.x*0.09,vUV.y*1.9)).r*0.4, gr=texture(uNoise,vUV*17.).r, gr2=texture(uNoise,vUV*41.).b, lo=texture(uNoise,vUV*vec2(0.13,0.4)+0.7).r; al*=mix(vec3(0.72,0.66,0.56),vec3(1.16,1.1,1.0),smoothstep(0.3,0.68,tr)); al*=mix(1.,0.78+0.5*gr,kn); al=mix(al,vec3(0.40,0.38,0.34),smoothstep(0.70,0.80,gr2)*kn*0.55); al=mix(al,vec3(0.055,0.085,0.022)*(0.6+gr),smoothstep(0.60,0.72,texture(uNoise,vec2(vUV.x*0.35,vUV.y*0.8+5.)).g*0.6+tr*0.4)*0.62); if(uFx.y>1.5){ vec2 lq=vUV*7., li=floor(lq); float lh=fract(sin(dot(li,vec2(127.1,311.7)))*43758.5453), l2=fract(lh*57.3); vec2 lp=fract(lq)-0.3-0.4*vec2(l2,fract(lh*91.1)); float la=lh*6.28; lp=vec2(lp.x*cos(la)-lp.y*sin(la),lp.x*sin(la)+lp.y*cos(la)); al=mix(al,mix(vec3(0.34,0.14,0.03),vec3(0.42,0.27,0.05),l2),step(lh,0.12+0.5*smoothstep(0.45,0.7,lo))*smoothstep(0.24,0.17,length(lp*vec2(1.,1.9)))*kn*0.9); } pdl=uFx.z*smoothstep(0.66-0.13*uFx.z,0.70-0.12*uFx.z,lo*0.62+(1.-tr)*0.38)*(1.-sn); al=mix(al,vec3(0.02,0.021,0.02),pdl*0.85); N=normalize(mix(N+vec3(gr-0.5,0.,gr2-0.5)*0.5*kn,vec3(0.,1.,0.),pdl)); } gloss=max(gloss,pdl*0.95); spec=0.02+wt*0.25;")
rep("  c+=em; c=fog(c,vW); o=vec4(tone(c),1.); }`;\nconst VS_DEPTH","  if(uFx.x>0.5&&inC>0.5&&Nl.z<-0.4&&uTun<0.5){ /* the sun off the canal, dancing on the cabin ceiling */ vec2 q=Lc.xy*1.15; float a1=texture(uNoise,q*0.31+uTime*vec2(0.021,0.013)).r, a2=texture(uNoise,q*0.37-uTime*vec2(0.017,0.023)+0.4).g; float ca=pow(clamp(1.-abs(a1-a2)*7.,0.,1.),5.); c+=uSunCol*uSunVis*ca*0.10*smoothstep(0.02,0.2,uSunDir.y)*(0.35+0.65*smoothstep(0.1,0.9,abs(Lc.y))); }\n  c+=em; c=fog(c,vW); o=vec4(tone(c),1.); }`;\nconst VS_DEPTH")
rep("  vec3 c=al*(amb+uSunCol*sh*nl+lights(vW,N)*0.6)+uSunCol*sp; c=mix(c,vec3(0.82","  vec3 c=al*(amb+uSunCol*sh*nl+lights(vW,N)*0.6)+uSunCol*sp; if(uFx.x>0.5){ /* paint, brass and wet boards take the sky */ float pk=max(al.r,max(al.g,al.b))-min(al.r,min(al.g,al.b)), brs=smoothstep(0.10,0.3,al.r-al.b)*smoothstep(0.12,0.35,al.r), tealK=smoothstep(0.004,0.03,al.b-al.r); vec3 Rr=reflect(-V,N); float f5=pow(1.-max(dot(N,V),0.),5.); vec3 en=Rr.y>0.?skyBase(Rr):mix(uHor*0.4,uAmbGnd*0.8,clamp(-Rr.y*2.,0.,1.)); float tn=texture(uNoise,vec2(atan(Rr.z,Rr.x)*1.7,Rr.y*1.2)).r; en=mix(en,vec3(0.035,0.07,0.022)*(uAmbSky*1.5+uSunCol*uSunVis*0.4),smoothstep(0.42,0.08,Rr.y+tn*0.25-0.12)*smoothstep(-0.4,-0.05,Rr.y)*0.8); float up=smoothstep(0.55,0.9,N.y), wetn=uWet*up*smoothstep(0.35,0.62,texture(uNoise,vP.xy*0.9).r+uWet*0.22); float bead=0.; if(uWet>0.05&&dist0(vW)<16.){ vec2 bq=(abs(N.y)>0.5?vP.xy:vP.xz)*38., bi=floor(bq); float bh=fract(sin(dot(bi,vec2(127.1,311.7)))*43758.5453); vec2 bd=fract(bq)-0.3-0.4*vec2(fract(bh*37.),fract(bh*71.)); bead=step(bh,0.5*uWet)*smoothstep(0.3*bh+0.12,0.05,length(bd))*smoothstep(16.,6.,dist0(vW)); } float gk=tealK*(0.05+0.7*f5)+wetn*(0.08+0.8*f5)+bead*0.35; c=mix(c,en,clamp(gk,0.,0.42)); c+=en*al*brs*0.35; c+=uSunCol*sh*uSunVis*(brs*al*pow(max(dot(Rr,uSunDir),0.),30.)*1.6+(tealK+wetn)*pow(max(dot(Rr,uSunDir),0.),160.)*0.5); } c=mix(c,vec3(0.82")
rep("const FS_BM=`in vec3 vW;","const FS_BM=`float dist0(vec3 w){ return length(uEye-w); } in vec3 vW;")
open(f,'w',encoding='utf-8').write(s); print('fx applied to',f,len(s))
