// ---------- Lighter drawing, same picture (1 January 2027). A house is worked out once and kept while the view of it hardly changes; before, every house was rebuilt from nothing for every frame ----------
const MZ={t:0,no:0,sg:0,sn:0,hit:0,miss:0,on:true}; if(typeof window!=='undefined') window.__MZ=MZ;
function mzTick(){ MZ.t++; if(SG.n<MZ.sn) MZ.sg++; MZ.sn=SG.n; }
function mzBuilding(b,p,d,nightOn,sl){ if(!MZ.on||SB===undefined) return buildingGL_(b,p,d,nightOn,sl);
  if(SG.n<MZ.sn) MZ.sg++; MZ.sn=SG.n;
  const A=WP(b.s0,b.l0,0), B=WP(b.s1,b.l1,0), D=WP(b.s0,b.l1,0), cx=CX.x-A[0], cz=CX.z-A[2], ds=Math.hypot(cx-(B[0]-A[0])/2,cz-(B[2]-A[2])/2), c=b._mz, key=(nightOn?1:0)+E.season*2+(E.snow>0?8:0)+CYLK*16+(window.TOWN_T?128:0)+(SK?256:0), fs=S.foot?S.foot.s:S.x;
  if(c&&c.b===CB&&c.key===key&&c.sg===MZ.sg&&c.vd===VD&&c.pd===p&&day()===c.day&&animT>=c.t&&animT-c.t<c.ttl){ const e=0.002+ds*0.00025, mv=(0.5+ds*0.02)*c.j;
    if(Math.hypot(cx-c.cx,CX.y-c.cy,cz-c.cz)<mv&&Math.abs(d-c.d)<mv&&Math.abs(fs-c.fs)<mv&&Math.abs(B[0]-A[0]-c.bx)<e&&Math.abs(B[2]-A[2]-c.bz)<e&&Math.abs(D[0]-A[0]-c.dx)<e&&Math.abs(D[2]-A[2]-c.dz)<e&&CB.n+c.n<=CB.max){
      const q=CB.d, o0=CB.n*STR, v=c.v, ox=A[0]-c.ax, oz=A[2]-c.az, e1=o0+c.n*STR; q.set(c.n*STR===v.length?v:v.subarray(0,c.n*STR),o0); if(ox||oz) for(let o=o0;o<e1;o+=STR){ q[o]+=ox; q[o+2]+=oz; } CB.n+=c.n; for(const h of c.ch) TLCH.push([h[0]+ox,h[1],h[2]+oz,...h.slice(3)]); for(const l of c.lp) lamp([l[0]+ox,l[1],l[2]+oz],l[3]); MZ.hit++; return; } }
  MZ.miss++; const p0=MZ.no, n0=CB.n, B0=CB, l0=R_.lampList.length, h0=TLCH.length, f0=fxN, g0=R_.figList?R_.figList.length:0; buildingGL_(b,p,d,nightOn,sl); const n=CB.n-n0;
  if(MZ.no!==p0||CB!==B0||fxN!==f0||(R_.figList&&R_.figList.length!==g0)||CB.n>=CB.max-4){ b._mz=null; return; }
  let v=c&&c.v; if(!v||v.length<n*STR||v.length>n*STR*2+900) v=new Float32Array(Math.ceil(n*1.1)*STR); v.set(CB.d.subarray(n0*STR,CB.n*STR)); const j=0.75+0.5*hash((b.seed||0)*1.7+b.s0);
  b._mz={b:CB,v,n,key,sg:MZ.sg,vd:VD,pd:p,day:day(),t:animT,ttl:2.5*j,j,cx,cy:CX.y,cz,d,fs,ax:A[0],az:A[2],bx:B[0]-A[0],bz:B[2]-A[2],dx:D[0]-A[0],dz:D[2]-A[2],ch:TLCH.slice(h0).map(h=>Array.from(h)),lp:R_.lampList.slice(l0).map(l=>[l[0],l[1],l[2],l[3]])}; }
// the lie of the land across the canal at one spot: the same answer for a few seconds, so it is kept
const MZP=new Map(); function mzProf(s,tun,make){ if(!MZ.on) return make(); const k=(tun?'t':'p')+s+WORLD+(upl||0)+(SK?'k':''); let c=MZP.get(k); if(c&&animT>=c.t&&animT-c.t<c.l) return c.v; if(MZP.size>1500) MZP.clear(); c={t:animT,l:2+2*hash(s*0.77),v:make()}; MZP.set(k,c); return c.v; }
// trees: each of the three drawings (shadow, mirror, view) is sent only the trees that can show in it
const VC={P:new Float64Array(24),d:new Float32Array(4096*8),on:true}; if(typeof window!=='undefined') window.__VC=VC;
function vcPlanes(m){ const P=VC.P; for(let k=0;k<6;k++){ const r=k>>1, s=k&1?-1:1, a=m[3]+s*m[r], b=m[7]+s*m[4+r], c=m[11]+s*m[8+r], d=m[15]+s*m[12+r], n=Math.hypot(a,b,c)||1; P[k*4]=a/n; P[k*4+1]=b/n; P[k*4+2]=c/n; P[k*4+3]=d/n; } }
function vcTrees(pass,eye){ pass=pass&&hxOn(); const P=VC.P, out=[]; for(const T of TREES){ if(!T.n) continue; const I=T.inst, L=T.vl||(T.vl=[]); let n=0, mn=1e18; for(let i=0;i<T.n;i++){ const o=i*8, s=I[o+3], x=I[o], y=I[o+1]+T.cy*s, z=I[o+2], R=T.rad*s+1.5; let ok=1; for(let k=0;k<24;k+=4) if(P[k]*x+P[k+1]*y+P[k+2]*z+P[k+3]<-R){ ok=0; break; } if(!ok) continue; const d=pass?(x-eye[0])*(x-eye[0])+(z-eye[2])*(z-eye[2]):i; if(d<mn) mn=d; const e=L[n]||(L[n]=[0,0]); e[0]=d; e[1]=i; n++; } T.vn=n; if(n){ T.vm=mn; out.push(T); } }
  if(pass) out.sort((a,b)=>a.vm-b.vm); return out; }
function vcTree(T,pass){ pass=pass&&hxOn(); const I=T.inst, D=VC.d, n=T.vn, L=T.vl; if(pass&&n>1){ const t=L.slice(0,n).sort((a,b)=>a[0]-b[0]); for(let i=0;i<n;i++) L[i]=t[i]; } for(let i=0;i<n;i++){ const o=L[i][1]*8, q=i*8; for(let j=0;j<8;j++) D[q+j]=I[o+j]; }
  const B=T.ibs||(T.ibs=[null,null,null]); gl.bindVertexArray(T.vao); if(!B[pass]){ B[pass]=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,B[pass]); gl.bufferData(gl.ARRAY_BUFFER,4096*32,gl.DYNAMIC_DRAW); } else gl.bindBuffer(gl.ARRAY_BUFFER,B[pass]);
  gl.bufferSubData(gl.ARRAY_BUFFER,0,D,0,n*8); gl.vertexAttribPointer(4,4,gl.FLOAT,false,32,0); gl.vertexAttribPointer(5,4,gl.FLOAT,false,32,16); return n; }
