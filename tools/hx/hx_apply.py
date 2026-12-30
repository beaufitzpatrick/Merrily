#!/usr/bin/env python3
"""Lifelike plants, surfaces and sky (Beau, 2026-12-30). Run on both stamped pages after fx_apply.py and before pie_apply.py:
   python3 hx_apply.py index.html      (hx.js beside it; pages need art/hx/plants.webp, surf.webp, surfh.webp; safe to run twice)"""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read()
body=open(os.path.join(here,'hx.js'),encoding='utf-8').read().strip('\n')
def ins(tag,text,anchor,after=False,start=0):
    """a marked piece beside an anchor; replaced in place when it is already there"""
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
def rep(old,new,n=1):
    global s
    if new in s and s.count(new)>=n: return
    assert s.count(old)==n,(s.count(old),old[:90]); s=s.replace(old,new)
# --- the loader, beside the old atlas
ins('HXJS','\n'+body+'\n',"function setCommon(P,vp,eye,clipY){")
ins('HXSET',"hxCommon(u);","  gl.uniform1f(u.uHead,E.head); gl.uniform3fv(u.uHeadPos,E.headPos);")
rep("gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D,atlasTex);","gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D,hxAtlas());",2)
# --- shared shader code
ins('HXCOM',"""
uniform vec4 uHx; uniform highp sampler2DArray uHA;
vec3 natG(vec3 a,float k){ /* grass and leaves are yellower than a computer's green */ float l=dot(a,vec3(0.3,0.59,0.11)), g=smoothstep(-0.05,0.22,(a.g-a.r)/max(a.g,1e-4)); vec3 t=uHx.y<1.5?vec3(0.84,1.18,0.30):uHx.y<2.5?vec3(0.98,1.12,0.33):vec3(0.96,1.09,0.46); return mix(a,t*l,k*g); }
vec4 hxT(int k,vec2 p){ /* one surface laid at two angles and sizes and mixed by height, so no tile repeats */ float sz=k==0?1.1:k==1?1.6:k==2?1.5:k==3?1.0:k==4?1.1:k==5?1.2:2.4; vec2 q=p/sz, dx=dFdx(q), dy=dFdy(q); mat2 R=mat2(0.62,0.51,-0.51,0.62); float n=texture(uNoise,p*0.043).r*0.6+texture(uNoise,p*0.19+0.3).g*0.4; float w0=(n-0.5)*3.2; vec4 a=vec4(0.), b=a; if(w0<0.42) a=textureGrad(uHA,vec3(q,float(k)),dx,dy); if(w0>-0.42) b=textureGrad(uHA,vec3(R*q+0.37,float(k)),R*dx,R*dy); vec4 c=w0<=-0.42?a:w0>=0.42?b:mix(a,b,smoothstep(-0.12,0.12,(b.a-a.a)*0.5+w0)); return vec4(pow(c.rgb,vec3(2.2)),c.a); }
float hxM(int k){ return k==0?0.1485:k==1?0.158:k==2?0.227:k==3?0.271:k==4?0.139:k==5?0.0758:0.164; }
vec3 hxN(vec3 N,float h,vec3 p){ vec3 sx=dFdx(p), sy=dFdy(p), r1=cross(sy,N), r2=cross(N,sx); float d=dot(sx,r1); vec3 g=sign(d)*(dFdx(h)*r1+dFdy(h)*r2); return normalize(max(abs(d),1e-9)*N-clamp(g,-abs(d)*1.6,abs(d)*1.6)); }
""","vec3 skyBase(vec3 d){ float t=clamp(d.y,0.,1.);")
# --- ground, paths and stone on the canals, in the towns and on the fells' walls
ins('HXW',"""
  if(uHx.x>0.5&&inC<0.5){ float kn=clamp(1.-dist/75.,0.,1.), kf=smoothstep(260.,30.,dist); bool up=abs(Ng.y)>0.5; vec3 L_=vec3(0.3,0.59,0.11);
    if(m==1||m==22){ vec2 p=vUV; float n1=texture(uNoise,p*0.011).r, n2=texture(uNoise,p*0.09).g, n3=texture(uNoise,p*0.31+0.6).b, big=texture(uNoise,p*0.0037+0.2).g; vec3 ap=mix(vec3(dot(vCol,vec3(0.3,0.6,0.1))),vCol,0.8)*0.45*(0.68+0.6*n1)*(0.84+0.32*n2); ap=natG(ap,0.9); ap=mix(ap,ap*vec3(1.22,1.06,0.72),smoothstep(0.45,0.8,n2*0.6+big*0.5)*0.75);
      float w=smoothstep(0.42,0.58,n3*0.5+n1*0.5); vec4 c=vec4(vec3(mix(0.1485,0.158,w)),0.5); if(kf>0.){ vec4 a=c, b=c; if(w<1.) a=hxT(0,p); if(w>0.) b=hxT(1,p); c=mix(a,b,w); } vec3 dt=c.rgb/mix(0.1485,0.158,w); vec3 gr=ap*mix(vec3(1.),dt,kf); gr=mix(gr,c.rgb*dot(ap,L_)/0.155,0.35*kf); float h=c.a;
      if(uHx.y>1.5&&uHx.y<2.5&&uHx.z>0.01&&kf>0.){ vec4 l=hxT(4,p); float lk=smoothstep(0.62,0.42,texture(uNoise,p*0.13+0.4).r*0.6+texture(uNoise,p*0.71).g*0.4+(0.5-l.a)*0.25)*uHx.z*kf; gr=mix(gr,l.rgb*0.55,lk*0.75); h=mix(h,l.a,lk); }
      if(m==22){ vec4 e=hxT(5,p); float t=smoothstep(0.1,0.7,vUV.y+(e.a-0.5)*0.5+n3*0.3-0.15); gr=mix(e.rgb*(0.7+0.5*n1),gr,t); h=mix(e.a,h,t); }
      al=mix(gr,vec3(0.86,0.89,0.93),sn*smoothstep(0.35,0.75,N.y)*(0.75+0.25*n2)); N=hxN(Ng,h*0.022*kn*kn,vG); amb*=mix(1.,0.62+0.55*h,kn); }
    else if(m==2&&uHx.w>0.5){ vec4 c=hxT(6,vG.xz*1.6); vec3 dt=c.rgb/0.164; al*=mix(1.,dot(dt,L_),0.6*kf); N=hxN(N,c.a*0.008*kn*kn,vG); }
    else if(m==2){ vec4 c=hxT(2,vUV); float tr=texture(uNoise,vec2(vUV.x*0.021,vUV.y*0.62)).g*0.6+texture(uNoise,vec2(vUV.x*0.09,vUV.y*1.9)).r*0.4, big=texture(uNoise,vUV*0.05).g, lo=texture(uNoise,vUV*vec2(0.13,0.4)+0.7).r; vec3 b=c.rgb*vec3(1.12,1.,0.80)*(dot(vCol,L_)/0.27)*mix(0.72,1.12,smoothstep(0.3,0.68,tr))*(0.85+0.3*big);
      float gk=smoothstep(0.60,0.74,texture(uNoise,vec2(vUV.x*0.35,vUV.y*0.8+5.)).g*0.6+tr*0.4+(0.5-c.a)*0.12); vec4 g=hxT(0,vUV); b=mix(b,g.rgb*0.62,gk*0.8); float h=mix(c.a,g.a,gk);
      if(uFx.y>1.5&&uHx.z>0.01){ vec4 l=hxT(4,vUV); float lk=smoothstep(0.46,0.62,lo*0.7+(l.a-0.5)*0.35+0.12)*uHx.z; b=mix(b,l.rgb*0.7,lk*0.8*kf); h=mix(h,l.a,lk); }
      float pd=uFx.y>0.5?uFx.z*smoothstep(0.66-0.13*uFx.z,0.70-0.12*uFx.z,lo*0.62+(1.-tr)*0.38-(h-0.5)*0.12)*(1.-sn):0.; b=mix(b,vec3(0.02,0.021,0.02),pd*0.85)*(1.-wt*0.35); al=mix(b,vec3(0.86,0.89,0.93),sn*0.85); N=hxN(Ng,h*0.014*kn*(1.-pd),vG); amb*=mix(1.,0.7+0.42*h,kn); }
    else if(m==10){ /* boulders and rough rock: laid from the side and from above, moss and lichen where rain settles */ vec3 w3=pow(abs(normalize(mix(Ng,N,0.5))),vec3(3.)); w3/=w3.x+w3.y+w3.z; vec4 c=hxT(6,vG.xz)*w3.y; if(w3.x>0.08) c+=hxT(6,vG.zy+0.37)*w3.x; if(w3.z>0.08) c+=hxT(6,vG.xy+0.71)*w3.z; float n1=texture(uNoise,vG.xz*0.31+vG.y*0.23).r, n2=texture(uNoise,vG.xz*1.7+vG.y*1.3).g; vec3 b=c.rgb/0.164*dot(vCol,L_)*vec3(1.02,1.,0.95)*(0.62+0.5*n1); vec3 rn=vec3(texture(uNoise,vG.xz*0.83+vG.y*0.61).r,texture(uNoise,vG.zy*0.71+0.4).g,texture(uNoise,vG.xy*0.77+0.8).b)-0.5; vec3 Nr=normalize(Ng*0.8+vec3(0.,0.25,0.)+rn*1.7*kn); float ms=smoothstep(0.1,0.75,Nr.y)*smoothstep(0.40,0.54,n1*0.6+n2*0.4+(0.5-c.a)*0.3); vec4 g=hxT(0,vG.xz*1.9); b=mix(b,g.rgb*vec3(0.75,0.8,0.7),ms*0.8); b=mix(b,vec3(0.42,0.43,0.36)*(0.6+c.a*0.6),smoothstep(0.64,0.72,n2)*0.35*(1.-ms)); al=mix(b*(1.-0.35*wt),vec3(0.86,0.89,0.93),sn*smoothstep(0.35,0.75,Ng.y)); N=hxN(Nr,c.a*0.03*kn*kn,vG); amb*=mix(1.,0.6+0.6*c.a,kn); }
    else if(m==4||m==28||m==30||m==14||m==9||m==80||m==29||m==20||m==50||m==3||m==48){ bool brk=m==3||m==48, rgh=m==29||m==20||m==50; int k=rgh?6:3; vec2 p=(m==20||m==50||m==29)?(up?vG.xz:vec2(vG.x+vG.z,vG.y)):vUV; p*=brk?1.7:1.; vec4 c=hxT(k,p); vec3 dt=c.rgb/hxM(k); float st=(brk?0.5:m==80?0.55:0.95)*kf; al*=mix(vec3(1.),mix(vec3(dot(dt,L_)),dt,brk?0.2:0.75),st); N=hxN(N,c.a*(brk?0.003:0.013)*kn*kn,vG); amb*=mix(1.,0.72+0.45*c.a,st*kn); }
    else if(m==27||m==41){ al=natG(al,0.8); float f1=texture(uNoise,vUV*0.0031).r; al*=0.85+0.3*f1; }
    else if(m==83||m==84) al=mix(al,natG(al,0.8),0.8); }
  if(uHx.x>0.5&&inC>0.5){ /* below deck: aged brass instead of yellow, painted boards instead of flat white */ float mx=max(al.r,max(al.g,al.b)), mn=min(al.r,min(al.g,al.b)), sa=(mx-mn)/(mx+1e-3), gn=texture(uNoise,vec2(Lc.x*2.1+Lc.z,Lc.z*3.7+Lc.y)).r, gn2=texture(uNoise,vec2(Lc.x*0.7,Lc.z*9.)).g; if(sa>0.38&&al.r>0.33&&al.g>0.6*al.r&&al.b<0.62*al.r) al=mix(al,vec3(0.40,0.27,0.115)*(0.65+0.7*gn),0.85); else if(sa<0.22&&mx>0.42&&abs(Nl.y)>0.6){ float bx=fract(Lc.x/0.14), gv=smoothstep(0.045,0.,min(bx,1.-bx)); al*=vec3(1.,0.965,0.89)*(0.86+0.16*gn2)*(0.92+0.12*gn)*(1.-0.38*gv); } }
""","  float sh=shadow(vW,Ng*mix(0.16,0.035,inC))*(1.-uTun); float nl=max(dot(N,uSunDir),0.);")
# --- leaves: light comes through them, shade is never black, thin sprays keep their body far off, and a curtain of leaves between the eye and the boat parts
ins('HXT1',"if(uHx.x>0.5){ float lod=log2(max(fwidth(vUV.y)*512.,1.)), de=length(uEye-vW); float th=mix(0.45,0.2,clamp(lod/4.5,0.,1.)); cov=clamp((t.a-th)/max(fwidth(t.a),0.001)+0.5,0.,1.); if(uA2C>0.5) cov=mix(cov,clamp(t.a*1.7,0.,1.),clamp(lod-0.7,0.,1.)*(uHx.y>2.5?1.:0.5)); { vec2 ec=fract(vUV); float eb=0.012+exp2(min(lod,5.))/640.; if(min(min(ec.x,ec.y),1.-max(ec.x,ec.y))<eb) discard; } float fd=smoothstep(1.2,5.5,de); vec3 ab=uBO-uEye; float L2=dot(ab,ab); if(L2<2500.){ float q=clamp(dot(vW-uEye,ab)/L2,0.,1.); float rd=length(uEye+ab*q-vW); fd*=mix(1.,smoothstep(0.8,2.6,rd),step(0.02,q)*step(q,0.96)); } float dz=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(0.06711056,0.00583715)))); if(uA2C>0.5) cov*=clamp(fd+(dz-0.5)*0.22*step(fd,0.98),0.,1.); else if(fd<dz) discard; if(uA2C>0.5){ if(cov<0.02) discard; } else if(t.a<th) discard; } else ","if(uA2C>0.5){ if(cov<0.02) discard; } else if(t.a<0.42) discard; vec3 al=")
rep("float ao=0.05+0.95*vK.y*vK.y*vK.y*(0.7+0.3*smoothstep(0.,0.8,N.y*0.5+0.5));","float ao=0.05+0.95*vK.y*vK.y*vK.y*(0.7+0.3*smoothstep(0.,0.8,N.y*0.5+0.5)); if(uHx.x>0.5){ al=natG(al,mix(0.45,0.8,uHx.w))*mix(1.2,0.55,uHx.w); ao=(0.36+0.7*vK.y*vK.y)*(0.75+0.25*smoothstep(0.,0.8,N.y*0.5+0.5)); }")
ins('HXT2',"if(uHx.x>0.5){ float fw_=max(dot(-V,uSunDir),0.); c+=al*vec3(1.15,1.3,0.4)*(uHx.y>2.5?0.12:1.)*uSunCol*uSunVis*(sh*(0.22+0.9*fw_*fw_)+0.10*fw_)*(0.4+0.6*vK.y); } ","al=mix(al,vec3(0.86,0.89,0.93),uSnow*0.5*smoothstep(0.2,0.8,N.y)); }")
# --- grass, reeds and flowers
ins('HXG1',"if(uHx.x>0.5){ float lod=log2(max(fwidth(vUV.y)*512.,1.)), th=mix(0.42,0.16,clamp(lod/4.5,0.,1.)); cov=clamp((t.a-th)/max(fwidth(t.a),0.001)+0.5,0.,1.); if(uA2C>0.5){ if(cov<0.02) discard; } else if(t.a<th) discard; float ey=fract(vUV.y), eb=0.016+exp2(min(lod,5.))/512.; if(ey<eb||ey>1.-eb*0.7) discard; } else ","if(uA2C>0.5){ if(cov<0.02) discard; } else if(t.a<0.45) discard; vec3 al=")
ins('HXG2',"if(uHx.x>0.5){ al=natG(al,0.8)*(0.8+0.5*texture(uNoise,vW.xz*0.21).r); if(uHx.y<0.5||uHx.y>2.5){ float pu=uHx.w*smoothstep(0.,0.03,al.b-al.g); al=mix(al,dot(al,vec3(0.3,0.59,0.11))*vec3(1.15,1.,0.6),pu); } /* heather flowers in late summer and autumn only */ if(!flat_){ al*=mix(0.7,1.05,vY); } al+=al*uSunCol*uSunVis*0.; } ","vec3 N=vec3(0.,1.,0.); float sh=shadow(vW,N); vec3 V=normalize(uEye-vW); float back=pow(max(dot(-V,uSunDir),0.),2.)*0.5*uSunVis;")
rep("[0.05,0.07,0.34,0.1][E.season]*","[0.05,0.07,0.34,0.1][E.season]*(hxOn()&&E.season<2?0:1)*")
# --- sky: heaped clouds with lit edges and shaded undersides
ins('HXS',"""if(uHx.x>0.5&&uRays<0.01&&d.y>0.008){ /* heaped clouds with a flat base, lit sides and grey undersides: a short walk through a slab of air */
    float th=mix(0.60,0.40,uCloud), ig=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(0.06711056,0.00583715)))); vec3 lum3=vec3(dot(uAmbSky,vec3(0.3,0.59,0.11))), acc=vec3(0.); float T=1.; vec2 wd_=uTime*vec2(0.0021,0.0009), ls=normalize(uSunDir.xz+1e-4)*0.16; float dy=d.y+0.035, t0=1./dy, dt=0.62/(dy*8.);
    vec3 lit=lum3*1.15+uSunCol*(0.66+0.9*pow(max(sd,0.),10.))*mix(1.,0.45,uCloud), drk=mix(uAmbSky,lum3,0.7)*mix(0.92,0.66,uCloud)+uSunCol*0.03;
    for(int i=0;i<8;i++){ float f=(float(i)+ig)/8.; vec2 q=d.xz*(t0+dt*8.*f)*0.155+wd_; float b=texture(uNoise,q*0.29).r*0.56+texture(uNoise,q*0.83+0.31).g*0.27; if(b+0.17<th) continue; float e=texture(uNoise,q*2.9+f*0.11).b*0.11+texture(uNoise,q*8.3+f*0.3).r*0.06, dn=b+e-th-0.30*f*f-0.03*(1.-smoothstep(0.,0.08,f)); if(dn<=0.) continue; float a=1.-exp(-dn*38.); float o1=texture(uNoise,(q+ls)*0.29).r*0.56+texture(uNoise,(q+ls)*0.83+0.31).g*0.27+0.085-th; float li=exp(-max(o1,0.)*5.5-dn*3.)*(0.42+0.58*f); acc+=T*a*mix(drk,lit,li); T*=1.-a; if(T<0.03) break; }
    float hz=smoothstep(0.01,0.16,d.y); vec2 pc=d.xz/(d.y+0.35); float ci=smoothstep(0.5,0.8,texture(uNoise,pc*0.23+0.63+wd_*0.3+0.05*texture(uNoise,pc*0.61).rb).g*0.62+texture(uNoise,pc*0.77+0.2).r*0.26+texture(uNoise,pc*2.6).b*0.12)*0.30*(1.-uCloud)*hz; c=mix(c,lum3*1.2+uSunCol*0.5,ci); vec3 cl=acc+c*T; c=mix(c,mix(cl,c,0.35*(1.-smoothstep(0.02,0.25,d.y))),hz); } else ""","if(d.y>0.){ vec2 p=d.xz/(d.y+0.09)*0.22+uTime*vec2(0.0016,0.0007);")
ins('HXB',"if(uHx.x>0.5){ float s1=texture(uNoise,vec2(p.x*21.,(p.y-t*2.4)*0.42)).r, s2=texture(uNoise,vec2(p.x*37.+0.4,(p.y-t*3.1)*0.9)).g, s3=texture(uNoise,vec2(p.x*2.6,(p.y-t*1.5)*0.09)).b; float str=s1*0.55+s2*0.45; foam=mix(foam,smoothstep(0.36,0.72,foam*0.35+str*0.55+s3*0.35),clamp(max(veil,k*0.8),0.,1.)); foam*=mix(1.,0.72+0.4*s2,nearK); } ","foam=clamp(foam,0.,1.)*(1.-uIce);")
# --- the fells: turf, rock and scree close to
ins('HXL',"""if(uHx.x>0.5&&dist<170.){ float k1=1.-smoothstep(25.,170.,dist), kn=1.-smoothstep(5.,60.,dist), rk_=clamp(max(rockK,scrK),0.,1.); vec2 p=vW.xz, pr=sl>0.42?vec2(vW.x+vW.z,vW.y):vW.xz; float w=smoothstep(0.43,0.57,n3*0.6+n2*0.4); vec4 a=vec4(0.), b=a, r=vec4(0.164,0.164,0.164,0.5); if(w<1.) a=hxT(0,p); if(w>0.) b=hxT(1,p); if(rk_>0.01) r=hxT(6,pr); vec4 g=mix(a,b,w); vec3 dg=g.rgb/mix(0.1485,0.158,w), dr=r.rgb/0.164; dr=mix(vec3(dot(dr,vec3(0.3,0.59,0.11))),dr,0.4); if(wd>0.05){ vec4 l=hxT(4,p); dg=mix(dg,l.rgb/0.139,wd*0.8); g.a=mix(g.a,l.a,wd); }
    al*=mix(vec3(1.),mix(mix(vec3(dot(dg,vec3(0.3,0.59,0.11))),dg,0.45),dr,rk_),k1); float h=mix(g.a*0.05,r.a*0.10,rk_); N=hxN(N,h*kn,vW); ao*=mix(1.,0.66+0.5*mix(g.a,r.a,rk_),kn); }
  ""","  // wet ground shine and snow\n")
open(f,'w',encoding='utf-8').write(s); print('hx applied to',f,len(s))
