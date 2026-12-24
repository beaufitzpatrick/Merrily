//<LOOK>
// Arthur's look along the journey (Beau, 2026-12-24): "i want Arthur to look different. In a jacket where he came from the office and by the time he gets to Level 2, the lancaster Canal, he looks different."
// 0 the charcoal office suit of the prologue pictures, clean-shaven and bareheaded; 1 jacket and tie gone, sleeves rolled, beard coming in; 2 Beau's Arthur: full beard, beret, scarf and the Merrily waistcoat (Level 2 and on).
// He never changes in plain sight: a new look waits until he has slept, been below or in a pub, a bridge camera cuts away, or a map loads.
const ALK={now:-1,T:['asuit','amid'],asked:{},MID:72};   // MID: the mile, about Burnley, from which the jacket stays below
function alkWant(){ if(PG==='f'||(typeof L3!=='undefined'&&L3.on)||WORLD==='lt') return 2; if(!S) return 0; const k=S.cruise||S; if(k.alk==null) k.alk=0; if(WORLD==='ll'&&k.alk<1&&(S.x-X0_ALK())<=0) k.alk=1; return k.alk; }
function X0_ALK(){ return XM(ALK.MID); }
function alkHidden(){ return !!(S&&(S.inside||S.zz||(typeof PUB!=='undefined'&&PUB))); }
function alkFetch(i){ const n=ALK.T[i]; if(!n||ALK.asked[n]) return; ALK.asked[n]=1; meshFetch(n,'art/arthur-'+n.slice(1)+'-mesh.png','art/arthur-'+n.slice(1)+'-tex.webp'); }
function alkTry(ok){ const w=alkWant(); if(w===ALK.now) return; alkFetch(w); if(!ok||!(w>1||GLR.meshOk(ALK.T[w]))) return; const first=ALK.now<0; ALK.now=w;
  if(!first&&w===1) try{ log('Arthur has left his jacket and tie on the hook below, and rolled up his sleeves. He has not shaved since Skipton.'); }catch(e){} }
function alkMesh(cx,cz){ if(WORLD==='lt'&&S&&S.cruise) S.cruise.alk=2;
  alkTry(ALK.now<0||alkHidden()||(ALK.cx!=null&&Math.hypot(cx-ALK.cx,cz-ALK.cz)>12));
  ALK.cx=cx; ALK.cz=cz; if(ALK.now<0){ if(!ALK.t0) ALK.t0=Date.now(); return Date.now()-ALK.t0<20000?'':'art'; }   /* his suit is still on its way from the server: better no Arthur for a moment than the wrong one */
  return ALK.now>1?'art':ALK.T[ALK.now]; }
if(typeof window!=='undefined'&&PG!=='f'&&WORLD!=='lt') setTimeout(()=>alkFetch(S?alkWant():0),600);
if(typeof window!=='undefined') setInterval(()=>{ if(ALK.now>=0&&alkHidden()) alkTry(true); },250);   // he is not drawn while below, asleep or in the pub, so the change is made from here
//</LOOK>
