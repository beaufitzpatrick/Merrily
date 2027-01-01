// ---------- scenery that stays put (Beau, 2026-12-30: "the trees flash and so does the path with the white edges ... The grass moves along with the boat too") ----------
// On the canals the drawn world is measured from the camera, so a pattern worked out from those measurements slid over the ground as the boat moved.
// GRD keeps how far the camera's origin has come along the canal, and the shaders add it back, so every pattern belongs to its own spot.
const GRD={X:[0],Z:[0],nX:[0],nZ:[0],b:null,x:0,z:0,bx:0,bz:0,w:null,U:new Float32Array(4)};
function grdAt(s){ const n=Math.round(s/STEP); if(GRD.b===null) GRD.b=n; let k=n-GRD.b; if(k>=0){ const X=GRD.X,Z=GRD.Z; while(X.length<=k){ const i=X.length, t=theta((GRD.b+i-0.5)*STEP); X.push(X[i-1]+Math.sin(t)*STEP); Z.push(Z[i-1]+Math.cos(t)*STEP); } return [X[k],Z[k]]; }
  k=-k; const X=GRD.nX,Z=GRD.nZ; while(X.length<=k){ const i=X.length, t=theta((GRD.b-i+0.5)*STEP); X.push(X[i-1]-Math.sin(t)*STEP); Z.push(Z[i-1]-Math.cos(t)*STEP); } return [X[k],Z[k]]; }
function grdStep(){ if(!gs.length) return; const w=WORLD+(SK?'k':'')+(SB?'b':''); if(GRD.w!==w){ GRD.w=w; GRD.b=null; GRD.X=[0]; GRD.Z=[0]; GRD.nX=[0]; GRD.nZ=[0]; }
  const t=grdAt(gs[0].s), x=t[0]-gs[0].px, z=t[1]-gs[0].pz, jump=Math.hypot(x-GRD.x,z-GRD.z)>25, far=Math.max(Math.abs(x-GRD.bx),Math.abs(z-GRD.bz)); GRD.x=x; GRD.z=z;
  if(far>4500||(jump&&far>1500)){ GRD.bx=Math.round(x/1000)*1000; GRD.bz=Math.round(z/1000)*1000; } const U=GRD.U; U[0]=x-GRD.bx; U[1]=z-GRD.bz; U[2]=x; U[3]=z; }
const GRD0=new Float32Array(4);
function grdSet(u){ if(u.uWrl) gl.uniform4fv(u.uWrl,E.go?GRD0:GRD.U); if(u.uAn) gl.uniform1f(u.uAn,E.go?0:1); }
function anc(k,t){ const r=(a,b,n)=>{ const c=t.split(a).length-1; if(c<(n||1)) throw new Error('anchor '+k+': '+a); t=t.split(a).join(b); }, W='(vW.xz+uWrl.xy)', dec='uniform vec4 uWrl; ';
  if(k==='w'){ t=t.replace(/(dFdx\(|dFdy\(|fwidth\()?vG(\.(?:xz|zy|xy|x|z)\b)/g,(m,d,c)=>d?m:'gG'+c); r('void main(){\n  if(vW.y<uClipY) discard;','vec3 gG;\nvoid main(){\n  { vec3 d_=vG+(uGO-uBO); vec2 q_=vec2(dot(d_.xz,uBF.xy),dot(d_.xz,uBF.zw)); gG=(abs(q_.x)<10.&&abs(q_.y)<max(1.6,uCab2.y+0.4)&&d_.y>-0.9&&d_.y<3.4)?vG:vG+vec3(uWrl.x,0.,uWrl.y); }\n  if(vW.y<uClipY) discard;');
    /* the white kerb round the lawns: a fixed width on the ground, and thinned out smoothly where it is finer than a pixel */
    r('if(vCol.g>vCol.r*1.12&&N.y>0.8){','float gq=vCol.g/max(vCol.r,0.001)-1.12, gqx=dFdx(gq), gqy=dFdy(gq), gqw=max(abs(gqx)+abs(gqy),1e-5); vec2 ux_=dFdx(vUV), uy_=dFdy(vUV), fu_=max(abs(ux_)+abs(uy_),vec2(1e-4)); if(gq>-gqw&&N.y>0.8){');
    const a=t.indexOf('float bed_=min(be2.x,be2.y)'), e=t.indexOf('float fr=0.;',a); if(a<0||e<0) throw new Error('kerb');
    t=t.slice(0,a)+'float dj_=ux_.x*uy_.y-ux_.y*uy_.x; vec2 gd_=abs(dj_)>1e-12?vec2(gqx*uy_.y-gqy*ux_.y,gqy*ux_.x-gqx*uy_.x)/dj_:vec2(0.); float gp_=gq/gqw, kw_=0.12*length(gd_)/gqw; vec2 ca_=clamp(be2/fu_+0.5,0.,1.), cb_=clamp((be2-0.12)/fu_+0.5,0.,1.); float out_=ca_.x*ca_.y*clamp(gp_+0.5,0.,1.), gm=bkeep*cb_.x*cb_.y*clamp(gp_-kw_+0.5,0.,1.), kb_=max(bkeep*out_-gm,0.); '+t.slice(e); 
    r('al=mix(al,vec3(0.3,0.29,0.26)*(0.85+0.3*p4)*(0.9+0.2*p5),kb_);','al=mix(al,vec3(0.3,0.29,0.26)*(0.85+0.3*p4)*(0.9+0.2*p5),kb_/max(1.-gm,1e-3));'); return t; }
  if(k==='water'){ r('gustF(vW.xz)','gustF(vW.xz+uWrl.zw)'); r('vW.xz*0.45',W+'*0.45'); r('vec2 q=vW.xz,','vec2 q='+W+','); return t; }
  if(k==='tree'){ r('vW.xz*',W+'*',4); return t; }
  if(k==='treev'){ r('vVar=fract(sin(dot(iPS.xz,vec2(12.9898,78.233)))*43758.5);','vec2 ip_=iPS.xz+uWrl.zw; float iv_=fract(iRT.x*43.7581+iRT.y*17.13); vVar=uAn>0.5?iv_:fract(sin(dot(iPS.xz,vec2(12.9898,78.233)))*43758.5);'); r('w.x*0.21+w.z*0.17','(w.x+uWrl.z)*0.21+(w.z+uWrl.w)*0.17'); r('gustF(iPS.xz)','gustF(ip_)'); r('fract(iPS.x*0.37)','(uAn>0.5?iv_:fract(iPS.x*0.37))'); r('void main(){',dec+'uniform float uAn;\nvoid main(){'); return t; }
  if(k==='grassv'){ r('iPS.x*0.6+iPS.z*0.5','(iPS.x+uWrl.z)*0.6+(iPS.z+uWrl.w)*0.5'); r('gustF(iPS.xz)','gustF(iPS.xz+uWrl.zw)'); r('void main(){',dec+'\nvoid main(){'); return t; }
  if(k==='grass'){ r('vW.xz*0.21',W+'*0.21'); return t; }
  if(k==='town'){ r('vW.xz*0.8',W+'*0.8'); r('vW.xz*2.1',W+'*2.1'); r('dot(vW.xz,vec2(0.7071,0.7071))','dot(vW.xz+uWrl.zw,vec2(0.7071,0.7071))'); r('dot(vW.xz,vec2(-0.7071,0.7071))','dot(vW.xz+uWrl.zw,vec2(-0.7071,0.7071))'); return t; }
  return t; }
