// ---- the mirror in the lakes and the tarn (2026-12-31): the whole valley was drawn a second time, upside down, whenever any water lay within 4 km, even behind the camera or behind a hill. Now only when the water can be seen.
const MIR={q:null,pend:false,vis:true,w:null,on:false,p:[0,0,0,0,0]};
function mirOn(vp,w,x,y,z){ const PL=frustumPlanes(vp); if(!PL.every(p=>p[0]*(p[0]>0?w.x1:w.x0)+p[1]*(w.lev+(p[1]>0?0.5:-0.5))+p[2]*(p[2]>0?w.z1:w.z0)+p[3]>=0)) return false;
  /* the graphics card says, a frame or two later, whether any of the water showed; after a jump or a quick turn it is taken to show until known */
  const o=MIR.p, jump=Math.hypot(x-o[0],y-o[1],z-o[2])>3||CX.fx*o[3]+CX.fz*o[4]<Math.hypot(CX.fx,CX.fz)*0.985; if(MIR.w!==w||jump){ MIR.w=w; MIR.vis=true; MIR.stale=MIR.pend; const h=Math.hypot(CX.fx,CX.fz)||1; MIR.p=[x,y,z,CX.fx/h,CX.fz/h]; }
  if(MIR.pend&&gl.getQueryParameter(MIR.q,gl.QUERY_RESULT_AVAILABLE)){ const r=!!gl.getQueryParameter(MIR.q,gl.QUERY_RESULT); MIR.pend=false; if(MIR.stale) MIR.stale=false; else MIR.vis=r; } return MIR.vis; }
function mirBeg(on){ if(!on||MIR.pend) return; if(!MIR.q) MIR.q=gl.createQuery(); gl.beginQuery(gl.ANY_SAMPLES_PASSED,MIR.q); MIR.on=true; }
function mirEnd(){ if(MIR.on){ gl.endQuery(gl.ANY_SAMPLES_PASSED); MIR.on=false; MIR.pend=true; } }
R_.mir=MIR;
