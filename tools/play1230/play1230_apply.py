#!/usr/bin/env python3
"""Beau's play-through of 2026-12-30: steady scenery, Arthur inside the railings, road bridges, lesson pacing, boat names, Esc panel.
   python3 play1230_apply.py index.html   (still.js, play1230.js beside it). After hx_apply.py, before pie_apply.py; safe to run twice."""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read()
def rd(n): return open(os.path.join(here,n),encoding='utf-8').read().strip('\n')
def ins(tag,text,anchor,after=False):
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
def rep(old,new,n=1):
    global s
    if new in s and s.count(new)>=n: return
    assert s.count(old)==n,(s.count(old),old[:90]); s=s.replace(old,new)
# --- lessons at the event they talk about
rep("LSN.d16=d; LSN.x16=S.x; LSN.w16=wk;","LSN.d16=d; LSN.x16=S.x; LSN.w16=wk; try{ if(!st.p16&&!S.moored&&S.speed>0.3&&canWind()) st.p16=1; }catch(e){}") # turning round: at a place where she can turn, or when she has just been turned
rep("if(LSN.mw17!=null&&mw>LSN.mw17+1&&!st.p17) st.p17=1; LSN.mw17=mw;","if(LSN.mw17!=null&&mw>LSN.mw17+1&&!st.p17) st.p17=1; LSN.mw17=mw; if(!st.p17&&!S.moored&&S.speed>1.2&&MOORED.some(b=>{ const q=wd(b.x-S.x)*(S.dir||1); return q>35&&q<120; })) st.p17=1;") # "Moored boats ahead, Figaro"
rep("(near||(st.c22||0)>=5)","(near||(st.c22||0)>=9)") # sharing a lock: with another boat about
rep("(S.cabin<14||dn>=6)","(S.cabin<14||S.cabin-outsideTemp()>7)") # streaming windows: warm inside, cold out
rep("const icy=S.T<S.iceUntil||(seasonIdx()===3&&outsideTemp()<1);","const icy=S.T<S.iceUntil;") # "The canal's gone white": only when it has
rep("if(LSN.h31!=null&&h<LSN.h31-0.9&&!st.p31) st.p31=1;","if(LSN.h31!=null&&h<LSN.h31-0.9&&!st.p31&&lockDist(S.x)>40) st.p31=1;") # aground: on the bank, not against a lock wall
# --- A: patterns belong to the ground
ins('PSJS','\n'+rd('still.js')+'\n',"function prog(vs,fs){ const p=gl.createProgram();")
rep("P_world=prog(VS_WORLD,COMMON+FS_WORLD)","P_world=prog(VS_WORLD,anc('w',COMMON+FS_WORLD))")
rep("P_water=prog(VS_WATER,COMMON+FS_WATER)","P_water=prog(VS_WATER,anc('water',COMMON+FS_WATER))")
rep("P_tree=prog(VS_TREE,COMMON+FS_TREE); P_treeD=prog(VS_TREE,FS_TREE_D); P_grass=prog(VS_GRASS,COMMON+FS_GRASS);","P_tree=prog(anc('treev',VS_TREE),anc('tree',COMMON+FS_TREE)); P_treeD=prog(anc('treev',VS_TREE),FS_TREE_D); P_grass=prog(anc('grassv',VS_GRASS),anc('grass',COMMON+FS_GRASS));")
rep("P_tm=prog(VS_TM,COMMON+FS_TM)","P_tm=prog(VS_TM,anc('town',COMMON+FS_TM))")
rep("vec2 q=(w.xz-uSunDir.xz/max(uSunDir.y,0.2)*700.)/2900.","vec2 q=(w.xz+uWrl.zw-uSunDir.xz/max(uSunDir.y,0.2)*700.)/2900.")
ins('PSU',' uniform vec4 uWrl;',"uniform vec4 uFx; uniform mat4 uLVP; uniform sampler2DShadow uShadow;")
ins('PSSET','grdSet(u);',"  gl.uniform1f(u.uHead,E.head); gl.uniform3fv(u.uHeadPos,E.headPos);")
ins('PSSD',' grdSet(P.u);',"if(depthOnly){ gl.useProgram(P.p); gl.uniformMatrix4fv(P.u.uVP,false,vp);",True)
ins('PSST',' grdStep();',"upl=SB?0:(m=>m>77&&m<98)(MI(S.x)); buildCentre(); TC={};",True)
# shadows keep to the same dots on the ground as the boat goes along
ins('PSSH'," { const tx_=2*R0/2048, ox=xx*GRD.x+xz*GRD.z, oy=yx*GRD.x+yz*GRD.z; sx_=Math.round((xx*cx+xz*cz+ox)/tx_)*tx_-ox; sy_=Math.round((yx*cx+yy*cy+yz*cz+oy)/tx_)*tx_-oy; }","    E.lvp=new Float32Array([xx/R0,yx/R0,-L[0]/Dp,0, 0,yy/R0,-L[1]/Dp,0,")
rep("    const cx=tp[0], cy=tp[1], cz=tp[2];\n/*<PSSH>*/","    const cx=tp[0], cy=tp[1], cz=tp[2]; let sx_, sy_;\n/*<PSSH>*/")
rep("-(xx*cx+xz*cz)/R0,-(yx*cx+yy*cy+yz*cz)/R0,(L[0]*cx+L[1]*cy+L[2]*cz)/Dp,1]); }\n  { let tk=0;","-sx_/R0,-sy_/R0,(L[0]*cx+L[1]*cy+L[2]*cz)/Dp,1]); }\n  { let tk=0;")
# grass thins out with distance blade by blade, in place of a jump at 45 m
rep("const stepL=dg>45?sp0*1.6:sp0, fc=","const stepL=sp0, thin_=1-0.58*sstep(36,60,dg), fc=")
rep("for(let k=0;k<(dg>45?2:3);k++){ const hh=h2(j*7+k,Math.round(l*10)*m+500), ss=sm+VD*(k/(dg>45?2:3)*2-1+hh*0.6),","for(let k=0;k<3;k++){ const gk_=clamp((thin_-h2(j*13+k,Math.round(l*10)*m+911))*7+1,0,1); if(gk_<=0) continue; const hh=h2(j*7+k,Math.round(l*10)*m+500), ss=sm+VD*(k/3*2-1+hh*0.6),")
rep("if(fl) addGrass(x,y,z,hh*3.14,0.7,(0.42+hh*0.3)*fade,","if(fl) addGrass(x,y,z,hh*3.14,0.7,(0.42+hh*0.3)*fade*gk_,")
rep("(tall?0.75:0.34+hh*0.3)*fade*(season===3?0.7:1),tall?6:5","(tall?0.75:0.34+hh*0.3)*fade*gk_*(season===3?0.7:1),tall?6:5")
# --- B: Arthur and Figaro stand inside the stern railings
rep("personGL(F,-3.85,0.26,0.62,HELM,{still:1,face:1,pose:AP,hold:AP&&AP.hold}); } else {","personGL(F,-3.60,0.26,0.62,HELM,{still:1,face:1,pose:AP,hold:AP&&AP.hold}); } else {")
rep("personGL(F,-3.88,-0.28,0.62,HELM,","personGL(F,-3.62,-0.28,0.62,HELM,")
rep("personGL(F,-3.85,0.26+sh,0.62+(window.__OLDFIG?FIGBOX:0),DRIVER,","personGL(F,-3.68,0.26+sh,0.62+(window.__OLDFIG?FIGBOX:0),DRIVER,")
# --- C: road and motorway bridges in dressed stone
ins('PSBR','\n'+rd('bridge1230.js')+'\n',"function bridgeGL(b,d){ const K=b.k, T=BT[K], x=b.x,")
ins('PSBC'," if(b.k==='motor'&&!window.__OLDBR) return roadBridgeGL(b,d); ","function bridgeGL(b,d){",True)
# --- D, E, F
ins('PSPJ','\n'+rd('play1230.js')+'\n',"// idle background behind the title\nS=newState();")
ins('PSKEY',"for(const n_ of ['keydown','keyup','keypress']) addEventListener(n_,e=>{ if(window.__escKey) window.__escKey(e); },true); /* ESCK */\n","const BOAT_NAMES=['Kestrel',")
rep("const SLOTS=5, slotKey=","const SLOTS=10, slotKey=")
rep("name:BOAT_NAMES[Math.floor(R_()*BOAT_NAMES.length)],crew:mkPerson(R_)","name:(R_(),bnNew()),crew:mkPerson(R_)")
rep("  if(S && !document.getElementById('modal').classList.contains('open') && !MEMPLAY){","  if(S && !document.getElementById('modal').classList.contains('open') && !MEMPLAY && !escShown()){")
rep("h+=`<div class=\"sl\">Slot ${i}: ${mt?`${mt.name}, day","h+=`<div class=\"sl\">${mt&&mt.label?'<b>'+escE(mt.label)+'</b>, ':'Slot '+i+': '}${mt?`${mt.name}, day")
rep("Empty. Save from the Life panel (Y), Settings tab, while playing.","Empty. Press Esc while playing to save.")
open(f,'w',encoding='utf-8').write(s); print('play1230 ok',len(s))
