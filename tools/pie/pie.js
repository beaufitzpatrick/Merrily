//<PIE>
// ---------- "A pie at Burscough", spoken (Beau, 2026-12-30) ----------
// Figaro and Arthur speak their lines, Hattie narrates, and Figaro reads Eleanor's three letters aloud. The words on screen are unchanged (el.js).
// The table talk runs on by itself as each line ends; the button still moves it along. With voices off, everything works as it did before.
const PIE_VO={/*PIE_VO*/}, PIE_LEN=/*PIE_LEN*/0, PIE={n:0,k:'',t0:0};
for(const k in PIE_VO) VOX_DUR[voxKey(k[0]==='s'?EL_SCENE[+k[1]][0]:'F','pie:'+k)]=[PIE_VO[k][0],'y',PIE_VO[k][1],PIE_VO[k][2]];
VOX_PK.y=PIE_LEN;
// fetched only as Burscough comes near and the pie is still to be had
function pieLoad(){ if(VX.pk.y||PG==='f') return; PIE.t0=performance.now(); const p=VX.pk.y={buf:null}; fetch('audio/pie1.mp3').then(r=>r.ok?r.arrayBuffer():null).then(b=>{ if(b) p.buf=b; else p.no=1; }).catch(()=>{ p.no=1; }); }
function pieStop(){ PIE.n++; if(PIE.k){ PIE.k=''; voxStop(); } }
// say these recordings one after another, then call end; a line with no recording stops the run and leaves the button to do it
function pieSay(ks,end){ pieStop(); const n=PIE.n; let i=0; const next=()=>{ if(PIE.n!==n) return; const k=ks[i++]; if(!k){ PIE.k=''; pieBtn(); if(end) end(); return; }
    PIE.k=k; if(!voxSay(k[0]==='s'?EL_SCENE[+k[1]][0]:'F','pie:'+k,()=>{ if(PIE.n===n) setTimeout(next,380); })) PIE.k=''; }; next(); pieBtn(); return !!PIE.k; }
function pieLine(){ const E=elSt(); pieSay(['s'+E.step],()=>{ if(E.step<EL_SCENE.length-1){ E.step++; elLines(); pieLine(); } }); }
// a small button on each letter: stop him, or have him read it again
function pieBtn(){ const b=document.getElementById('pieB'); if(!b) return; b.textContent=PIE.k?'Stop reading':'Read it aloud'; b.style.display=voxOn()&&VX.pk.y&&VX.pk.y.buf?'block':'none'; }
{ const _l=elLetter; elLetter=function(n){ _l(n); const s=document.querySelector('#modalCard .sub'); if(!s) return; const b=document.createElement('button'); b.id='pieB'; b.style.cssText='display:block;margin-top:8px';
    b.onclick=()=>{ if(PIE.k){ pieStop(); pieBtn(); } else pieSay(['l'+(n+1)]); }; s.appendChild(b); pieBtn(); }; }
{ const _o=elOffer; elOffer=function(){ _o(); const p=elBurs(); pieSay(['o1','o2',p&&p.id==='bsj'?'o3_bsj':'o3_bur']); }; }
{ const _a=elAct; elAct=function(a,b,c){ const pick=a==='lot'||a==='house'; if(!pick) pieStop(); const E=elSt(), last=a==='next'&&E.step>=EL_SCENE.length-1; const r=_a(a,b,c); if(pick||!elModalOpen()||modalKind!=='el') return r;
    if(a==='pie'||(a==='next'&&!last)) pieLine(); else if(last) pieSay(['l1']); else if(a==='letter') pieSay(['l'+(b+1)]); else if(a==='sign'&&E.st===2) pieSay(['e1','e2','e3','e4','e5']); return r; }; window.elAct=elAct; }
{ const _c=closeModal; closeModal=function(){ if(modalKind==='el') pieStop(); return _c.apply(this,arguments); }; const _m=openModal; openModal=function(h,k){ if(k!=='el') pieStop(); return _m.apply(this,arguments); }; }
// one voice at a time: he waits for a lesson, a chapter, the Maiden Voyage or a line of chatter to finish before he insists on the pie
{ const _t=elTick; elTick=function(){ if(!S||S.T==null) return; if(elSt().st<2&&PG!=='f'){ const p=elBurs(); if(voxOn()&&PLACES.some(o=>(o.id==='bur'||o.id==='bsj')&&Math.abs(S.x-o.x)<3000)) pieLoad();
      if(p&&(lsnQuiet()||maidenOn()||VX.speaking||(voxOn()&&VX.pk.y&&!VX.pk.y.buf&&!VX.pk.y.no&&performance.now()-PIE.t0<8000))) return; }
    return _t(); }; }
//</PIE>
