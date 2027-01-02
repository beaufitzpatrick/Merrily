"""Arthur's face: blinking, closed eyes, eyes that look about, a small smile, raised brows (Beau chose it 2026-12-30).
   python3 face1230_apply.py index.html   (face1230.js beside it). After play1230_apply.py, before pie_apply.py; safe to run twice."""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read()
def ins(tag,text,anchor,after=False):
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
def rep(old,new,n=1):
    global s
    if new in s and s.count(new)>=n: return
    assert s.count(old)==n,(s.count(old),old[:90]); s=s.replace(old,new)
ins('FCJS','\n'+open(os.path.join(here,'face1230.js'),encoding='utf-8').read().strip('\n')+'\n',"function arthurMesh(F0,a,b,c,w,o,Mh0){")
ins('FCU',' uniform vec4 uE0; uniform vec4 uE1; uniform vec4 uE2; uniform vec4 uE3; uniform vec4 uE4; uniform vec4 uE5;',"uniform vec4 uFx; uniform mat4 uLVP; uniform sampler2DShadow uShadow;")
ins('FCSET','faceSet(u);',"  gl.uniform1f(u.uHead,E.head); gl.uniform3fv(u.uHeadPos,E.headPos);")
# the eyes: px is the place in the picture; lids are his own skin above the eye drawn down over it
ins('FCEY','''if(uE4.w>0.5&&vid<0.5){ vec2 ts_=vec2(textureSize(uMA,0)), px=fu*ts_, gx_=dFdx(fu), gy_=dFdy(fu); float ft=max(length(gx_*ts_),length(gy_*ts_));
      for(int e_=0;e_<2;e_++){ vec4 C_=e_==0?uE0:uE1; vec2 h_=e_==0?uE2.xy:uE2.zw, c_=e_==0?uE3.xy:uE3.zw; float t_=(px.x-C_.x)/(C_.z-C_.x); if(t_<=0.||t_>=1.) continue; float yb=mix(C_.y,C_.w,t_), k_=pow(4.*t_*(1.-t_),0.8), up_=yb-h_.x*k_, lo_=yb+h_.y*k_, bl=clamp(uE4.z+uE5.z*0.12,0.,1.), ed=mix(up_,lo_-0.08*(lo_-up_),bl), lw=mix(lo_,yb,0.30*uE5.z*(1.-bl)), H_=h_.x*0.9; 
        if(px.y>up_-H_&&px.y<ed){ float q_=(px.y-up_+H_)/max(ed-up_+H_,0.001); vec3 sk=textureGrad(uMA,vec2(px.x,up_-H_+q_*H_*0.93)/ts_,gx_,gy_).rgb; float ln=smoothstep(h_.x*0.34,0.,ed-px.y)*k_; sk*=1.-0.42*ln*bl; sk*=1.+0.05*bl*sin(q_*3.1416); tc=sk; }
        else if(px.y>=ed&&px.y<lw){ float vis=1.-smoothstep(uE4.y*0.5,uE4.y*1.6,ft); vec2 d_=(px-c_-uE5.xy*uE4.xy*vec2(0.55,0.35))/uE4.xy; float r_=length(d_), aa=ft/uE4.y; vec3 w_=vec3(0.80,0.755,0.70)*(0.80+0.20*smoothstep(1.,0.,abs(t_-0.5)*2.)); w_=mix(w_,vec3(0.72,0.50,0.44),0.55*smoothstep(0.72,1.,abs(t_-0.5)*2.)); float an=atan(d_.y,d_.x); vec3 ir=mix(vec3(0.36,0.42,0.40),vec3(0.53,0.56,0.47),smoothstep(0.35,0.75,r_))*(0.86+0.14*sin(an*23.+r_*7.)*vis); ir=mix(ir,vec3(0.15,0.17,0.17),smoothstep(0.74,1.,r_)); vec3 ey=mix(ir,w_,smoothstep(1.-aa,1.+aa,r_)); ey=mix(vec3(0.035),ey,smoothstep(0.38-aa,0.42+aa,r_)); float ct=length((px-c_)/uE4.xy-vec2(-0.30,-0.34)); ey=mix(ey,vec3(1.),0.85*smoothstep(0.17+aa,0.10,ct)); float yy_=(px.y-ed)/max(lw-ed,0.001); ey*=0.55+0.45*smoothstep(0.,0.55,yy_); ey=mix(ey,vec3(0.62,0.40,0.34),0.6*smoothstep(0.86,1.,yy_)); float ey_=smoothstep(0.,0.10,min(t_,1.-t_))*vis; tc=mix(tc,ey,ey_); }
        else if(px.y>=lw&&px.y<lo_+0.1){ tc=textureGrad(uMA,vec2(px.x,lo_+(px.y-lw)+0.6)/ts_,gx_,gy_).rgb; } } }''',"tc=texture(uMA,fu).rgb;",after=True)
rep("p=ca_?ca_.ps:L.p, n=ca_?ca_.n:L.n,","p=faceP(Mh,L,ca_?ca_.ps:L.p,o), n=ca_?ca_.n:L.n,")
ins('FCSEE','if(!Mh0) faceSees(o); ',"const Mh=o.ppM||(Mh0?MESH[Mh0]:MESH[L3G.aNow=alkMesh(CX.x,CX.z)||'art']); if(!Mh) return false;")
rep("Mh.tex=t; L3G.mtx[name]=t;","Mh.tex=t; Mh.nm=name; L3G.mtx[name]=t;")
rep("function hairDraw(Mh,M,s,wx,O,AX,dzm,dC){ const h=Mh.hair, SG=h.SG,","function hairDraw(Mh,M,s,wx,O,AX,dzm,dC){ const h=Mh.hair, hp_=faceHair(h), SG=h.SG,")
rep("x=h.pos[i]*kx, y=h.pos[i+1]*s, z=h.pos[i+2]*kx,","x=hp_[i]*kx, y=hp_[i+1]*s, z=hp_[i+2]*kx,")
open(f,'w',encoding='utf-8').write(s); print('face ok',len(s))
