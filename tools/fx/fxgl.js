//<FXGL>
// ---------- the enhancement layer: light, lingering weather and the finishing pass ----------
// environment() stays as it was; fxEnv() reshapes its result. Nothing here is read by the simulation.
const FXU=new Float32Array(4), FXZ=new Float32Array(4), FXE={w:null,from:null,k:1,at:-1,T:null,wet:0,snow:0,flash:0,fl:30};
const fxLerp=(a,b,k)=>{ if(typeof a==='number'&&typeof b==='number') return a+(b-a)*k; if(Array.isArray(a)&&Array.isArray(b)&&a.length===b.length&&typeof a[0]==='number') return a.map((v,i)=>v+(b[i]-v)*k); return b; };
function fxEnv(){ FXU.fill(0); if(!FXO.on){ return; } const w=S.weather.type, dt=FXE.at<0?0:clamp(animT-FXE.at,0,0.5); FXE.at=animT;
  if(FXO.wet){
    // the weather turns over about twenty seconds instead of at once
    if(FXE.w!==w||FXE.own!==S){ if(FXE.w&&FXE.own===S){ FXE.from=FXE.w; FXE.k=0; } else FXE.k=1; FXE.w=w; }
    if(FXE.k<1){ FXE.k=Math.min(1,FXE.k+dt/20); const k=FXE.k*FXE.k*(3-2*FXE.k), B=E; try{ S.weather.type=FXE.from; environment(); } finally{ S.weather.type=w; } const A=E, O={}; for(const q in B) O[q]=(q==='w'||q==='season'||q==='h'||q==='iced'||q==='sunDir'||q==='lightDir'||q==='moonDir'||q==='e')?B[q]:fxLerp(A[q],B[q],k); E=O; }
    // rain leaves the world wet; it dries over about an hour of the game's clock, slowly at night
    const T=S.T, dT=FXE.own===S&&FXE.T!=null?T-FXE.T:0; FXE.T=T;
    if(FXE.own!==S||dT<0||dT>2880){ const m=S._fxWet!=null?S._fxWet:(typeof fxRecall==='function'?fxRecall():0); FXE.wet=w==='rain'?Math.max(m,0.85):m; FXE.snow=E.snow; }
    else { FXE.wet=clamp(FXE.wet+(w==='rain'?dT/9:-dT/(70+150*(1-E.dayK)+(w==='clear'?0:60))),0,1); FXE.snow=Math.max(E.snow,FXE.snow-(E.season===3?dT/300:dT/20)); }
    FXE.own=S; E.wet=Math.max(E.wet,FXE.wet*0.92); E.snow=Math.max(E.snow,clamp(FXE.snow,0,1));
    const dry=w==='clear'||w==='cloudy'; if(dry&&!E.iced){ const up=FXE.wet*E.dayK*0.34; E.mist=Math.max(E.mist,up); E.mistH=Math.max(E.mistH,2.2); }
    // distant lightning on summer rain: one slow, soft glow in the cloud, never a strobe
    if(E.season===1&&w==='rain'){ FXE.fl-=dt; if(FXE.fl<0){ FXE.fl=28+Math.random()*50; FXE.flash=1; } if(FXE.flash>0){ FXE.flash=Math.max(0,FXE.flash-dt/0.9); const q=Math.sin(FXE.flash*Math.PI)*0.35; E.ambSky=E.ambSky.map((v,i)=>v+q*[0.5,0.55,0.75][i]); E.hor=E.hor.map((v,i)=>v+q*[0.3,0.33,0.45][i]); } } }
  if(FXO.light){ const e=E.e, up=1-E.over, am=E.h<12?1:0, gold=sstep(-0.02,0.07,e)*(1-sstep(0.2,0.5,e))*up*(am?0.42:1), dusk=sstep(-0.2,-0.05,e)*(1-sstep(-0.01,0.1,e))*up*(am?0.12:1), day=sstep(0.02,0.25,e), mul=(a,b,k)=>a.map((v,i)=>v*(1+(b[i]-1)*k));
    if(day>0){ E.ambSky=mul(E.ambSky,[1.24,1.22,1.2],day); E.ambGnd=mul(E.ambGnd,[1.3,1.26,1.2],day); } // the shaded side of things keeps its colour
    if(gold>0){ E.sunCol=mul(E.sunCol,[1.24,0.93,0.6],gold); if(e>-0.03) E.lightCol=E.sunCol; E.hor=mul(E.hor,[1.2,1.0,0.74],gold*0.75); E.zen=mul(E.zen,[1.0,0.95,1.02],gold); E.ambSky=mul(E.ambSky,[0.92,0.93,1.08],gold*0.8); E.fogCol=mul(E.fogCol,[1.2,1.0,0.76],gold*0.8); }
    if(dusk>0){ const add=(a,b)=>a.map((v,i)=>v+b[i]*dusk); E.hor=add(E.hor,[0.30,0.075,0.05]); E.zen=add(E.zen,[0.045,0.018,0.085]); E.ambSky=add(E.ambSky,[0.035,0.018,0.045]); E.fogCol=add(E.fogCol,[0.14,0.05,0.055]); }
    if(E.night>0.3){ const n=sstep(0.3,0.95,E.night); if(e<-0.03) E.lightCol=mul(E.lightCol,[1.9,2.25,2.6],n); E.ambSky=mul(E.ambSky,[1.1,1.3,1.7],n); E.ambGnd=mul(E.ambGnd,[0.75,0.85,1.2],n); } }
  if(FXO.light&&E.h<11&&E.e<0.35&&E.over<0.6){ const k=(1-sstep(0.12,0.35,E.e))*sstep(-0.12,0.0,E.e), l=(E.fogCol[0]+E.fogCol[1]+E.fogCol[2])/3; E.fogCol=E.fogCol.map((v,i)=>v+([0.93,1.0,1.08][i]*l*1.05-v)*0.72*k); E.hor=E.hor.map((v,i)=>v+([1.0,0.99,1.02][i]*(E.hor[0]+E.hor[1]+E.hor[2])/3-v)*0.5*k); } // mornings are pale and blue before the sun gets into them
  if(MM.live&&MM.sc) E.fogD*=0.6;
  if(MM.live&&MM.sc&&E.mist>0.13) E.mist=0.13+(E.mist-0.13)*0.08; // a thin layer over the canal, never a wall of it
  FXU[0]=FXO.water?1:0; FXU[1]=FXO.ground?(E.season===2?2:1):0; FXU[2]=FXO.wet?FXE.wet:0; FXU[3]=w==='rain'?(FXO.wet?FXE.k:1):0; E.gold=FXO.light?sstep(-0.02,0.07,E.e)*(1-sstep(0.2,0.5,E.e))*(1-E.over):0; }
R_.fxE=FXE; R_.size=()=>GW+'×'+GH;
R_.sunAz=()=>{ const F=frame3(S.x,S.lat,waterLevelAt(S.x),0,S.dir||1), o=F(0,0,0), a=F(1,0,0), b=F(0,1,0), L=E.sunDir; return Math.atan2(L[0]*(b[0]-o[0])+L[2]*(b[2]-o[2]),L[0]*(a[0]-o[0])+L[2]*(a[2]-o[2])); };
// drops from the roof edge while she is wet, and dust turning in the light below deck
function fxBits(){ if(!FXO.on||PUB) return; const inC=inCabinView()&&camMode()!==13, L=dayLum();
  if(FXO.wet&&!inC&&FXE.wet>0.25&&PERI&&!S.foot){ const F=frame3(S.x,boatLat,waterLevelAt(S.x),S.yaw||0,S.dir||1); if(Math.hypot(...[0,2].map(i=>F(0,0,0)[i]-[CX.x,0,CX.z][i]))<30) for(let i=0;i<16;i++){ const p=(animT*(0.5+0.4*hash(i*7))+hash(i*3))%1.6; if(p>1) continue; const a=-3.6+5.8*hash(i*13+Math.floor(animT*(0.5+0.4*hash(i*7))+hash(i*3))), m=i&1?1:-1, h=1.74-1.7*p*p; fx(F(a,m*0.93,h),0.012,L*0.75,L*0.8,L*0.85,0.55*Math.min(1,FXE.wet*1.4)); } }
  if(FXO.cabin&&inC&&E.dayK>0.3&&E.sunVis>0.3&&PERI){ const F=frame3(S.x,boatLat,waterLevelAt(S.x),S.yaw||0,S.dir||1); for(let i=0;i<46;i++){ const q=hash(i*5+1), r=hash(i*11+2), z=hash(i*17+3), a=-2+4.1*((q+animT*0.004*(0.5+r))%1), b=-0.8+1.6*((r+0.06*Math.sin(animT*0.13+i))%1), c=PS.FL+0.4+1.45*((z+animT*0.006*(1-r))%1), tw=0.5+0.5*Math.sin(animT*0.7+i*2.3); fx(F(a,b,c),0.0045,E.sunCol[0]*0.4,E.sunCol[1]*0.36,E.sunCol[2]*0.28,0.22*tw); } } }
// ---- the finishing pass: the frame is drawn to a texture with its depth, then contact shadows, a restrained glow, sun shafts and a gentle grade are laid over it
let PF=null; const VS_PF=`layout(location=0) in vec2 aP; out vec2 v; void main(){ v=aP*0.5+0.5; gl_Position=vec4(aP,0.,1.); }`;
const FS_AO=`#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D uD; uniform vec4 uP; uniform vec2 uPx; // uP: near, far, tan x, tan y
float vz(vec2 u){ float d=textureLod(uD,u,0.).r*2.-1.; return 2.*uP.x*uP.y/(uP.y+uP.x-d*(uP.y-uP.x)); }
vec3 pos(vec2 u){ float z=vz(u); return vec3((u*2.-1.)*uP.zw*z,z); }
void main(){ vec2 v=v+0.5/vec2(textureSize(uD,0)); /* on a depth texel, not between two: a dark band ran across the lower picture */ vec3 p=pos(v); if(p.z>110.){ o=vec4(1.); return; } vec3 a=pos(v+vec2(uPx.x,0.))-p, a2=p-pos(v-vec2(uPx.x,0.)), b=pos(v+vec2(0.,uPx.y))-p, b2=p-pos(v-vec2(0.,uPx.y)); a=abs(a.z)<abs(a2.z)?a:a2; b=abs(b.z)<abs(b2.z)?b:b2; vec3 n=normalize(cross(b,a)); if(n.z>0.) n=-n;
  float R=mix(0.42,1.5,smoothstep(4.,45.,p.z)), rs=clamp(R/(p.z*uP.w*2.),0.004,0.16), an=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(0.06711056,0.00583715))))*6.2832, s=0.; vec2 asp=vec2(uP.w/uP.z,1.);
  for(int i=0;i<11;i++){ float f=(float(i)+0.6)/11., t=an+float(i)*2.39996; vec2 u=v+vec2(cos(t),sin(t))*asp*rs*f; if(u.x<0.||u.x>1.||u.y<0.||u.y>1.) continue; vec3 q=pos(u)-p; float l=length(q); s+=max(dot(q/max(l,1e-4),n)-0.12,0.)*smoothstep(R*1.6,R*0.4,l); }
  o=vec4(mix(clamp(1.-s*0.27,0.,1.),1.,smoothstep(60.,110.,p.z))); }`;
const FS_BL=`#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D uC,uD; uniform vec2 uPx; uniform vec4 uSun; uniform int uMode; // 0 bright parts and shafts, 1 across, 2 down
void main(){ if(uMode==0){ vec3 c=vec3(0.); for(int i=0;i<4;i++) c+=textureLod(uC,v+uPx*vec2(float(i&1)*2.-1.,float(i>>1)*2.-1.),0.).rgb*0.25; float l=max(c.r,max(c.g,c.b)); vec3 b=c*smoothstep(0.80,1.0,l)*0.8; float ray=0.; if(uSun.z>0.001){ vec2 d=(uSun.xy-v)/26.; vec2 p=v; float dc=1.; for(int i=0;i<26;i++){ p+=d; if(p.x<0.||p.x>1.||p.y<0.||p.y>1.) break; ray+=step(0.99999,textureLod(uD,p,0.).r)*dc; dc*=0.955; } ray*=1./14.; float r=length((uSun.xy-v)*vec2(uSun.w,1.)); ray*=uSun.z*smoothstep(1.15,0.05,r); } o=vec4(b,ray); return; }
  vec2 d=uMode==1?vec2(uPx.x,0.):vec2(0.,uPx.y); vec4 s=textureLod(uC,v,0.)*0.227; s+=(textureLod(uC,v+d*1.385,0.)+textureLod(uC,v-d*1.385,0.))*0.316+(textureLod(uC,v+d*3.231,0.)+textureLod(uC,v-d*3.231,0.))*0.0703; o=s; }`;
const FS_PF=`#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D uC,uD,uA,uB; uniform vec4 uP,uK,uSunC,uDof; uniform vec2 uPx,uPa; // uK: contact, glow, gold, night  uDof: focus, strength, edge fade
float vz(vec2 u){ float d=textureLod(uD,u,0.).r*2.-1.; return 2.*uP.x*uP.y/(uP.y+uP.x-d*(uP.y-uP.x)); }
void main(){ vec3 c=textureLod(uC,v,0.).rgb; float z=vz(v);
  if(uDof.y>0.001){ float co=clamp(abs(1./uDof.x-1./z)*uDof.x*uDof.y-0.12,0.,1.)*(z<uDof.x?0.6:1.); if(co>0.02){ vec3 s=c; float w=1.; float an=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(0.0671,0.00584))))*6.2832; for(int i=0;i<18;i++){ float f=sqrt((float(i)+0.5)/18.), t=an+float(i)*2.39996; vec2 u=v+vec2(cos(t),sin(t))*f*co*uPx*uDof.z; float zq=vz(u), k=zq>z-0.6||zq>uDof.x*1.15?1.:0.12; s+=textureLod(uC,u,0.).rgb*k; w+=k; } c=s/w; } }
  if(uK.x>0.){ float a=0., w=0.; for(int i=0;i<9;i++){ vec2 u=v+vec2(float(i%3)-1.,float(i/3)-1.)*uPa*1.2; float k=exp(-abs(vz(u)-z)*6./max(z*0.12,0.4)); a+=textureLod(uA,u,0.).r*k; w+=k; } a=w>0.001?a/w:1.; a=mix(1.,a,uK.x*(1.-smoothstep(18.,70.,z))); c*=mix(vec3(a),vec3(1.),smoothstep(0.72,1.,max(c.r,max(c.g,c.b)))*0.6); }
  vec4 b=textureLod(uB,v,0.); vec3 g=b.rgb*uK.y+uSunC.rgb*b.a*uSunC.w; c=1.-(1.-c)*(1.-clamp(g,0.,1.));
  float l=dot(c,vec3(0.3,0.59,0.11)); c=mix(c,c*c*(3.-2.*c),0.13); c=mix(vec3(l),c,1.04); // a slight curve for depth
  c*=mix(vec3(1.),mix(vec3(0.95,0.98,1.05),vec3(1.05,1.0,0.90),smoothstep(0.15,0.75,l)),uK.z*0.8); c*=mix(vec3(1.),vec3(0.94,0.98,1.08),uK.w*0.7);
  if(uDof.w>0.){ vec2 q=v-0.5; c*=1.-dot(q,q)*0.55*uDof.w; }
  c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-0.5)/255.; o=vec4(c,1.); }`;
function fxTex(w,h,i,f,t,lin){ const x=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,x); gl.texImage2D(gl.TEXTURE_2D,0,i,w,h,0,f,t,null); for(const [p,v] of [[gl.TEXTURE_MIN_FILTER,lin?gl.LINEAR:gl.NEAREST],[gl.TEXTURE_MAG_FILTER,lin?gl.LINEAR:gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D,p,v); return x; }
function fxFree(){ if(!PF||!PF.w) return; for(const t of PF.tx) gl.deleteTexture(t); for(const r of PF.rb) gl.deleteRenderbuffer(r); for(const f of PF.fb) gl.deleteFramebuffer(f); PF.w=0; }
function fxTargets(){ if(PF.w===GW&&PF.h===GH) return; fxFree(); gl.activeTexture(gl.TEXTURE0); const T=(w,h,i,f,t,l)=>{ const x=fxTex(w,h,i,f,t,l); PF.tx.push(x); return x; }, FB=(c,d)=>{ const b=gl.createFramebuffer(); PF.fb.push(b); gl.bindFramebuffer(gl.FRAMEBUFFER,b); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,c,0); if(d) gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,d,0); return b; }; PF.tx=[]; PF.fb=[]; PF.rb=[];
  const n=Math.min(4,gl.getParameter(gl.MAX_SAMPLES)); PF.ms=gl.createFramebuffer(); PF.fb.push(PF.ms); gl.bindFramebuffer(gl.FRAMEBUFFER,PF.ms); for(const [a,f] of [[gl.COLOR_ATTACHMENT0,gl.RGBA8],[gl.DEPTH_ATTACHMENT,gl.DEPTH_COMPONENT24]]){ const r=gl.createRenderbuffer(); PF.rb.push(r); gl.bindRenderbuffer(gl.RENDERBUFFER,r); gl.renderbufferStorageMultisample(gl.RENDERBUFFER,n,f,GW,GH); gl.framebufferRenderbuffer(gl.FRAMEBUFFER,a,gl.RENDERBUFFER,r); }
  PF.c=T(GW,GH,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,true); PF.d=T(GW,GH,gl.DEPTH_COMPONENT24,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,false); PF.rs=FB(PF.c,PF.d);
  PF.aw=Math.max(2,GW>>1); PF.ah=Math.max(2,GH>>1); PF.a=T(PF.aw,PF.ah,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,true); PF.af=FB(PF.a); PF.bw=Math.max(2,GW>>2); PF.bh=Math.max(2,GH>>2); PF.b=[0,1].map(()=>T(PF.bw,PF.bh,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,true)); PF.bf=PF.b.map(t=>FB(t));
  gl.bindFramebuffer(gl.FRAMEBUFFER,PF.rs); const a=gl.checkFramebufferStatus(gl.FRAMEBUFFER); gl.bindFramebuffer(gl.FRAMEBUFFER,PF.ms); const b=gl.checkFramebufferStatus(gl.FRAMEBUFFER); gl.bindFramebuffer(gl.FRAMEBUFFER,null); if(a!==gl.FRAMEBUFFER_COMPLETE||b!==gl.FRAMEBUFFER_COMPLETE) throw new Error('fx target'); PF.w=GW; PF.h=GH; }
// where the main view is drawn: the finishing target, or straight to the screen as before
function fxView(){ PFon=false; if(!FXO.on||!FXO.post||(PF&&PF.bad)||PUB||quality<0.6||(S.gq===0)){ if(PF&&PF.w&&!(FXO.on&&FXO.post)) fxFree(); return null; }
  try{ if(!PF) PF={w:0,ao:prog(VS_PF,FS_AO),bl:prog(VS_PF,FS_BL),pf:prog(VS_PF,FS_PF)}; fxTargets(); PFon=true; return PF.ms; }catch(e){ console.warn('finishing pass off',e); if(PF) PF.bad=1; else PF={bad:1,w:0}; gl.bindFramebuffer(gl.FRAMEBUFFER,null); return null; } }
let PFon=false;
function fxFinish(nr,fr){ if(!PFon) return; const tx=(W/2)/CX.f, ty=(H/2)/CX.f, bind=(u,t,n)=>{ gl.activeTexture(gl.TEXTURE0+n); gl.bindTexture(gl.TEXTURE_2D,t); gl.uniform1i(u,n); }, go=()=>{ gl.bindVertexArray(skyVAO); gl.drawArrays(gl.TRIANGLES,0,3); };
  gl.bindFramebuffer(gl.READ_FRAMEBUFFER,PF.ms); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,PF.rs); gl.blitFramebuffer(0,0,GW,GH,0,0,GW,GH,gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT,gl.NEAREST); try{ gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER,[gl.COLOR_ATTACHMENT0,gl.DEPTH_ATTACHMENT]); }catch(e){}
  gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.depthMask(false); let P=PF.ao, u=P.u; gl.bindFramebuffer(gl.FRAMEBUFFER,PF.af); gl.viewport(0,0,PF.aw,PF.ah); gl.useProgram(P.p); bind(u.uD,PF.d,0); gl.uniform4f(u.uP,nr,fr,tx,ty); gl.uniform2f(u.uPx,1/GW,1/GH); go();
  // the sun's place on the screen, for the shafts
  let sx=0,sy=0,sk=0; { const L=E.sunDir, zc=L[0]*CX.fx+L[1]*CX.fy+L[2]*CX.fz; if(zc>0.1&&E.sunVis>0.05&&E.e>-0.02&&!camIn&&!inCabinView()){ sx=0.5+0.5*(L[0]*CX.rx+L[2]*CX.rz)/zc/tx; sy=0.5+0.5*(L[0]*CX.ux+L[1]*CX.uy+L[2]*CX.uz)/zc/ty; const m=Math.max(Math.abs(sx-0.5),Math.abs(sy-0.5)); sk=(1-sstep(0.55,1.1,m))*E.sunVis*(0.16+0.5*(E.gold||0)+0.5*Math.min(1,E.mist)); } }
  P=PF.bl; u=P.u; gl.useProgram(P.p); gl.viewport(0,0,PF.bw,PF.bh); for(const m of [0,1,2]){ gl.bindFramebuffer(gl.FRAMEBUFFER,PF.bf[m===1?1:0]); gl.uniform1i(u.uMode,m); bind(u.uC,m===0?PF.c:PF.b[m===1?0:1],0); bind(u.uD,PF.d,1); if(m===0) gl.uniform2f(u.uPx,1/GW,1/GH); else gl.uniform2f(u.uPx,1.6/PF.bw,1.6/PF.bh); gl.uniform4f(u.uSun,sx,sy,sk,tx/ty); go(); }
  P=PF.pf; u=P.u; gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,GW,GH); gl.useProgram(P.p); bind(u.uC,PF.c,0); bind(u.uD,PF.d,1); bind(u.uA,PF.a,2); bind(u.uB,PF.b[0],3); gl.uniform4f(u.uP,nr,fr,tx,ty); gl.uniform2f(u.uPx,1/GW,1/GH); gl.uniform2f(u.uPa,1/PF.aw,1/PF.ah);
  gl.uniform4f(u.uK,0.9*(1-0.75*Math.min(1,E.mist*1.6)),0.42,E.gold||0,E.night*(inCabinView()?0:1)); const sc=E.sunCol, sm=Math.max(sc[0],sc[1],sc[2],0.001); gl.uniform4f(u.uSunC,sc[0]/sm,sc[1]/sm,sc[2]/sm,0.55); gl.uniform4f(u.uDof,FXCAM.focus||10,FXCAM.dof||0,GH/170,FXCAM.cine||0); go();
  gl.activeTexture(gl.TEXTURE0); gl.bindVertexArray(null); gl.depthMask(true); gl.enable(gl.DEPTH_TEST); PFon=false; }
//</FXGL>
