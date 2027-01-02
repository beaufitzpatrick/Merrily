//<WAY>
// ---------- the way from Skipton (Beau, 2026-12-24) ----------
// The main page begins the journey at Skipton, on the joined-up canal. Either way is open: Leeds if you fancy it, but the way to
// the Lancaster Canal is towards Liverpool, and Figaro says so once the game has started.
// HOMEF (set beside CRUISE): this browser's joined-up journey is the one from Skipton. HOMEJ: and the page is on its first map.
const WAY_X={/*WAY_LINES*/};
const WAY_VO={/*WAY_VO*/};
for(const k in WAY_X){ const [w,t]=WAY_X[k], v=WAY_VO[k]; if(v) VOX_DUR[voxKey(w,t)]=[v[0],'w',v[1],v[2]]; }
VOX_PK.w=/*WAY_LEN*/0;
VX.pk.w={buf:null}; if(PG!=='f') fetch('audio/way3.mp3').then(r=>r.ok?r.arrayBuffer():null).then(b=>{ VX.pk.w.buf=b; }).catch(()=>{});
function waySay(...ks){ for(const k of ks) DUO.q.push({w:WAY_X[k][0],t:WAY_X[k][1]}); }
function waySt(){ return S.cruise.way||(S.cruise.way={}); }

// starting it
function wayBegin(){ try{ const old=localStorage.getItem(CRZ.key); if(old) localStorage.setItem(CRZ.key+'-before-skipton',old); }catch(e){}
  if(HOMEJ) return landAct('new');
  try{ localStorage.setItem('slowwater-world','ll'); localStorage.setItem('slowwater-llstart','ski'); localStorage.setItem('merrily-cruise','1'); localStorage.setItem('merrily-home','1'); sessionStorage.setItem('merrily-launch','1'); }catch(e){}
  window.name='sw:ll|b:'+BOATK; location.reload(); }
function wayHas(){ try{ return !!localStorage.getItem(CRZ.key); }catch(e){ return false; } }
// leaving for the main page, or opening any journey, ends a half-finished talk: the song stops there, so the talk must too
function wayReset(){ MVS.st=0; window.voxCap=0; try{ LSN.teaSoon=0; }catch(e){} try{ voxStop(); DUO.q.length=0; DUO.cur=null; if(DUO.el) DUO.el.classList.remove('on'); }catch(e){} }
if(typeof lsnBreath==='function'){ const _lb=lsnBreath; lsnBreath=function(p){ return !document.body.classList.contains('playing')||_lb(p); }; } // and no lesson or Cream Tea opens over the main page
// Beau, 2026-12-24: "the scone conversation should not happen until after the maiden voyage ashes conversation has played". While Merrily is still tied up
// at Skipton on a new journey neither it nor a lesson may start, however long he waits; from the cast-off lsnBreath holds them until the song and the talk are over.
function wayBefore(){ try{ return !!(S&&S.cruise&&S.cruise.home&&S.moored&&!waySt().off); }catch(e){ return false; } }
{ const _tf=teaFrame; teaFrame=function(dt){ if(!TEA.on&&wayBefore()){ TEA.wait=0; return; } return _tf(dt); }; }
if(typeof lsnFrame==='function'){ const _lf=lsnFrame; lsnFrame=function(dt){ if(wayBefore()&&!LSN.on&&!LSN.ask) return; return _lf(dt); }; }
{ const _ls=landShow; landShow=function(){ wayReset(); return _ls.apply(this,arguments); }; const _cg=contGame; contGame=function(v){ if(v) wayReset(); return _cg.apply(this,arguments); }; }
{ const _la=landAct; landAct=function(a,g){
    if(a==='home'||a==='new'||a==='launch') wayReset();
    if(a==='home') return wayBegin();
    if(PG!=='f'&&(a==='launch'||a==='map')){ const k=a==='map'?g:LP.map, mp=MAPS.find(x=>x.key===k);
      if(mp&&mp.key==='ll-ski'){ if(a==='launch'&&LP.season==null) return; return wayBegin(); }
      if(mp&&mp.key!=='l3'){ if(HOMEF&&mp.key==='cruise'){ try{ localStorage.setItem('merrily-season',String(LP.season)); localStorage.setItem('merrily-cruise','1'); localStorage.removeItem('merrily-home'); localStorage.setItem('slowwater-world','ll'); localStorage.setItem('slowwater-llstart','liv'); if(a==='launch') sessionStorage.setItem('merrily-launch','1'); }catch(e){} window.name='sw:ll|b:'+BOATK; location.reload(); return; }
        try{ localStorage.removeItem('merrily-home'); }catch(e){} } }
    return _la(a,g); }; }
{ const _mn=mapNow; mapNow=function(){ return HOMEF?MAPS.find(x=>x.key==='ll-ski'):_mn(); }; }

// the choice card: it only points the bow while she is still tied up; nothing stops you turning round later
function wayCard(on){ let el=document.getElementById('wayC'); if(!on){ if(el) el.style.display='none'; return; }
  if(!el){ el=document.createElement('div'); el.id='wayC'; el.innerHTML='<span>Which way from Skipton?</span><button data-w="w"><b>West, towards Liverpool</b><i>The way to the Lancaster Canal</i></button><button data-w="e"><b>East, to Leeds</b><i>29 miles, where the canal ends</i></button>';
    const st=document.createElement('style'); st.textContent='#wayC{position:fixed;left:50%;top:172px;transform:translateX(-50%);z-index:31;display:none;align-items:stretch;justify-content:center;flex-wrap:wrap;gap:8px;max-width:min(450px,92vw);padding:10px 14px;border-radius:14px;background:rgba(20,26,24,.92);border:1px solid #a8743a;color:#f2e6c8;font:15px Georgia,serif}#wayC span{flex-basis:100%;text-align:center}#wayC button{font:15px Georgia,serif;padding:8px 14px;border-radius:10px;border:1px solid #a8743a;background:#2a322e;color:#f2e6c8;cursor:pointer;text-align:center}#wayC button:first-of-type{background:#f3d58a;color:#1a1f24}#wayC button:hover,#wayC button:focus-visible{outline:2px solid #f2e6c8}#wayC b{display:block;font-weight:normal}#wayC i{display:block;font-size:12px;opacity:.8;font-style:normal}body:not(.playing) #wayC,body.photo #wayC{display:none!important}';
    document.head.appendChild(st); document.body.appendChild(el); el.addEventListener('click',e=>{ const b=e.target.closest('button'); if(b) wayPick(b.dataset.w==='e'?1:-1); }); }
  if(el.style.display!=='flex') el.style.display='flex'; }
function wayPick(d){ if(!S||!S.cruise||!S.moored) return; const W=waySt(); W.pick=d; wayCard(false);
  if(S.dir!==d){ S.dir=d; S.yaw=0; } DUO.q.length=0; voxStop(); DUO.cur=null; if(DUO.el) DUO.el.classList.remove('on');
  if(!SKIPDUO()) waySay(...(d<0?['f5']:['a3','f6']));
  log(d<0?'Merrily is pointing west, towards Liverpool and the turn for the Lancaster Canal. Press M to cast off.':'Merrily is pointing east, towards Leeds. The Lancaster Canal is the other way, and you can turn round whenever you like. Press M to cast off.','good'); lastPanel=''; updateHUD(true); }
// Which tarn it is stays a mystery for the whole game (Beau, 2026-12-24): the player never sees the photo and nobody names it here.
// setting off for the first time (Beau's exchange, 2026-12-24): it starts just as the song does. Anything left of Figaro's directions follows it.
function waySetOff(){ if(SKIPDUO()) return; const mine=new Set(['f1','a1','f2','f3','a2','f4'].map(k=>WAY_X[k][1])), rest=DUO.q.filter(q=>mine.has(q.t)); if(DUO.cur&&mine.has(DUO.cur.t)) rest.unshift(DUO.cur);
  voxStop(); DUO.q.length=0; DUO.cur=null; if(DUO.el) DUO.el.classList.remove('on'); DUO.gapT=1.4; window.voxCap=0.28; waySay('s1','s2','s3','s8','s9'); DUO.q.push({w:'N',t:WAY_X.s12[1],ph:1}); waySay('s10','s11','s4','s5','s6','s7'); DUO.q.push(...rest); }
// the moment he presses Cast off (Beau, 2026-12-24: "When i press cast off, that's when Maiden voyage should start"); wayFrame calls it too, for any other way of setting off
function wayOff(){ if(!S||!S.cruise||!S.cruise.home||S.moored) return; const W=waySt(); if(W.off) return; W.off=1;
  if(WORLD==='ll'&&Math.abs(MI(S.x)-97.85)<1.5){ Object.assign(MVS,{st:1,t:0,heard:0,over:0}); window.voxCap=0.28; maidenPlay(); } }
{ const _a=act; act=function(a,g){ const q=a==='castoff'?DUO.q.slice():null, r=_a(a,g); if(q) try{ wayOff(); if(MVS.st===1) DUO.q=DUO.q.filter(x=>q.includes(x)); }catch(e){} return r; }; } // no ordinary cast-off chatter before the talk
function wayFrame(dt){ if(DUO.cur&&DUO.cur.ph&&!DUO.cur.shown){ DUO.cur.shown=1; try{ arthGest('reach',null,6,true); }catch(e){} const d=voxSay('N',DUO.cur.t); if(d) DUO.curT=Math.max(DUO.curT,d+0.35); } // Hattie narrates it (Beau, 2026-12-24)
  if(window.voxCap&&!MVS.st&&!DUO.q.length&&!DUO.cur) window.voxCap=0;
  if(!S||!S.cruise||!S.cruise.home||!document.body.classList.contains('playing')) return wayCard(false); const W=waySt();
  const busy=njOn()||!!S.foot||!!S.inside||!!S.zz||!!SCENE||!!LSN.on||!!LSN.ask||!!VX.ch, idle=!DUO.q.length&&!DUO.cur;
  if(!W.said){ if(!busy&&idle){ W.t=(W.t||0)+dt; if(W.t>1.2){ W.said=1; if(!SKIPDUO()) waySay('f1','a1','f2','f3','a2','f4'); } } else W.t=0; }
  if(!S.moored&&!W.pick) W.pick=S.dir; // cast off without choosing: the bow has chosen
  wayCard(!!W.said&&!W.pick&&S.moored&&!busy&&DUO.q.length<=2);
  wayOff();
  maidenStep(dt);
  if(WORLD!=='ll'||S.moored||busy||maidenOn()||SKIPDUO()||!idle) return; const m=MI(S.x), go=Math.abs(S.speed)>0.4;
  if(!W.east&&go&&S.dir>0&&m>98.9&&m<125){ W.east=1; waySay('f7','a4','f8'); log('This is the way to Leeds. The Lancaster Canal is the other way, towards Liverpool.'); } }
// "Maiden Voyage" (Beau's song, 2026-12-24): plays the first time they set off from Skipton in each new journey, once.
// It goes through the game's own music player, so the music switch works on it and the next piece follows when it ends.
const MAIDEN='audio/maiden-voyage.mp3';
// The song and the ashes conversation are one event (Beau, 2026-12-24: "when this dialogue starts, so should Maiden Voyage"), at the first cast-off of every new journey
// from Skipton and never again in that journey (S.cruise.way.off). It was once per browser at first, which left him without it on each new try.
// The talk waits until the song is really sounding; if the song drops out during the talk, or the music is switched on, it starts again.
const MVS={st:0,t:0,re:0,heard:0,over:0,pre:null};
const maidenCan=()=>PG!=='f'&&gmWanted()&&GM.on;
function maidenStep(dt){
  if(!MVS.st){ if(S.moored&&!MVS.pre&&!waySt().off&&maidenCan()){ MVS.pre=new Audio(); MVS.pre.preload='auto'; MVS.pre.src=MAIDEN; } return; } // fetched while still moored, so it starts at once
  if(!TEAP.im[1]&&MVS.t>20) teaPLoad(); MVS.t+=dt; waySt().br=0; const on=maidenReal(), a=GM.a; // br: lessons count their quiet minutes from the end of this
  if(on&&a.currentTime>0) MVS.heard=Math.max(MVS.heard,a.currentTime);
  if(a&&a.ended&&(a.getAttribute('src')||'').endsWith(MAIDEN)) MVS.over=1;
  const again=()=>{ if(maidenCan()&&!on&&!MVS.over&&performance.now()-MVS.re>5000) maidenPlay(); };
  if(MVS.st===1){ if(MVS.heard||!maidenCan()||MVS.t>12){ waySetOff(); MVS.st=2; } else again(); return; }
  const mine=q=>!!q&&WAY_SET.has(q.t);
  if(mine(DUO.cur)||DUO.q.some(mine)) return again();
  MVS.st=0; }
const WAY_SET=new Set(Object.keys(WAY_X).filter(k=>k[0]==='s').map(k=>WAY_X[k][1]));
function maidenOn(){ return MVS.st===1||maidenReal(); } // from the press of Cast off, so nothing slips in while the song loads
function maidenReal(){ const a=GM.a; return !!(GM.on&&a&&!a.paused&&!a.ended&&(a.getAttribute('src')||'').endsWith(MAIDEN)); }
function maidenPlay(){ if(!maidenCan()) return false; MVS.re=performance.now();
  const go=()=>{ if(!GM.on) return; GM.q.unshift(MAIDEN); gmNext(); const a=GM.a; clearInterval(a._f); a.volume=VX.speaking?(window.voxCap||0.16):0.55; if(VX.speaking) VX.duck.set(a,0.55); a.addEventListener('ended',()=>{ MVS.over=1; },{once:true}); }; // once it has ended it is not started again, even if the page was hidden at the time
  clearTimeout(GM.timer); const a=GM.a; // the song begins at once, and whatever was playing fades away under it
  if(a&&!a.paused){ clearInterval(a._f); VX.duck.delete(a); GM.a=null; const v=a.volume; let n=10; a._f=setInterval(()=>{ n--; a.volume=Math.max(0,v*n/10); if(n<=0){ clearInterval(a._f); a.pause(); } },80); }
  go(); return true; }
{ const _dt=duoTalk; duoTalk=function(ev,ctx,force){ if(!force&&maidenOn()) return false; return _dt(ev,ctx,force); }; } // no idle chatter over the song
{ const _df=duoFrame; duoFrame=function(dt){ _df(dt); try{ wayFrame(dt); }catch(e){} }; }
// coming west to Lathom Junction, the turn for the Lancaster Canal is already chosen; the banner still offers the main line
{ const _cb=crzBanner; crzBanner=function(k){ if(k==='lathom'&&S&&S.cruise&&S.cruise.home&&S.dir<0&&!waySt().turn){ waySt().turn=1; S.cruise.branch=true; if(!SKIPDUO()) waySay('f9'); log('Lathom Junction ahead: Figaro means to turn up the Rufford Branch, the way to the Lancaster Canal. Choose the main line if you would rather carry on to Liverpool.','big'); } return _cb(k); }; }
// Beau's nine pictures behind the scone conversation (2026-12-24: "Use the ones which are appropriate. Fade into the conversation"): the first one fades up out of
// the game before anyone speaks, they cross-fade as the talk goes on, and the last fades back to the canal. If they cannot be fetched the plain card is used as before.
// Not on Level 2: he is in his office suit in every one of them.
const TEAP={im:{},t:[],el:null,k:0,last:0}, TEAP_SEQ=[[9],[8],[5],[8],[9],[1],[5],[4],[8],[[0,6],[2700,2],[4850,3],[7100,7]],[1],[4]]; // the ninth line shows each score as he says it (ms into the recording)
const teaPic=n=>'art/tea/pre'+n+'.webp', teaPOn=()=>PG!=='f'&&WORLD!=='lt';
function teaPLoad(){ if(!teaPOn()) return; for(let n=1;n<10;n++) if(!TEAP.im[n]){ const m=TEAP.im[n]=new Image(); m.onerror=()=>{ m.bad=1; }; m.src=teaPic(n); } }
const teaPOk=n=>{ const m=TEAP.im[n]; return !!(m&&!m.bad&&m.complete&&m.naturalWidth); };
function teaPShow(n){ if(!TEAP.el||TEAP.last===n||!teaPOk(n)) return; TEAP.last=n; const L=TEAP.el.children, a=L[TEAP.k^=1], b=L[TEAP.k^1]; a.style.backgroundImage=`url(${teaPic(n)})`; a.classList.remove('go'); void a.offsetWidth; a.classList.add('go','on'); a.style.zIndex=1; b.style.zIndex=0; clearTimeout(TEAP.off); TEAP.off=setTimeout(()=>b.classList.remove('on'),950); }
function teaPLine(i){ TEAP.t.forEach(clearTimeout); TEAP.t=[]; for(const q of TEAP_SEQ[i]||[]){ const [ms,n]=Array.isArray(q)?q:[0,q]; if(ms) TEAP.t.push(setTimeout(()=>teaPShow(n),ms)); else teaPShow(n); } }
function teaPEnd(){ TEAP.t.forEach(clearTimeout); TEAP.t=[]; clearTimeout(TEAP.off); const el=TEAP.el; if(!el) return; TEAP.el=null; el.classList.remove('in'); document.body.classList.remove('teap'); setTimeout(()=>el.remove(),1300); }
{ const _ts=teaScene; teaScene=function(key,n,end){ if(key!=='pre'||!teaPOn()) return _ts(key,n,end); teaPack(); teaPLoad(); for(const k in keys) keys[k]=0; S.ffwd=1;
    const d=TEA.on={k:'scene',line(){},end(){ teaClose(); if(end) end(); }}, t0=performance.now();
    const wait=()=>{ if(TEA.on!==d) return; const ok=teaPOk(9); if(!ok&&!TEAP.im[9].bad&&performance.now()-t0<2500) return void setTimeout(wait,80); if(!ok) return _ts(key,n,end);
      teaPEnd(); const el=TEAP.el=document.createElement('div'); el.id='teaP'; el.innerHTML='<i></i><i></i>'; el.addEventListener('click',e=>{ e.stopPropagation(); if(TEA.on&&TEA.on.line) TEA.on.line(); }); document.body.appendChild(el); document.body.classList.add('teap'); TEAP.last=0; teaPShow(9); void el.offsetWidth; el.classList.add('in');
      setTimeout(()=>{ if(TEA.on===d) _ts(key,n,end); },1500); }; wait(); };
  const _tv=teaVoice; teaVoice=function(k,f){ const m=TEAP.el&&/^pre(\d+)$/.exec(k); if(m) teaPLine(+m[1]); return _tv(k,f); };
  const _tc=teaClose; teaClose=function(){ teaPEnd(); return _tc(); };
  const st=document.createElement('style'); st.textContent='#teaP{position:fixed;inset:0;z-index:8999;overflow:hidden;opacity:0;transition:opacity 1.2s ease;pointer-events:none}#teaP.in{opacity:1;pointer-events:auto}#teaP i{position:absolute;inset:0;background:center 30%/cover no-repeat;opacity:0;transition:none}#teaP i.on{opacity:1}#teaP i.go{animation:teapz 14s ease-out both,teapf .9s ease both}@keyframes teapz{from{transform:scale(1)}to{transform:scale(1.05)}}@keyframes teapf{from{opacity:0}to{opacity:1}}body.teap #tea.scene{background:none;padding-bottom:3vh}body.teap #tea.scene .pl{display:none}body.teap #tea.scene .tc{padding:14px 24px 12px;background:rgba(245,236,216,.94)}body.teap #tea.scene p{min-height:0;margin-top:0}body.teap #tea.scene footer{margin-top:8px}@media(prefers-reduced-motion:reduce){#teaP i.go{animation:teapf .9s ease both}}'; document.head.appendChild(st); }
// on the main page's soundtrack list too (Beau, 2026-12-24), in story order: after the song of leaving the office
if(!ST_TRACKS.some(t=>t.f==='maiden-voyage.mp3')) ST_TRACKS.splice(ST_TRACKS.findIndex(t=>t.f==='fell-journey-1.mp3')+1,0,{f:'maiden-voyage.mp3',n:'Maiden Voyage',w:'Setting off from Skipton'});
//</WAY>
