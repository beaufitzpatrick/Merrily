// readers of the Courier who come down to the towpath to see Merrily go by (pat/jobs.js)
let NJFP=null;
function njCrowdGL(dOf,nightOn){ if(!S||!S.rev||nightOn||typeof revFame!=='function') return; const f=revFame(); if(f<3) return; const h=hourF(); if(h<8||h>19) return;
  if(!NJFP){ let sd=4021; const R=()=>{ sd=(sd*16807)%2147483647; return sd/2147483647; }, P=[]; for(let i=0;i<24;i++) P.push(mkPerson(R)); NJFP={P,Y:{},C:{}}; }
  const ok=s=>!tunAt(s)&&bridgeDist(s)>7&&lockDist(s)>30; let k0=0;
  for(const p of PLACES){ k0++; if(!p.jobs) continue; let c=NJFP.C[p.id]; if(c===undefined){ const V=servicePts(p); c=NJFP.C[p.id]=p.x+([-52,-60,-44,-68,-36,-76,-28].find(o=>ok(p.x+o)&&V.every(q=>Math.abs(q.s-p.x-o)>7))||-52); } const d=dOf(c); if(d<-30||d>170||c<END0+30||c>END1-30) continue; const n=f>=4?6:3;
    if(f>=4&&ok(c)&&d>-20&&d<150){ const l=canalHalf(c)+4.5, hb=groundLevelAt(c)-0.3, w2=1.9, uv=obNameUV('nj|banner','Go on, Merrily','#f7f1e0','#7a2320',''), pole=HL('#c9b48c'); for(const a of [-w2,w2]){ const F=frame3(c+a,l,groundLevelAt(c+a)-0.3,0,1); cyl(F,0,0,0,0,0,2.7,0.03,0.026,5,pole,5); }
      const mk=(ss,ll,z,u,v)=>{ const q=WP(ss,ll,z); q[6]=u; q[7]=v; return q; }, z0=hb+1.95, z1=hb+2.6; quad(mk(c-w2,l,z0,uv[2],uv[3]),mk(c+w2,l,z0,uv[0],uv[3]),mk(c+w2,l,z1,uv[0],uv[1]),mk(c-w2,l,z1,uv[2],uv[1]),92,[1,1,1],3); quad(mk(c+w2,l+0.02,z0,uv[2],uv[3]),mk(c-w2,l+0.02,z0,uv[0],uv[3]),mk(c-w2,l+0.02,z1,uv[0],uv[1]),mk(c+w2,l+0.02,z1,uv[2],uv[1]),92,[1,1,1],3); }
    for(let i=0;i<n;i++){ const s=c+(i-(n-1)/2)*1.25+((i*7)%3)*0.18, l=canalHalf(s)+2.7+((i*5+k0)%3)*0.4; if(!ok(s)) continue; const w=NJFP.P[(k0*5+i)%NJFP.P.length], hb=groundLevelAt(s)-0.3, key=p.id+i; let y=NJFP.Y[key];
      if(y===undefined){ const a=WP(s,l,hb), t=WP(s,0,hb), dx=t[0]-a[0], dz=t[2]-a[2]; let bd=-1e9; y=0; for(let q=0;q<24;q++){ const yy=q*Math.PI/12, G=frame3(s,l,hb,yy,1), p0=G(0,0,0), p1=G(1,0,0), v=(p1[0]-p0[0])*dx+(p1[2]-p0[2])*dz; if(v>bd){ bd=v; y=yy; } } NJFP.Y[key]=y; }
      const near=Math.abs(s-S.x)<34&&!S.moored; personGL(frame3(s,l,hb,y,1),0,0,0,w,near&&i%3!==1?{still:1,face:1,pose:{g:'wave',k:1}}:{still:1,face:1}); } } }
