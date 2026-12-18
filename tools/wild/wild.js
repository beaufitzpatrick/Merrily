// ---- wildlife and moving water (Beau 2026-12-17, "make it come alive"): life-size grey herons that stand on the bank a few boat
// lengths ahead, lift off as the boat comes up and land again further along; a kingfisher that flashes past low over the water;
// the wind as travelling gusts (shared with the tree, reed and water shaders); the wakes of Merrily and passing boats.
// Sizes are life size from field guides (estimates): heron 0.95 m tall, 1.8 m wingspan; kingfisher 0.16 m long.
const WR=Math.random; const WILDK={her:new Map(),kf:null,wv:[0,1,0.5,3],wvT:-1,lapT:0};
function heronSpot(b){ if(hash(b*71+5)>0.55) return null; const s=b*420+60+hash(b*13+2)*300; if(!heronOk(s)) return null;
  let side=hash(b*37+9)<0.72?-1:1; if(side<0&&typeof MOORED!=='undefined'&&MOORED.some(m=>Math.abs(m.x-s)<26)) side=1; return {s,side,b}; }
function heronOk(s){ try{ return !(lockDist(s)<35||tunAt(s,25)||aqF(s)>0||Math.abs(bridgeDist(s))<16||vilAt(s)||(typeof townQ==='function'&&townQ(s))||(typeof marDist==='function'&&marDist(s)<70)); }catch(e){ return false; } }
// it stands in the shallow margin just off the bank, legs in the water, clear of the reeds behind
function heronPlace(s,side){ const hw=canalHalf(s), l=side*(hw-0.32); return {l,h:waterLevelAt(s)-0.13}; }
function heronTick(dt){ const day=sunlight()>0.06, H=WILDK.her, b0=Math.floor((S.x-450)/420), b1=Math.floor((S.x+450)/420);
  for(let b=b0;b<=b1;b++){ if(H.has(b)) continue; const sp=heronSpot(b); if(!sp) { H.set(b,null); continue; } const p=heronPlace(sp.s,sp.side); H.set(b,{b,s:sp.s,l:p.l,h:p.h,side:sp.side,mode:'stand',t:0,cool:0,hops:0,neck:0,ph:hash(b*3+1)*6,yaw:sp.side<0?Math.PI/2:-Math.PI/2}); }
  for(const [b,h] of H){ if(!h){ if(b<b0-2||b>b1+2) H.delete(b); continue; } if(h.mode==='stand'&&Math.abs(h.s-S.x)>700){ H.delete(b); continue; }
    h.t+=dt; h.cool=Math.max(0,h.cool-dt);
    const f=S.foot, dBoat=Math.hypot(h.s-S.x,h.l-boatLat), dFoot=f&&!f.ride?Math.hypot(h.s-f.s,h.l-f.l):1e9, moving=Math.abs(S.speed||0)>0.25;
    if(h.mode==='stand'||h.mode==='alert'){ const near=Math.min(dBoat-(moving?0:8),dFoot); h.neck+=((near<48?1:0.12+0.08*Math.sin(animT*0.13+h.ph))-h.neck)*Math.min(1,dt*1.8); h.mode=near<48?'alert':'stand';
      if(day&&h.cool<=0&&(dBoat<(moving?21:12)||dFoot<13)){ h.mode='lift'; h.t=0; } }
    else if(h.mode==='lift'){ h.neck+=(0.3-h.neck)*Math.min(1,dt*4); if(h.t>0.55) heronFly(h); }
    else if(h.mode==='fly'){ h.u+=dt/h.dur; const u=Math.min(1,h.u), e=u<0.5?u*u*2*(1.5-u):u, s=h.from[0]+(h.to[0]-h.from[0])*sstep(0,1,u), l=h.from[1]+(h.to[1]-h.from[1])*sstep(0,1,u);
      const base=h.from[2]+(h.to[2]-h.from[2])*u, lift=Math.pow(Math.sin(Math.PI*Math.min(1,u*1.15)),0.6)*h.peak; h.vs=(s-h.s)/Math.max(dt,1e-3); h.vl=(l-h.l)/Math.max(dt,1e-3); h.s=s; h.l=l; h.h=base+lift*(u<0.87?1:Math.max(0,(1-u)/0.13)); void e;
      if(u>0.03&&Math.abs(h.vs)+Math.abs(h.vl)>0.2) h.yaw=Math.atan2(h.vl,h.vs);
      if(u>=1){ h.mode='stand'; h.t=0; h.cool=4; h.neck=0.8; h.yaw=h.side<0?Math.PI/2:-Math.PI/2; h.h=h.to[2]; } } }
  if(!day) for(const h of H.values()) if(h&&h.mode==='fly'&&h.u<0.2) h.u=1; }
function heronFly(h){ const away=Math.sign(h.s-S.x)||S.dir||1; let back=h.hops>=2+(h.b%2), D=back?-(150+WR()*90):(75+WR()*110), ts=h.s+away*D, tries=0;
  while(!heronOk(ts)&&tries<12){ ts+=away*(back?-25:25); tries++; } if(tries>=12){ back=true; ts=h.s-away*170; }
  let cross=false; for(let x=Math.min(h.s,ts);x<Math.max(h.s,ts);x+=20) if(tunAt(x)){ cross=true; break; } if(cross){ back=!back; ts=h.s+(back?-away*170:away*120); if(!heronOk(ts)){ h.mode='stand'; h.cool=6; return; } }
  let br=false; for(const B of BRIDGES){ if(B.x>Math.min(h.s,ts)-4&&B.x<Math.max(h.s,ts)+4){ br=true; break; } }
  const side=WR()<0.72?-1:1, p=heronPlace(ts,side); h.side=side; h.from=[h.s,h.l,h.h]; h.to=[ts,p.l,p.h]; h.u=0; h.peak=back?9+WR()*4:(br?5.6:2.6+WR()*1.6); h.dur=Math.max(4,Math.hypot(ts-h.s,p.l-h.l)/(7.5+WR()*1.5)); h.mode='fly'; h.hops=back?0:h.hops+1;
  if(Math.abs(h.s-S.x)<120){ spotWild('heron'); if(WR()<0.75) sndHeron(h); } }
function sndHeron(h){ if(!SND.ctx||!SND.on) return; const p=clamp((h.l-boatLat)/14,-1,1), v=clamp(1-Math.abs(h.s-S.x)/140,0.15,1);
  sndTone({f0:520,f1:330,dur:0.32,vol:0.035*v,type:'sawtooth',bp:900,q:1.6,pan:p}); sndBurst({f:1400,q:0.9,dur:0.25,vol:0.012*v,pan:p}); }
// kingfisher: a low, straight, whirring dash along the far side of the cut, close past the boat
function kfSpawn(){ if(WILDK.kf||tunAt(S.x,80)) return; const d=Math.abs(S.speed||0)>0.2?(S.dir||1):(WR()<0.5?-1:1), s0=S.x+d*(60+WR()*25); if(lockDist(s0)<12) return;
  const hw=canalHalf(s0); WILDK.kf={s:s0,v:-d*(9+WR()*3),l:-(hw*0.35+WR()*hw*0.35)*(WR()<0.8?1:-1),h0:0.45+WR()*0.35,t:0,ph:WR()*6,seen:0}; }
function kfTick(dt){ const k=WILDK.kf; if(!k) return; k.t+=dt; k.s+=k.v*dt; const dd=Math.abs(k.s-S.x);
  if(!k.seen&&dd<32){ k.seen=1; spotWild('kingfisher'); if(SND.ctx&&SND.on){ const p=clamp((k.l-boatLat)/10,-1,1); sndTone({f0:4300,f1:3700,dur:0.11,vol:0.03,pan:p}); sndTone({t:0.16,f0:4400,f1:3800,dur:0.1,vol:0.025,pan:p}); } }
  if((k.s-S.x)*Math.sign(k.v)>90||k.t>25||sunlight()<0.1) WILDK.kf=null; }
function wildTick(dt){ try{ heronTick(dt); }catch(e){ if(!window.__whE){ window.__whE=1; console.warn('heron',e); } } try{ kfTick(dt); }catch(e){ WILDK.kf=null; } }
// ---- drawing ----
function heronGL(F,o){ const g=HL('#72777c'), gD=HL('#5a5f64'), pale=HL('#c4c2bb'), wh=HL('#dddcd5'), bk=HL('#1c1d1f'), pr=HL('#2a2c30'), bill=HL('#cf9e3a'), leg=HL('#9c8c60'), eye=HL('#e3cc3c'), near=o.near!==false;
  const B=(a,b,c,ra,rb,rc,col,n,G)=>ball(G||F,a,b,c,ra,rb,rc,11,col,near?(n||7):5), C=(p,q,r0,r1,col,n,G)=>cyl(G||F,p[0],p[1],p[2],q[0],q[1],q[2],r0,r1,11,col,near?(n||5):4);
  const head=(H,tilt)=>{ B(H[0],0,H[2],0.05,0.034,0.036,wh); for(const m of [-1,1]){ C([H[0]+0.012,m*0.029,H[2]+0.012],[H[0]-0.075,m*0.018,H[2]+0.006],0.008,0.006,bk,4); B(H[0]+0.026,m*0.03,H[2]+0.008,0.007,0.005,0.007,eye,4); }
    C([H[0]-0.04,0,H[2]+0.022],[H[0]-0.18,0.008,H[2]-0.02+tilt],0.006,0.0015,bk,4); C([H[0]-0.04,0,H[2]+0.018],[H[0]-0.16,-0.01,H[2]-0.03+tilt],0.005,0.0015,bk,4);
    C([H[0]+0.038,0,H[2]-0.002],[H[0]+0.165,0,H[2]-0.024],0.016,0.002,bill,6); };
  if(!o.fly){ const cr=o.cr||0, p=clamp(o.neck||0,0,1), bc=0.6-0.1*cr, ti=0.42+0.18*p, cp=Math.cos(ti), sp=Math.sin(ti), Fr=(a,b,c)=>F(a*cp-c*sp,b,bc+a*sp+c*cp);
    for(const m of [-1,1]){ const ft=[0,m*0.06,0], an=[-0.012+0.07*cr,m*0.062,0.27-0.06*cr], kn=[0.02,m*0.05,bc-0.08]; C(ft,an,0.009,0.011,leg,4); C(an,kn,0.011,0.016,leg,4);
      if(near){ C(ft,[0.095,m*0.075,0.004],0.005,0.003,leg,3); C(ft,[0.05,m*0.115,0.004],0.005,0.003,leg,3); C(ft,[-0.05,m*0.055,0.004],0.005,0.003,leg,3); } }
    B(0,0,0,0.2,0.1,0.11,g,8,Fr); B(0.1,0,-0.035,0.11,0.085,0.085,pale,7,Fr); B(0.06,0,-0.1,0.08,0.05,0.06,pale,6,Fr);
    for(const m of [-1,1]){ B(-0.04,m*0.07,0.02,0.2,0.045,0.1,g,7,Fr); B(0.08,m*0.083,0.03,0.05,0.022,0.04,bk,5,Fr); B(-0.2,m*0.05,-0.005,0.13,0.03,0.045,pr,5,Fr); }
    B(-0.25,0,-0.02,0.08,0.05,0.025,gD,5,Fr);
    const L=(x,y)=>x+(y-x)*p, P=[[0.15,0,bc+0.08],[L(0.21,0.23),0,L(bc+0.13,bc+0.26)],[L(0.16,0.2),0,L(bc+0.19,bc+0.38)],[L(0.18,0.245),0,L(bc+0.23,bc+0.47)]];
    for(let i=0;i<3;i++) C(P[i],P[i+1],0.042-i*0.006,0.036-i*0.006,pale,6); if(near) for(let i=0;i<3;i++){ const q=P[i], r=P[i+1]; for(const t of [0.3,0.75]) B(q[0]+(r[0]-q[0])*t+0.03,0,q[2]+(r[2]-q[2])*t,0.01,0.007,0.016,bk,4); }
    head(P[3],0); return; }
  // in flight: neck drawn back onto the shoulders, legs trailing, broad bowed wings
  const ph=o.ph||0, gl_=o.glide||0, fl=gl_>0.5?-0.12:Math.sin(ph), f2=gl_>0.5?-0.2:Math.sin(ph-0.7);
  B(0,0,0,0.22,0.1,0.1,g,8); B(0.06,0,-0.035,0.14,0.08,0.065,pale,7); B(0.17,0,-0.01,0.09,0.06,0.07,pale,6); B(-0.22,0,0,0.07,0.06,0.02,gD,5); head([0.25,0,0.02],0.02);
  const dl=o.legs||0; for(const m of [-1,1]){ const e=[-0.62+0.2*dl,m*0.03,-0.05-0.3*dl]; C([-0.12,m*0.03,-0.04],e,0.011,0.009,leg,4); C(e,[e[0]-0.07+0.06*dl,m*0.03,e[2]-0.01-0.05*dl],0.006,0.003,leg,3); }
  for(const m of [-1,1]){ const zw=fl*0.36-0.02, zt=zw+f2*0.34-0.09, P=(a,b,c)=>F(a,m*b,c);
    const cv=HL('#7a7f84'), sec=HL('#3b3e43'); quad(P(0.13,0.08,0.02),P(0.15,0.47,zw),P(-0.09,0.47,zw),P(-0.1,0.08,0.01),11,cv); quad(P(-0.1,0.08,0.01),P(-0.09,0.47,zw),P(-0.2,0.47,zw-0.004),P(-0.22,0.08,0.0),11,sec);
    quad(P(0.135,0.09,0.025),P(0.155,0.46,zw+0.004),P(0.125,0.46,zw+0.004),P(0.105,0.09,0.024),11,HL('#a4a8ab'));
    const z8=zw+(zt-zw)*0.75; quad(P(0.15,0.47,zw),P(0.05,0.8,z8),P(-0.12,0.8,z8),P(-0.2,0.47,zw),11,pr);
    if(near) for(let q=0;q<4;q++){ const a0=0.04-q*0.04; quad(P(a0,0.8,z8),P(a0-0.01,0.98-q*0.03,zt),P(a0-0.035,0.97-q*0.03,zt),P(a0-0.035,0.8,z8),11,pr); } } }
function kfGL(F,ph,near){ const blue=HL('#1c80ba'), bD=HL('#155f8c'), cyan=HL('#4ccbec'), org=HL('#d4662a'), wh=HL('#f0ece0'), bk=HL('#141414'), B=(a,b,c,ra,rb,rc,col)=>ball(F,a,b,c,ra,rb,rc,11,col,near?6:4);
  B(0,0,0,0.045,0.021,0.022,blue); B(0.005,0,-0.01,0.04,0.019,0.016,org); B(-0.008,0,0.016,0.04,0.008,0.008,cyan); B(0.046,0,0.008,0.024,0.02,0.021,blue); B(-0.06,0,0.004,0.026,0.012,0.006,bD);
  if(near) for(const m of [-1,1]){ B(0.052,m*0.016,0.002,0.011,0.005,0.007,org); B(0.036,m*0.017,-0.003,0.007,0.005,0.006,wh); }
  cyl(F,0.066,0,0.006,0.108,0,0.002,0.0055,0.001,11,bk,4);
  const fl=Math.sin(animT*58+ph), cf=Math.cos(fl), sf=Math.sin(fl); for(const m of [-1,1]) quad(F(0.025,m*0.02,0.012),F(-0.02,m*0.02,0.012),F(-0.03,m*(0.02+0.1*cf),0.012+0.1*sf),F(0.015,m*(0.02+0.11*cf),0.012+0.11*sf),11,blue); }
function wildGL(dOf){ const day=sunlight()>0.06;
  if(day) for(const h of WILDK.her.values()){ if(!h) continue; const d=dOf(h.s); if(d<-30||d>340) continue; const near=d<130&&Math.abs(h.s-S.x)<140;
    if(h.mode==='fly'){ const u=h.u||0; heronGL(frame3(h.s,h.l,h.h+0.55,h.yaw,1),{fly:1,ph:animT*10.5+h.ph,glide:u>0.8||(u>0.35&&u<0.55&&h.peak<6)?1:0,legs:u>0.84?(u-0.84)/0.16:0,near}); }
    else heronGL(frame3(h.s,h.l,h.h,h.yaw+0.25*Math.sin(h.ph),1),{neck:h.neck,cr:h.mode==='lift'?Math.min(1,h.t/0.4):0,near}); }
  const k=WILDK.kf; if(k){ const d=dOf(k.s); if(d>-20&&d<200){ const wl=waterLevelAt(k.s); kfGL(frame3(k.s,k.l+Math.sin(k.t*2.3+k.ph)*0.25,wl+k.h0+Math.sin(k.t*6+k.ph)*0.06,k.v>0?0:Math.PI,1),k.ph,d<90); } } }
// ---- the wind: one gust field for trees, reeds, grass and the water. Direction and strength come from the weather (S.wind) ----
function wildWind(){ const t=animT; if(WILDK.wvT===t) return WILDK.wv; const dt=WILDK.wvT<0?1:clamp(t-WILDK.wvT,0,0.5); WILDK.wvT=t;
  const w=(typeof S!=='undefined'&&S&&S.wind)?S.wind:{from:3.9,sp:6}, to=w.from+Math.PI, ws=w.sp*0.447, st=clamp(ws/5.5,0.22,1.0), V=WILDK.wv, k=Math.min(1,dt*0.4);
  const dx=Math.sin(to), dz=Math.cos(to); V[0]+=(dx-V[0])*k; V[1]+=(dz-V[1])*k; const n=Math.hypot(V[0],V[1])||1; V[0]/=n; V[1]/=n; V[2]+=(st-V[2])*k; V[3]+=(Math.max(1.5,ws)-V[3])*k; return V; }
function wildWV(P){ if(!P||!P.u||!P.u.uWV) return; const V=wildWind(); gl.uniform4f(P.u.uWV,V[0],V[1],V[2],V[3]); }
// up to three other boats' wakes for the water shader: stern position along, across, speed (0..1), direction
const WAKE_OB=new Float32Array(12);
function wildOB(P){ if(!P||!P.u||!P.u.uOB) return; WAKE_OB.fill(0); let n=0; if(typeof TRAFFIC!=='undefined'){ const L=TRAFFIC.filter(t=>Math.abs(t.x-S.x)<260&&Math.abs(t.v||0)>0.1).sort((a,b)=>Math.abs(a.x-S.x)-Math.abs(b.x-S.x));
  for(const t of L){ if(n>=3) break; const d=Math.sign(t.v)||1; WAKE_OB[n*4]=t.x-d*8; WAKE_OB[n*4+1]=t.lat||0; WAKE_OB[n*4+2]=clamp(Math.abs(t.v)/3.5,0,1); WAKE_OB[n*4+3]=d; n++; } }
  gl.uniform4fv(P.u.uOB,WAKE_OB); }
