# people from Beau's pictures (2026-12-17): python3 apply.py index.html
import sys
import os
f=sys.argv[1]; s=open(f).read(); D=os.path.dirname(os.path.abspath(__file__))+'/'
if 'PPL_D=' in s: print('already'); sys.exit()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(old[:80],n); s=s.replace(old,new)
pp=open(D+'people_pp.js').read().replace('PPLDATA',open(D+'people_data.json').read()).rstrip()
rep("function pplMesh(F0,a,b,c,w,o){",pp+"\nfunction pplMesh0(F0,a,b,c,w,o){")
rep("function arthurMesh(F0,a,b,c,w,o,Mh0){ const Mh=Mh0?MESH[Mh0]:MESH.art;","function arthurMesh(F0,a,b,c,w,o,Mh0){ const Mh=o.ppM||(Mh0?MESH[Mh0]:MESH.art);")
rep("col=o.vid?dressCV(L,o.vid):L.c","col=o.vid&&o.vid<30?dressCV(L,o.vid):L.c")
rep("vec3 rp=vCol, tc; float vid=floor((rp.x+5.)/10.); rp.x-=vid*10.; if(m<62){","vec3 rp=vCol, tc; float vid=floor((rp.x+5.)/10.); rp.x-=vid*10.; if(vid>29.5){ /* one of the people in Beau's pictures: front or back picture laid straight on */ float ci=(vid-30.)*2.+(m==57?1.:0.), cx=mod(ci,11.), cy=floor(ci/11.); tc=texture(uPP,vec2(clamp(186.+(m==57?-rp.x:rp.x)*489.474,3.,369.)/4096.+cx*0.0908203,(cy*1024.+52.+(0.95-rp.y)*489.474)/4096.)).rgb; } else if(m<62){")
rep("if(vid>0.5&&m<62) al=dress(al,tc,rp,vid);","if(vid>0.5&&vid<29.5&&m<62) al=dress(al,tc,rp,vid);")
rep("uniform sampler2D uMB; in vec2 vUV; flat in float vMat;","uniform sampler2D uMB; uniform sampler2D uPP; in vec2 vUV; flat in float vMat;")
rep("if(u.uGO!=null){ const g=E.go; gl.uniform3f(u.uGO,g?g[0]:0,0,g?g[1]:0); }","if(u.uGO!=null){ const g=E.go; gl.uniform3f(u.uGO,g?g[0]:0,0,g?g[1]:0); } if(u.uPP!=null){ if(window.__PPT){ const pa=gl.getParameter(gl.ACTIVE_TEXTURE); gl.activeTexture(gl.TEXTURE15); gl.bindTexture(gl.TEXTURE_2D,window.__PPT); gl.activeTexture(pa); } gl.uniform1i(u.uPP,15); }")
i=s.index('function mkPerson(r){'); j=s.index('return w; }',i)
assert j-i<800
s=s[:j]+"try{ if(window.ppDress) window.ppDress(w,r); }catch(e){} "+s[j:]
# town life: walkers, market, traders (pat/tl.js)
tl=open(D+'people_town.js').read().rstrip()
rep("if(nightOn){ const L=F(0,0,3.33); lamp(L,6.5); fx(L,1.6,1,0.7,0.35,-0.5); } } }","if(nightOn){ const L=F(0,0,3.33); lamp(L,6.5); fx(L,1.6,1,0.7,0.35,-0.5); } } } try{ tlGL(nightOn); }catch(e){ if(!window.__tlE){ window.__tlE=1; console.warn('town life',e); } }")
rep("\nfunction pplMesh0(F0,a,b,c,w,o){","\n"+tl+"\nfunction pplMesh0(F0,a,b,c,w,o){")
# someone on a moored boat waves as Merrily passes
rep("lit:lit&&hash(Math.floor(m.x))<0.7,name:m.name,moor:1,seed:m.seed}); } }","lit:lit&&hash(Math.floor(m.x))<0.7,name:m.name,moor:1,seed:m.seed,deck:own,wave:own&&Math.abs(m.x-S.x)<28&&!S.moored&&Math.abs(S.speed)>0.15?1:0}); } }")
rep("boatGL(m.x,lat,wl,m.col,{dir:1,smoke:m.smoke&&","const own=sl>0.25&&hourF()<20.5&&hash(Math.floor(m.x)*3+7)<0.42?(m.own||(m.own=mkPerson(rng(Math.floor(m.x)*11+5)))):null; boatGL(m.x,lat,wl,m.col,{dir:1,smoke:m.smoke&&")
# lit windows at dusk in the model towns
i=s.index('FS_TM=`'); j=s.index('`;',i); fs=s[i:j]
for a,b in [("FS_TM=`uniform sampler2D uBT;","FS_TM=`uniform sampler2D uBT; uniform float uWin;"),
  ("ac=mix(ac,ac*vec3(0.6,0.63,0.66),uWet*0.4);","vec3 wem=vec3(0.); if(uWin>0.01&&abs(N.y)<0.35){ /* Beau 2026-12-17: lit windows at dusk: the model's dark window glass glows warm in a share of the windows, more as the evening deepens */ vec3 t0=pow(texture(uBT,vUV).rgb,vec3(2.2)); float lu=dot(t0,vec3(0.3,0.59,0.11)), mx=max(t0.r,max(t0.g,t0.b)), mn=min(t0.r,min(t0.g,t0.b)); if(lu<0.028&&(mx-mn)<0.02+mx*0.7){ vec2 wid=floor(vec2(dot(vW.xz,vec2(0.7071,0.7071))*0.45+dot(vW.xz,vec2(-0.7071,0.7071))*0.45,vW.y*0.34)); float hh=tmH(wid); if(hh<uWin) wem=vec3(1.,0.6,0.27)*(0.7+0.6*tmH(wid*1.37+2.))*(1.-smoothstep(0.012,0.028,lu))*2.2; } }\n  ac=mix(ac,ac*vec3(0.6,0.63,0.66),uWet*0.4);"),
  ("c=fog(c,vW); o=vec4(tone(c),1.); }","c+=wem; c=fog(c,vW); o=vec4(tone(c),1.); }")]:
    assert fs.count(a)==1,a; fs=fs.replace(a,b)
s=s[:i]+fs+s[j:]
rep("gl.activeTexture(gl.TEXTURE15); gl.bindTexture(gl.TEXTURE_2D,T.tex); gl.uniform1i(P.u.uBT,15); gl.activeTexture(gl.TEXTURE0); }","gl.activeTexture(gl.TEXTURE15); gl.bindTexture(gl.TEXTURE_2D,T.tex); gl.uniform1i(P.u.uBT,15); gl.activeTexture(gl.TEXTURE0); if(P.u.uWin!=null) gl.uniform1f(P.u.uWin,tlWin()); }")
rep("\nfunction pplMesh0(F0,a,b,c,w,o){","\nfunction tlWin(){ if(window.__WIN!=null) return window.__WIN; const sl=sunlight(), h=hourF(); let f=Math.max(0,Math.min(1,(0.5-sl)/0.4))*0.55; if(h>=23.2||h<5.5) f*=0.25; return f; }\nfunction pplMesh0(F0,a,b,c,w,o){")
rep("const vb=gl.createBuffer(), eb=gl.createBuffer(); T.vao=gl.createVertexArray();","try{ const a16=new Int16Array(buf,4,nV*8), P3=new Int16Array(nV*3); for(let i=0;i<nV;i++){ P3[i*3]=a16[i*8]; P3[i*3+1]=a16[i*8+1]; P3[i*3+2]=a16[i*8+2]; } T.pos=P3; }catch(e_){} const vb=gl.createBuffer(), eb=gl.createBuffer(); T.vao=gl.createVertexArray();")
rep("try{ tlGL(nightOn); }catch(e){ if(!window.__tlE){ window.__tlE=1; console.warn('town life',e); } }","try{ tlGL(nightOn); }catch(e){ if(!window.__tlE){ window.__tlE=1; console.warn('town life',e); } } try{ tlSmoke(); }catch(e){ if(!window.__tsE){ window.__tsE=1; console.warn('chimney smoke',e); } }")
rep("const chimney=(s,h)=>{ box(s,s+0.7,lm-0.38,lm+0.38,Rr-0.6,Rr+h,wm,mc3(wallC,0.9));","const chimney=(s,h)=>{ if(d<240&&TLCH.length<400){ const q_=WP(s+0.35,lm,Rr+h+0.3); q_[3]=(b.seed|0)*7+Math.round(s*3); TLCH.push(q_); } box(s,s+0.7,lm-0.38,lm+0.38,Rr-0.6,Rr+h,wm,mc3(wallC,0.9));")
# the travelling neighbours wear their own pictures: Dot (9), Sol (12), Wren (5, probably), Hattie (11)
for nm,a_,pid in [('dot',"hat:null,old:1,ph:1.7}",8),('sol',"hat:'#33343a',old:1,ph:3.9}",11),('wren',"hat:null,old:0,ph:5.3}",4),('hattie',"hat:null,old:0,ph:2.6}",10)]:
    rep(a_,a_[:-1]+",pp:%d,mesh:1}"%pid)
open(f,'w').write(s); print('ok',len(s))
