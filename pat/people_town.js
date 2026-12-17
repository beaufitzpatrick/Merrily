/* Beau 2026-12-17, "make all these changes" (people living in the towns): townsfolk walking the streets of every model town, a market in the open square
   (the full market on the town's market day, a couple of stalls on other weekdays) with a trader behind each stall and shoppers in front.
   Places come from each model's own street map (TM_WALK), so the stalls never stand in a wall and nobody walks through a house. */
const TLS={}; window.__TLS=TLS;
function tlOk(G,x,y){ if(x<0||y<0||x>=G.w||y>=G.h) return false; const c=G.r[y].charCodeAt(x); return c!==33&&c!==126; }
function tlInit(T,G){ const st={cells:[],plaza:[],P:[],day:-1,mk:null}, w=G.w, h=G.h; for(let y=2;y<h-2;y++) for(let x=2;x<w-2;x++){ if(!tlOk(G,x,y)||G.b0+y*G.cs<7) continue; st.cells.push([x,y]); let n=0; for(let b=-3;b<=3;b++) for(let a=-3;a<=3;a++) if(tlOk(G,x+a,y+b)) n++; if(n===49) st.plaza.push([x,y]); }
  /* the market goes where the open ground is widest: the plaza cell with most open neighbours round it */ let best=null, bn=0; for(const c of st.plaza){ let n=0; for(const d of st.plaza) if(Math.abs(d[0]-c[0])<=9&&Math.abs(d[1]-c[1])<=6) n++; if(n>bn){ bn=n; best=c; } }
  if(best){ /* stalls in a row along the model's length, 4 cells apart, each on open ground */ const row=[]; for(let k=-12;k<=12;k++){ const x=best[0]+k*4, y=best[1]; if(st.plaza.some(c=>c[0]===x&&c[1]===y)) row.push([x,y]); } row.sort((a,b)=>Math.abs(a[0]-best[0])-Math.abs(b[0]-best[0])); st.mk=row.slice(0,6); }
  return st; }
const TL_GOODS=[['#c8402e','#f2ead8',['#e0463a','#f2a030','#6fa040','#f2d632','#a05a3a']],['#2f6a8a','#f2ead8',['#e8d6a8','#c89a58','#a8743a','#f0e0b8','#8a5a2a']],['#3a7a4a','#f2ead8',['#e0463a','#f2d632','#e87aa4','#ffffff','#c77ad8']],['#d8a030','#f2ead8',['#f2e6b8','#e8c860','#d8b048','#c8a040','#f6eccc']],['#7a3a5a','#f2ead8',['#6a8a3a','#4a7a2a','#8aa850','#3e6a2a','#a0b860']],['#2c4a6a','#e8dcc0',['#b88a5a','#8a6a4a','#c8a878','#6a4a3a','#d8b890']]];
function tlFrame(wx,wy,wz,hx,hz){ return (a,b,c)=>[wx+hx*a+hz*b,wy+c,wz+hz*a-hx*b,a,b,c]; }
function tlStall(F,k,near){ const tm=HL('#6b4a2c'), G_=TL_GOODS[k%TL_GOODS.length], c1=HL(G_[0]), c2=HL(G_[1]), W=(x,z,y)=>F(x,z,y);
  for(const a of [-1.4,1.4]) for(const b of [-0.9,0.9]) cyl(F,a,b,0,a,b,2.25,0.035,0.035,5,tm,4);
  box2(F,-1.3,1.3,-0.75,0.25,0.78,0.85,5,HL('#e8dcc0')); box2(F,-1.25,1.25,-0.7,0.2,0.0,0.78,5,HL('#efe6d0'));
  if(near) for(let q=0;q<14;q++){ const a=-1.1+(q%7)*0.36, b=-0.5+Math.floor(q/7)*0.38; ball(F,a,b,0.92,0.13,0.11,0.07,11,HL(G_[2][(q+k)%5]),5); }
  for(let q2=0;q2<6;q2++){ const u0=-1.5+q2*0.5, u1=u0+0.5, c=q2%2?c2:c1; quad(F(u0,-1.05,2.15),F(u1,-1.05,2.15),F(u1,0.05,2.6),F(u0,0.05,2.6),11,c,0); quad(F(u0,0.05,2.6),F(u1,0.05,2.6),F(u1,1.15,2.15),F(u0,1.15,2.15),11,c,0); } }
function box2(F,a0,a1,b0,b1,c0,c1,m,col){ const P=(a,b,c)=>F(a,b,c); quad(P(a0,b0,c1),P(a1,b0,c1),P(a1,b1,c1),P(a0,b1,c1),m,col,0); quad(P(a0,b0,c0),P(a1,b0,c0),P(a1,b0,c1),P(a0,b0,c1),m,col,0); quad(P(a1,b1,c0),P(a0,b1,c0),P(a0,b1,c1),P(a1,b1,c1),m,col,0); quad(P(a0,b1,c0),P(a0,b0,c0),P(a0,b0,c1),P(a0,b1,c1),m,col,0); quad(P(a1,b0,c0),P(a1,b1,c0),P(a1,b1,c1),P(a1,b0,c1),m,col,0); }
let TLT=-1;
function tlGL(nightOn){ const now=animT, dt=TLT<0?0:Math.max(0,Math.min(0.2,now-TLT)); TLT=now; const hr=hourF(), wet=S.weather&&(S.weather.type==='rain'||S.weather.type==='snow'), here=S.foot?S.foot.s:S.x;
  const want=hr<6.5||hr>23?0:hr<8?8:hr<18?36:hr<21?16:6, nWant=Math.round(want*(wet?0.45:1));
  for(const T of tmW()){ if(Math.abs(T.s-here)>330||T.side<0) continue; const G=TM_WALK[T.mesh]; if(!G||!GLR.townMOk||!GLR.townMOk(T.mesh)) continue; const key=T.mesh+T.s; let st=TLS[key]; if(!st){ st=TLS[key]=tlInit(T,G); } if(!st.cells.length) continue;
    const g=groundLevelAt(T.s)-0.3+T.dh, fr=tmFr(T), rf0=here, rf=Math.abs(rf0-T.s)<400?rf0:T.s, W0=WP(rf,0,g), S0=tmSP(T,rf,0), ox=W0[0]+fr[0]-S0[0], oz=W0[2]+fr[1]-S0[1], K=T.k;
    const toW=(a,q,h)=>[ox+(fr[2]*a+fr[4]*q)*K,g+h*K,oz+(fr[3]*a+fr[5]*q)*K], dirW=(da,dq)=>{ const x=fr[2]*da+fr[4]*dq, z=fr[3]*da+fr[5]*dq, l=Math.hypot(x,z)||1; return [x/l,z/l]; };
    const cellH=(x,y)=>(G.r[y].charCodeAt(x)-35)*0.15-2, at=(a,q)=>[Math.floor((a-G.a0)/G.cs),Math.floor((q-G.b0)/G.cs)], okAt=(a,q)=>{ const c=at(a,q); return tlOk(G,c[0],c[1]); };
    // a new day: a new set of people out and about, and today's stalls
    const dy=day(); if(st.day!==dy){ st.day=dy; st.P=[]; const r=rng(Math.floor(T.s)*7+dy*131); const mc=st.mk&&st.mk[0], nearC=mc?st.cells.filter(c=>Math.abs(c[0]-mc[0])<34&&Math.abs(c[1]-mc[1])<28):[]; for(let i=0;i<44;i++){ const pool=nearC.length>40&&i%3!==2?nearC:st.cells, c=pool[Math.floor(r()*pool.length)]; st.P.push({a:G.a0+(c[0]+0.5)*G.cs,q:G.b0+(c[1]+0.5)*G.cs,hd:r()*6.283,w:mkPerson(r),rest:r()<0.3?2+r()*8:0,turn:3+r()*8,ord:r()}); } }
    const p=PLACES.find(q_=>q_.id===T.id), mday=!!(p&&p.market&&dow()===p.market-1), wk=dow()!==6, mOpen=hr>=8&&hr<16.5&&!(S.weather&&S.weather.type==='snow'), nSt=st.mk?(mOpen?(mday?st.mk.length:(wk?Math.min(2,st.mk.length):0)):0):0;
    const cam=[CX.x,CX.z], far=(x,z)=>Math.hypot(x-cam[0],z-cam[1]);
    // the market: stalls on open ground, a trader behind each, shoppers in front on market day
    for(let i=0;i<nSt;i++){ const c=st.mk[i], a=G.a0+(c[0]+0.5)*G.cs, q=G.b0+(c[1]+0.5)*G.cs, O=toW(a,q,cellH(c[0],c[1])); if(far(O[0],O[2])>220) continue; const d=dirW(1,0), F=tlFrame(O[0],O[1],O[2],d[0],d[1]), near=far(O[0],O[2])<90; tlStall(F,i+(dy%3),near);
      const tr=st.tr||(st.tr=[]); if(!tr[i]){ const r=rng(Math.floor(T.s)*3+i*17); tr[i]=mkPerson(r); } const dq=dirW(0,1); // the trader stands behind the trestle, facing the shoppers
      personGL(tlFrame(...toW(a,q+0.95/K,cellH(c[0],c[1])),-dq[0],-dq[1]),0,0,0,tr[i],{still:1});
      if(mday){ const sh=st.sh||(st.sh=[]); for(let j=0;j<2;j++){ const id=i*2+j; if(!sh[id]){ const r=rng(Math.floor(T.s)*5+id*29+dy); sh[id]={w:mkPerson(r),o:(r()-0.5)*1.6,on:r()<0.75}; } const S_=sh[id]; if(!S_.on) continue; const P=toW(a+S_.o/K,q-1.35/K,cellH(c[0],c[1])); personGL(tlFrame(P[0],P[1],P[2],dq[0],dq[1]),0,0,0,S_.w,{still:1}); } } }
    // townsfolk strolling the streets
    const n=Math.min(st.P.length,nWant+(mday&&mOpen?6:0)), v=1.25/K;
    for(let i=0;i<n;i++){ const P=st.P[i];
      if(P.rest>0){ P.rest-=dt; } else { const la=P.a+Math.cos(P.hd)*0.9/K, lq=P.q+Math.sin(P.hd)*0.9/K; P.turn-=dt;
        if(!okAt(la,lq)||P.turn<=0){ let bd=null, bs=-1e9; for(let k=0;k<12;k++){ const an=P.hd+(k-6)*0.5236, ok=okAt(P.a+Math.cos(an)*1.6/K,P.q+Math.sin(an)*1.6/K)&&okAt(P.a+Math.cos(an)*0.8/K,P.q+Math.sin(an)*0.8/K); if(!ok) continue; const sc=-Math.abs(k-6)*(P.turn<=0?0.3:1)+Math.random()*2.2; if(sc>bs){ bs=sc; bd=an; } } if(bd==null) bd=P.hd+Math.PI; P.hd=bd; P.turn=4+Math.random()*9; if(Math.random()<0.12) P.rest=2+Math.random()*6; }
        else { P.a+=Math.cos(P.hd)*v*dt; P.q+=Math.sin(P.hd)*v*dt; } }
      const c=at(P.a,P.q); if(!tlOk(G,c[0],c[1])) continue; const O=toW(P.a,P.q,cellH(c[0],c[1])); if(far(O[0],O[2])>200) continue; const d=dirW(Math.cos(P.hd),Math.sin(P.hd));
      personGL(tlFrame(O[0],O[1]-0.02,O[2],d[0],d[1]),0,0,0,P.w,P.rest>0?{still:1}:{}); } } }
/* chimney smoke (Beau 2026-12-17): the chimney stacks of each town model are found once from its own shape (narrow tops standing clear of the roof round them), and on cold days and in the mornings and evenings a share of them smoke */
function tlChim(T){ if(T.chim!==undefined) return T.chim; T.chim=null; const P=T.pos; if(!P||!T.A) return null; const ax=[T.A,T.B,T.C], up=[0,1,2].reduce((b,i)=>Math.abs(ax[i][1])>Math.abs(ax[b][1])?i:b,0), sg=Math.sign(ax[up][1])||1, u=(up+1)%3, v=(up+2)%3, K=160/32767, cs=0.5;
  let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9; const n=P.length/3; for(let i=0;i<n;i++){ const a=P[i*3+u]*K, b=P[i*3+v]*K; if(a<u0) u0=a; if(a>u1) u1=a; if(b<v0) v0=b; if(b>v1) v1=b; }
  const W=Math.ceil((u1-u0)/cs)+1, H=Math.ceil((v1-v0)/cs)+1; if(W*H>4e6) return null; const hm=new Float32Array(W*H).fill(-1e9), lo=new Float32Array(W*H).fill(1e9);
  for(let i=0;i<n;i++){ const x=Math.floor((P[i*3+u]*K-u0)/cs), y=Math.floor((P[i*3+v]*K-v0)/cs), h=P[i*3+up]*K*sg, k=y*W+x; if(h>hm[k]) hm[k]=h; if(h<lo[k]) lo[k]=h; }
  const out=[]; for(let y=8;y<H-8;y++) for(let x=8;x<W-8;x++){ const h=hm[y*W+x]; if(h<-1e8) continue; let ring=-1e9, gnd=1e9, core=0, ok=true; for(let b=-4;b<=4&&ok;b++) for(let a=-4;a<=4;a++){ const m=Math.max(Math.abs(a),Math.abs(b)), k=(y+b)*W+x+a, hh=hm[k]; if(m<=1){ if(hh>h){ ok=false; break; } if(hh>h-0.35) core++; } else if(m>=3){ if(hh>ring) ring=hh; } if(lo[k]<gnd) gnd=lo[k]; }
    if(!ok||ring<-1e8) continue; const rise=h-ring; if(rise<0.55||rise>2.6||h-gnd<5.5||core>6) continue; let near=false; for(const c of out) if(Math.abs(c[0]-x)<5&&Math.abs(c[1]-y)<5){ near=true; break; } if(near) continue; out.push([x,y,h]); if(out.length>=90) break; }
  T.chim=out.map(c=>{ const q=[0,0,0]; q[u]=u0+(c[0]+0.5)*cs; q[v]=v0+(c[1]+0.5)*cs; q[up]=(c[2]+0.15)*sg; return q; }); T.pos=null; return T.chim; }
let TLCH=[];
function tlSmoke(){ const prev=TLCH; TLCH=[]; const TM=GLR.townM; if(!TM) return; const se=E.season, hr=hourF(), sh=[0.32,0.1,0.48,0.72][se]*(hr>=6&&hr<10||hr>=16&&hr<23?1.35:hr>=23||hr<6?0.45:0.75)*(S.weather&&S.weather.type==='rain'?0.8:1), ws=S.wind?S.wind.sp*0.447:2, to=(S.wind?S.wind.from:0)+Math.PI, wx=Math.sin(to), wz=Math.cos(to), L=dayLum()*0.75+0.08, list=[];
  for(const k in TM){ const T=TM[k]; if(!T.ok||!T.O||BOATM.fr-T.setFr>1) continue; if(Math.hypot(T.O[0]-CX.x,T.O[2]-CX.z)>420) continue; const C=tlChim(T); if(!C) continue; const dy=day();
    for(let i=0;i<C.length;i++){ if(hash(i*7919+dy*131+(k.charCodeAt(0)||0)*17+(k.length*3))>=sh) continue; const q=C[i], p=[T.O[0]+T.A[0]*q[0]+T.B[0]*q[1]+T.C[0]*q[2],T.O[1]+T.A[1]*q[0]+T.B[1]*q[1]+T.C[1]*q[2],T.O[2]+T.A[2]*q[0]+T.B[2]*q[1]+T.C[2]*q[2]], d=Math.hypot(p[0]-CX.x,p[2]-CX.z); if(d<260) list.push([d,p,i]); } }
  /* the chimneys of the houses built by rule (the canal fronts, villages and lone houses), collected while they were drawn last frame */ { const dy=day(); for(const c of prev){ if(hash((c[3]|0)+dy*131)>=sh) continue; const d=Math.hypot(c[0]-CX.x,c[2]-CX.z); if(d<260) list.push([d,c,c[3]&1023]); } }
  list.sort((a,b)=>a[0]-b[0]); window.__smk=[list.length,sh,fxN,prev.length]; const dr=Math.min(1.6,0.4+ws*0.18);
  for(const [d,p,i] of list.slice(0,16)){ for(let q=0;q<12;q++){ const t=(animT*0.22+q/12+i*0.137)%1, rise=t*5.5, sw=Math.sin(q*2.1+animT*0.5+i)*0.3*t; if(window.__SMKD) fx([p[0],p[1]+q*0.5,p[2]],0.6,1,0,0,1); else fx([p[0]+wx*dr*rise+sw,p[1]+rise,p[2]+wz*dr*rise-sw],0.3+t*1.7,L*0.5,L*0.5,L*0.54,0.42*Math.pow(1-t,1.6)+0.02); } } }
