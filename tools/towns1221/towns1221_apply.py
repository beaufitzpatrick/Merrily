#!/usr/bin/env python3
# Town leftovers of 2026-12-21: new street maps (TM_WALK) for model towns whose meshes were edited
# (Skipton gatehouse turned to face the High Street, ...). Apply after remember, people, wild, fix1218, lessons.
# Usage: python3 towns1221_apply.py index.html   (needs towns1221_walk.json beside it; art/town-*.png published with the page)
import sys, os, json
here=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
NEW=json.load(open(os.path.join(here,'towns1221_walk.json')))
i=s.index('TM_WALK=')+8; d,e=json.JSONDecoder().raw_decode(s[i:])

d.update(NEW); s=s[:i]+json.dumps(d,separators=(',',':'))+s[i+e:]
# market stalls: life-size produce. The goods were 14 big five-sided lumps (26 cm) that read as giant gems; now three shallow wooden
# trays on the cloth, each heaped with eighteen fruit or loaves about 9 cm across in its own colour, slightly varied
A="if(near) for(let q=0;q<14;q++){ const a=-1.1+(q%7)*0.36, b=-0.5+Math.floor(q/7)*0.38; ball(F,a,b,0.92,0.13,0.11,0.07,11,HL(G_[2][(q+k)%5]),5); }"
B="if(near) for(let t=0;t<3;t++){ const ta=-0.82+t*0.82, cT=HL(G_[2][(t*2+k)%5]); box2(F,ta-0.36,ta+0.36,-0.55,0.05,0.85,0.93,5,tm); for(let q=0;q<18;q++){ const a=ta-0.28+(q%6)*0.112+(Math.floor(q/6)%2)*0.05, b=-0.46+Math.floor(q/6)*0.18, h=hash(k*31+t*7+q), r=0.046+h*0.012; ball(F,a,b,0.93+r*0.8+((q%6)>1&&(q%6)<4?0.035:0),r,r*(0.9+h*0.2),r*0.85,11,[cT[0]*(0.88+h*0.2),cT[1]*(0.88+h*0.2),cT[2]*(0.88+h*0.2)],6); } }"
if A in s: s=s.replace(A,B)
elif B not in s: print('note: no market stalls in this file (people patch not applied), stall goods left alone' if 'function tlStall' not in s else 'WARNING: stall goods line not found')
# Beau 2026-12-21 "there's a character that looks very similar to arthur. get rid of him": while the people picture (art/people.webp) had not
# loaded yet, or for a figure without a picture, townsfolk fell back to Arthur's own body recoloured (cap, scarf, waistcoat). They now always
# take one of the pictures, and until the picture is ready they are drawn as the plain built-in figure in their own colours, never as Arthur
A2="if(w.pp==null||window.__OLDPPL) return pplMesh0(F0,a,b,c,w,o); ppTexLoad(); const M=ppMesh(w.pp); if(!M) return pplMesh0(F0,a,b,c,w,o);"
B2="if(window.__OLDPPL) return pplMesh0(F0,a,b,c,w,o); if(w.pp==null) ppDress(w); ppTexLoad(); const M=ppMesh(w.pp); if(!M) return false;"
if A2 in s: s=s.replace(A2,B2)
elif B2 not in s: print('note: no picture people in this file (people patch not applied)' if 'function ppDress' not in s else 'WARNING: pplMesh fallback line not found')
# Beau 2026-12-21 "yes fix please": (1) the picture people are shaped on Arthur's body and kept the outline of his flat cap, beard and scarf knot.
# Above the shoulders the body is now reshaped front to back as well: each height band of Arthur's head is fitted to a plain round head and neck,
# and from the brow up every point is laid on the round of the head, so the cap brim and beard are pressed into an ordinary head and the person's own picture gives the hair. (2) Only 16 people a frame get their
# picture, in draw order, so the nearest could come out plain while far ones were detailed: people within 22 m now have first call on the 16.
for A_,B_ in [
 ("if(x<0) mL[b]=Math.max(mL[b],-x); else mR[b]=Math.max(mR[b],x); } for(let b=0;b<PPL_NB;b++){ mL[b]=Math.max(mL[b],0.03); mR[b]=Math.max(mR[b],0.03); } return L.ppB={mL,mR}; }",
  "if(x<0) mL[b]=Math.max(mL[b],-x); else mR[b]=Math.max(mR[b],x); const d_=bw[i*3], z_=p[i*3+2]/32000; if(d_<2||d_>5){ if(!zs_[b]){ zs_[b]=1; zF[b]=z_; zB[b]=z_; } else { if(z_>zF[b]) zF[b]=z_; if(z_<zB[b]) zB[b]=z_; } } } for(let b=0;b<PPL_NB;b++){ mL[b]=Math.max(mL[b],0.03); mR[b]=Math.max(mR[b],0.03); } return L.ppB={mL,mR,zF,zB}; }"),
 ("mL=new Float32Array(PPL_NB), mR=new Float32Array(PPL_NB); for(let i=0;i<nv;i++){ if(bw[i*3]===12) continue;",
  "mL=new Float32Array(PPL_NB), mR=new Float32Array(PPL_NB), zF=new Float32Array(PPL_NB), zB=new Float32Array(PPL_NB), zs_=new Uint8Array(PPL_NB); for(let i=0;i<nv;i++){ if(bw[i*3]===12) continue;"),
 ("return (x,y,z)=>{ const s=x<0?at(SL,y):at(SR,y), sz=Math.max(0.82,Math.min(1.2,Math.sqrt((at(SL,y)+at(SR,y))/2))); return [x*s,y,z*sz]; }; }",
  "return (x,y,z)=>{ const s=x<0?at(SL,y):at(SR,y), sz=Math.max(0.82,Math.min(1.2,Math.sqrt((at(SL,y)+at(SR,y))/2))); let z2=z*sz; if(y>0.6&&B.zF&&!window.__PPCAP){ const t=Math.min(1,(y-0.6)/0.07), zb=at(B.zB,y), zf=at(B.zF,y), e=(y-0.815)/0.142, hh=Math.max(y<0.74?0.066:0,e*e<1?0.108*Math.sqrt(1-e*e):0)+0.004, u=zf-zb>0.02?Math.max(-0.08,Math.min(1.08,(z-zb)/(zf-zb))):0.5, zt=0.004-hh+u*2*hh; z2+=(zt-z2)*t*t*(3-2*t); if(y>0.78){ /* from the brow up every point is laid on the round of the head, so no brim is left */ const t2=Math.min(1,(y-0.78)/0.06), ax=Math.max(0.02,s*(x<0?at(B.mL,y):at(B.mR,y))), r=Math.min(1,Math.abs(x*s)/ax), zs=hh*Math.sqrt(1-r*r); z2+=(0.004+(z>=(zf+zb)/2?zs:-zs)-z2)*t2*t2*(3-2*t2); } } return [x*s,y,z2]; }; }"),
 ("if(d>60) return false; if(PPLF2.t!==animT){ PPLF2.t=animT; PPLF2.n=0; } if(PPLF2.n>=(window.__PPLN||16)) return false;",
  "if(d>60) return false; if(PPLF2.t!==animT){ PPLF2.t=animT; PPLF2.n=0; PPLF2.np=PPLF2.nr||0; PPLF2.nr=0; PPLF2.f=0; } const cap_=(window.__PPLN||16), nr_=d<22; if(nr_) PPLF2.nr++; if(PPLF2.n>=cap_||(!nr_&&PPLF2.f>=cap_-Math.min(cap_,PPLF2.np||0))) return false;"),
 ("cane:false,ppM:M})); if(ok) PPLF2.n++; return ok; }",
  "cane:false,ppM:M})); if(ok){ PPLF2.n++; if(!nr_) PPLF2.f++; } return ok; }")]:
    if A_ in s: s=s.replace(A_,B_)
    elif B_ not in s: print('note: no picture people in this file (people patch not applied)' if 'function ppDress' not in s else 'WARNING: picture people line not found: '+A_[:60])
# Beau 2026-12-21 "Clear the small faults I listed", the hand lump: two sets of triangles on a picture person still wore Arthur's own
# dark brown instead of the person's picture: the patch on the hip where his cane fist was fused (pressed flat, then painted in his trouser colour)
# and the cloth that closes the gap between his arms and body. Both now take the person's front or back picture like the rest of the body.
for A_,B_ in [
 ("let to=g; if(g===0||(g>=3&&g<=8)){", "let to=g; if(g===0||g>=3){"),
 ("lm_=lmp_&&rest&&(lmp_[t[ti*3]]", "lm_=lmp_&&rest&&Mh.pp==null&&(lmp_[t[ti*3]]")]:
    if A_ in s: s=s.replace(A_,B_)
    elif B_ not in s: print('note: no picture people in this file (people patch not applied)' if 'function ppDress' not in s else 'WARNING: hand lump line not found: '+A_[:60])
# and the head: the body kept Arthur's own surface facings, so the light still picked out his cap brim, beard and scarf as ridges on a head that
# is now round. From the chin up the facings are turned to those of the plain round head, so the light falls smoothly and the person's own picture gives the face.
for A_,B_ in [
 ("ca:{p:cap,ps:cps,n:ca.n,lump:ca.lump},armCut:L0.armCut}; }",
  "ca:{p:cap,ps:cps,n:window.__PPCAP?ca.n:(()=>{ const n=ca.n.slice(); for(let i=0;i<nv;i++){ const y=cap[i*3+1]/32000; if(y<=0.7||L0.bw[i*3]===12) continue; const t0=Math.min(1,(y-0.7)/0.09), t=t0*t0*(3-2*t0), ex=cap[i*3]/32000/0.0081, ey=(y-0.815)/0.0202, ez=(cap[i*3+2]/32000-0.004)/0.0117, el=Math.hypot(ex,ey,ez)||1, ax=n[i*3]/127*(1-t)+ex/el*t, ay=n[i*3+1]/127*(1-t)+ey/el*t, az=n[i*3+2]/127*(1-t)+ez/el*t, al=Math.hypot(ax,ay,az)||1; n[i*3]=Math.round(ax/al*127); n[i*3+1]=Math.round(ay/al*127); n[i*3+2]=Math.round(az/al*127); } return n; })(),lump:ca.lump},armCut:L0.armCut}; }")]:
    if A_ in s: s=s.replace(A_,B_)
    elif B_ not in s: print('note: no picture people in this file (people patch not applied)' if 'function ppDress' not in s else 'WARNING: head facing line not found')
# townspeople kept out of the canal-side hedge: where a town's own ground reaches across the line of the towpath hedge (Burnley, for one),
# people could be set down in the hedge or stroll through it. The squares of each town's street map that lie in the hedge are found once and
# nobody is placed on them or walks onto them.
for A_,B_ in [
 ("function tlInit(T,G){ const st={cells:[],plaza:[],P:[],day:-1,mk:null}, w=G.w, h=G.h; for(let y=2;y<h-2;y++) for(let x=2;x<w-2;x++){ if(!tlOk(G,x,y)||G.b0+y*G.cs<7) continue;",
  "function tlHedge(T,G){ const w=G.w, h=G.h, M=new Uint8Array(w*h); try{ for(let y=0;y<h;y++){ if(G.b0+y*G.cs>40) break; for(let x=0;x<w;x++){ if(!tlOk(G,x,y)) continue; const p=tmInv(T,G.a0+(x+0.5)*G.cs,G.b0+(y+0.5)*G.cs), s=p[0], al=Math.abs(p[1]), hw=canalHalf(s); if(al<hw+4.6||al>hw+7.8) continue; if(lockAt(s)>=0||vilAt(s)||lockDist(s)<40||Math.abs(bridgeDist(s))<12||tunAt(s,30)||(LT&&(ltAqAt(s,6)||ltZone(MI(s))===1))) continue; M[y*w+x]=1; } } }catch(e){} return M; }\n"
  "function tlInit(T,G){ const st={cells:[],plaza:[],P:[],day:-1,mk:null,hg:tlHedge(T,G)}, w=G.w, h=G.h; for(let y=2;y<h-2;y++) for(let x=2;x<w-2;x++){ if(!tlOk(G,x,y)||G.b0+y*G.cs<7||st.hg[y*w+x]) continue;"),
 ("okAt=(a,q)=>{ const c=at(a,q); return tlOk(G,c[0],c[1]); };",
  "okAt=(a,q)=>{ const c=at(a,q); return tlOk(G,c[0],c[1])&&!(st.hg&&st.hg[c[1]*G.w+c[0]]); };")]:
    if A_ in s: s=s.replace(A_,B_)
    elif B_ not in s: print('note: no town life in this file (people patch not applied)' if 'function tlInit' not in s else 'WARNING: hedge line not found: '+A_[:60])
# Beau 2026-12-21 "Put shadows under people's feet": the shadow map needs a wide margin (about 0.7 m along the light, plus the receiver's own lift),
# so the lowest part of a standing figure cast nothing and every shadow began well away from the feet: people looked as if they hovered.
# The eight figures nearest the camera now also cast a soft shadow worked out directly from an upright shape at their feet (legs and hips),
# which joins the feet to the shadow the map gives for the rest of the body. It never darkens the figure itself or ground already in shadow.
for A_,B_ in [
 ("uniform vec4 uLamp[8]; uniform int uLampN;", "uniform vec4 uLamp[8]; uniform int uLampN; uniform vec4 uFig[8]; uniform int uFigN;"),
 ("float shadow(vec3 w,vec3 n){ return shadow0(w,n)*cloudSh(w); }",
  "float figSh(vec3 w,vec3 n){ float s=1.; float Ly=uSunDir.y; if(Ly<0.1) return 1.; for(int i=0;i<8;i++){ if(i>=uFigN) break; vec3 w0=w-uFig[i].xyz; float h=uFig[i].w, hd=dot(w0.xz,w0.xz); if(hd>20.25||w0.y>h+0.3||w0.y<-1.5) continue; if(hd<0.1&&(w0.y>0.45||n.y<0.7*length(n))) continue; float d=dot(uSunDir,w0), sg=clamp((w0.y-Ly*d)/(h*(1.-Ly*Ly)+1e-4),0.,1.), t=sg*Ly*h-d; if(t<0.02) continue; vec3 q=w0+t*uSunDir-vec3(0.,sg*h,0.); s=min(s,smoothstep(0.13,0.24+0.07*t,length(q))); } return s; }\n"
  "float shadow(vec3 w,vec3 n){ return min(shadow0(w,n),figSh(w,n))*cloudSh(w); }"),
 ("gl.uniform4fv(u.uLamp,E.lamps); gl.uniform1i(u.uLampN,E.lampN);",
  "gl.uniform4fv(u.uLamp,E.lamps); gl.uniform1i(u.uLampN,E.lampN); if(u.uFigN){ if(R_.figSrc!==R_.figList||!R_.figA){ R_.figSrc=R_.figList; const fl=(R_.figList||[]).map(q=>[q[0],q[1],q[2],q[3],Math.hypot(q[0]-CX.x,q[2]-CX.z)]).sort((a,b)=>a[4]-b[4]), out=[]; for(const q of fl){ if(out.length>=8) break; if(out.some(p=>Math.hypot(p[0]-q[0],p[2]-q[2])<0.35&&Math.abs(p[1]-q[1])<0.8)) continue; out.push(q); } const A=R_.figA||(R_.figA=new Float32Array(32)); out.forEach((q,i)=>{ A[i*4]=q[0]; A[i*4+1]=q[1]; A[i*4+2]=q[2]; A[i*4+3]=q[3]; }); R_.figN=window.__NOFIGSH?0:out.length; } gl.uniform4fv(u.uFig,R_.figA); gl.uniform1i(u.uFigN,R_.figN); }"),
 ("R_.lampList=[]; E.bf=", "R_.lampList=[]; R_.figList=[]; E.bf="),
 ("function personGL(F0,a,b,c,w,o){  o=o||{};", "function personGL(F0,a,b,c,w,o){  o=o||{}; if(R_.figList&&!o.sit&&!o.floor&&!o.kneel&&!o.ride&&!o.lie){ const O_=F0(a,b,c); R_.figList.push([O_[0],O_[1],O_[2],1.1*(w.h||1)]); }"),
 ("function meshDraw(Mh,F,o){ if(!Mh) return false;", "function meshDraw(Mh,F,o){ if(!Mh) return false; if(R_.figList&&!o.org&&o.only==null&&!o.dry&&!o.sit&&!o.kneel){ const O_=F(0,0,0); R_.figList.push([O_[0],O_[1],O_[2],1.18*(o.s||1)/(Mh.k||1)]); }")]:
    if A_ in s and B_ not in s: s=s.replace(A_,B_)
    elif B_ not in s: print('WARNING: foot shadow line not found: '+A_[:60])
# Arthur standing high beside a town's paving (seen at Liverpool once the shadows were under his feet): the lawn is drawn as wide flat strips
# between a few lines running along the canal (14, 22, 34, 50, 75, 110 m out and so on), and under a town model the land is sunk out of the way,
# so just outside a town's edge the drawn lawn slopes down towards the sunk part while the walker stood at the height the land would have had
# with no town there: up to half a metre in the air. The walker now stands on the lawn as it is drawn.
for A_,B_ in [
 ("function groundH(s,l){ return groundLevelAt(s)-0.3+undul(s,l,upl); }",
  "function groundH(s,l){ return groundLevelAt(s)-0.3+undul(s,l,upl); } function groundHD(s,l){ const a=Math.abs(l), sg=l<0?-1:1, at=S_=>{ const hw=canalHalf(S_), hb=groundLevelAt(S_)-0.3; if(a<=hw+6.4) return null; let l0=hw+6.4, h0=hb; for(let j=0;j<10;j++){ const l1=farL(S_,sg,hw)[j], h1=hb+undul(S_,sg*l1,upl); if(a<=l1) return h0+(h1-h0)*(a-l0)/Math.max(1e-6,l1-l0); l0=l1; h0=h1; } return null; }; try{ if(tunAt(s)||aqF(s)>0) return groundH(s,l); const sa=Math.floor(s/STEP)*STEP, A=at(sa), B=at(sa+STEP); return A==null||B==null||!isFinite(A+B)?groundH(s,l):A+(B-A)*(s-sa)/STEP; }catch(e){ return groundH(s,l); } } R_.groundHD=groundHD;"),
 ("const g_=GLR.groundH?GLR.groundH(x,l):tg; return g_>tg&&g_<tg+1.6?g_:tg; } return GLR.groundH?GLR.groundH(x,l):groundLevelAt(x)-0.3; }",
  "const g_=GLR.groundH?(window.__NOGHD?GLR.groundH:GLR.groundHD||GLR.groundH)(x,l):tg; return g_>tg&&g_<tg+1.6?g_:tg; } return GLR.groundH?(window.__NOGHD?GLR.groundH:GLR.groundHD||GLR.groundH)(x,l):groundLevelAt(x)-0.3; }")]:
    if A_ in s and B_ not in s: s=s.replace(A_,B_)
    elif B_ not in s: print('WARNING: walker height line not found: '+A_[:60])
# Beau 2026-12-21, card "Level the lawn at town edges". Under a town model the land is sunk out of the way, and it was sunk right up to the
# model's edge, so the lawn lay 0.3 to 1.2 m below the paving all round each town and Arthur stepped down off it. Now the land is brought up to
# 10 cm under the paving at the model's edge (inside it sinks away within 2.6 m, outside it eases back to the natural lie within 4.5 m), and the
# terrain's own lines along the canal are moved so that two of them run along each town's far edge and one along its canal edge.
# window.__NOEDGE (set before the page loads) gives the old land back.
EDGE_JS=("function tmEdG(G){ if(G.ed) return G; const P=6, W=G.w+2*P, H=G.h+2*P, ed=new Float32Array(W*H), eh=new Float32Array(W*H), R=6; const M=(x,y)=>(x<0||y<0||x>=G.w||y>=G.h)?33:G.r[y].charCodeAt(x); "
 "for(let Y=0;Y<H;Y++) for(let X=0;X<W;X++){ const x=X-P, y=Y-P, ins=M(x,y)!==33; let bd=99, bh=1e9, hd=99; for(let v=-R;v<=R;v++) for(let u=-R;u<=R;u++){ const c2=M(x+u,y+v), d2=u*u+v*v; if((c2!==33)!==ins&&d2<bd) bd=d2; if(c2!==33&&c2!==126&&d2<hd){ hd=d2; bh=(c2-35)*0.15-2; } } "
 "const d=Math.min(R,Math.sqrt(bd))-0.5; ed[Y*W+X]=ins?-d:d; eh[Y*W+X]=bh>1e8?0:bh; } G.ed=ed; G.eh=eh; G.eP=P; G.eW=W; G.eH=H; return G; }\n"
 "function tmEdge(s,l){ /* how far a spot is from the edge of a town model's ground (metres, minus inside) and the height of the model's ground there above the bank */ if(l>-9&&l<9) return null; const W=tmW(); for(let i=0;i<W.length;i++){ const T=W[i]; if(Math.abs(s-T.s)>260) continue; const G=TM_WALK[T.mesh]; if(!G) continue; let a=(s-T.s)*T.side/T.k, q=(l*T.side-T.l)/T.k; const fr=tmFr(T); if(fr){ const p=tmSP(T,s,l); a=((p[0]-fr[0])*fr[2]+(p[1]-fr[1])*fr[3])/T.k; q=((p[0]-fr[0])*fr[4]+(p[1]-fr[1])*fr[5])/T.k; } "
 "const dk=T.dock; if(dk&&a>dk[0]-4&&a<dk[1]+4&&q>dk[2]-4&&q<dk[3]+4) return null; if(!G.ed) tmEdG(G); const fx=(a-G.a0)/G.cs-0.5+G.eP, fy=(q-G.b0)/G.cs-0.5+G.eP; if(fx<0||fy<0||fx>=G.eW-1||fy>=G.eH-1) continue; "
 "const x0=Math.floor(fx), y0=Math.floor(fy), u=fx-x0, v=fy-y0, i0=y0*G.eW+x0, w=G.eW, E=G.ed, Hh=G.eh; const d=((E[i0]*(1-u)+E[i0+1]*u)*(1-v)+(E[i0+w]*(1-u)+E[i0+w+1]*u)*v)*G.cs*T.k; if(d>4.6) continue; return [d,T.dh+((Hh[i0]*(1-u)+Hh[i0+1]*u)*(1-v)+(Hh[i0+w]*(1-u)+Hh[i0+w+1]*u)*v)*T.k,T]; } return null; }\n"
 "function farL(s,sd,hw){ /* how far out the land's ten far lines run at this spot: the usual distances, moved where a town model's edge lies */ const F=[14,22,34,50,75,110,160,230,320,420], L=new Array(10); for(let j=0;j<10;j++) L[j]=Math.max(F[j],hw+8.4+j*1.5); if(SK||SB||window.__NOEDGE) return L; let Tn=null; for(const T of tmW()) if(T.side===sd&&Math.abs(s-T.s)<Math.max(Math.abs(T.a0),Math.abs(T.a1))*T.k+40){ Tn=T; break; } if(!Tn) return L; "
 "const C=farL.c||(farL.c=new Map()), key=Math.round(s*4)*2+(sd>0?1:0); const hit=C.get(key); if(hit) return hit; if(C.size>40000) C.clear(); let N=L; "
 "const ins=l=>{ const e=tmEdge(s,sd*l); return !!e&&e[0]<0; }, far=Tn.l+(Tn.dep+25)*Tn.k; let lo=0, hi=0; for(let l=9.5;l<far;l+=1) if(ins(l)){ if(!lo) lo=l; hi=l; } "
 "if(lo&&hi-lo>8){ let a=lo-1, b=lo; for(let i=0;i<5;i++){ const m=(a+b)/2; if(ins(m)) b=m; else a=m; } lo=b; a=hi; b=hi+1; for(let i=0;i<5;i++){ const m=(a+b)/2; if(ins(m)) a=m; else b=m; } hi=a; "
 "N=L.slice(); let k0=0; if(lo-0.3>=hw+7.4&&lo-0.3<N[1]-3){ N[0]=lo-0.3; k0=1; } else if(lo+0.25>=hw+6.9&&lo+0.25<N[1]-3){ N[0]=lo+0.25; k0=1; } const pI=hi-2.6, pO=hi+0.3; let j=-1; for(let i=0;i<10;i++) if(N[i]<pI-0.5) j=i; "
 "if(j-1>=k0&&(j+1>9||N[j+1]>pO+1.5)){ N[j-1]=pI; N[j]=pO; } else if(j>=k0&&j+1<=9&&(j+2>9||N[j+2]>pO+1.5)){ N[j]=pI; N[j+1]=pO; } for(let i=1;i<10;i++) if(!(N[i]>N[i-1]+0.2)){ N=L; break; } } C.set(key,N); return N; }\n")
for A_,B_ in [
 ("function tmGround(s,l){ const c=tmCell(s,l);", EDGE_JS+"function tmGround(s,l){ const c=tmCell(s,l);"),
 ("function undul(s,l,up){ const tf=(l>10&&!SB)?townF(s,l)",
  "function tmPin(e,o){ const p=e[1]-0.1, d=e[0]; return d>=0?p+(o-p)*sstep(0.6,4.5,d):p+(o-p)*sstep(0.3,2.6,-d); }\n"
  "function undul(s,l,up){ const o=undulO(s,l,up), a=Math.abs(l); if(a<9||SK||SB||window.__NOEDGE||typeof tmEdge!=='function') return o; const e=tmEdge(s,l); "
  "if(a<22){ const sd=l<0?-1:1, hw=canalHalf(s), f=farL(s,sd,hw)[0]; if(a<f){ /* between the verge and the first far line the land is drawn as one straight slope */ const e1=tmEdge(s,sd*f); if(!e&&!e1) return o; const o1=undulO(s,sd*f,up), v1=e1?tmPin(e1,o1):o1, l0=hw+6.4; return a<=l0?0:v1*(a-l0)/(f-l0); } } return e?tmPin(e,o):o; }\n"
  "function undulO(s,l,up){ const tf=(l>10&&!SB)?townF(s,l)"),
 ("for(let j=0;j<10;j++){ const l=-Math.max(FARL[j],hw+8.4+(9-j)*1.5); put(j,l,", "for(let j=0;j<10;j++){ const l=tun?-Math.max(FARL[j],hw+8.4+(9-j)*1.5):-farL(s,-1,hw)[9-j]; put(j,l,"),
 ("for(let j=0;j<10;j++){ const l=Math.max(FARL[9-j],hw+8.4+j*1.5); put(19+j,l,", "for(let j=0;j<10;j++){ const l=tun?Math.max(FARL[9-j],hw+8.4+j*1.5):farL(s,1,hw)[j]; put(19+j,l,")]:
    if A_ in s and B_ not in s: s=s.replace(A_,B_)
    elif B_ not in s: print('WARNING: town edge lawn line not found: '+A_[:60])
# Beau 2026-12-21 10:18 PM: "the music from the fells is not in the soundtrack anymore". Since the split of 2026-12-04 the canal page
# dropped the 17 Level 3 songs from its soundtrack list, because their files are only on the fells page (the canal page has no room for them).
# His choice on the card: list them on the canal page again, and a tap opens the fells page, whose address ends #soundtrack so that it opens
# straight on its own soundtrack list.
for A_,B_ in [
 ("if(PG==='c'){ for(let i=ST_TRACKS.length-1;i>=0;i--) if(ST_TRACKS[i].f.slice(0,3)==='l3/') ST_TRACKS.splice(i,1); }",
  "if(PG==='c'){ for(const t of ST_TRACKS) if(t.f.slice(0,3)==='l3/') t.x=1; /* listed, but they play on the fells page */ }\n"
  "if(PG==='f'&&location.hash==='#soundtrack'){ /* arriving from the canal page's soundtrack list: open this page's own list once the title menu is up */ const t0_=Date.now(), iv_=setInterval(()=>{ try{ const m=document.getElementById('lmenu'); if(Date.now()-t0_>900000||(typeof L3!=='undefined'&&L3.on)){ clearInterval(iv_); return; } if(m&&m.offsetParent!==null&&m.innerHTML&&landPage==='main'){ clearInterval(iv_); landDraw('st'); const fl=[...document.querySelectorAll('.stt')].find(b=>/The Fells/.test(b.textContent)); if(fl) fl.scrollIntoView({block:'start'}); } }catch(e){} },400); }"),
 ("const n=ST.i+1; if(n<ST_TRACKS.length) stPlay(n); else stStop(true);",
  "let n=ST.i+1; while(n<ST_TRACKS.length&&ST_TRACKS[n].x) n++; if(n<ST_TRACKS.length) stPlay(n); else stStop(true);"),
 ("<div class=\"stlist\">'+ST_TRACKS.map((t,i)=>`<button class=\"stt ",
  "'+(PG==='c'?'<p style=\"margin:0 0 8px;opacity:.85\">The songs of the Fells play on the Fells page: pick one and it opens there.</p>':'')+'<div class=\"stlist\">'+ST_TRACKS.map((t,i)=>t.x?`<a class=\"stt\" href=\"${PG_URL.f}#soundtrack\" target=\"_blank\" rel=\"noopener\" style=\"display:grid;grid-template-columns:22px 1fr;column-gap:8px;align-items:center;margin:0;padding:6px 8px;border:1px solid rgba(233,207,150,.18);border-radius:8px;font-size:15px;text-decoration:none;color:inherit;box-sizing:border-box;text-align:left;opacity:.9\"><span class=\"ico\">\u2197</span><b>${t.n}</b><em style=\"grid-column:2\">${t.w} (opens the Fells page)</em></a>`:`<button class=\"stt "),
 ("if(a==='st'){ stPlay(+g); return; }", "if(a==='st'){ if(ST_TRACKS[+g]&&ST_TRACKS[+g].x) return; stPlay(+g); return; }")]:
    if A_ in s and B_ not in s: s=s.replace(A_,B_)
    elif B_ not in s: print('WARNING: soundtrack line not found: '+A_[:60])
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s),list(NEW))
