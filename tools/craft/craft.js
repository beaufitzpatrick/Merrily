//<CRAFT> Boatcraft (2026-12-24): what Figaro has taught starts to matter. Until a lesson is taught he quietly does that job himself.
// Every slip follows one nudge from Figaro, costs time, credits or a repair, and can always be put right. The jobs themselves are duty lists, scored towards a Cream Tea (below).
// State: S.crf = {g:{lesson:day last done well}, x:{lesson:slips}, off, ...}. Lesson numbers are those of LSN_DATA.
const CRF={
 1:{t:'Close up behind you',d:'Shut the gates and drop the paddles before you leave a lock.',c:'Leave a paddle up and the water above runs away. You crawl along in the shallows until it fills again.'},
 3:{t:'Empty the cassette in time',d:'Get to an Elsan point before the cassette is full.',c:'A full cassette spills. Two hours on your knees with a bucket.'},
 4:{t:'Clamp the weed hatch',d:'Seat the lid and clamp it before the engine pushes again.',c:'With the lid loose the propeller throws the canal into the engine room.'},
 5:{t:'Creep up to swing bridges',d:'Come in at 2 mph or less until the bridge is clear.',c:'Rush it and you clip the bridge. Paint, pride and a repair.'},
 7:{t:'Fill up before the tap coughs',d:'Top up the water while there is still some in the tank.',c:'Run dry and the pump sucks air. An hour bleeding the pipes.'},
 8:{t:'Morning engine checks',d:'Boards up for five minutes before you cast off.',c:'She squeals first, then runs hot. On the third morning missed, the belt goes.'},
 9:{t:'Lamp and horn at the tunnel',d:'Lamp on and one long note before you go in.',c:'Go in silent and you meet somebody coming out. One of you has to back up, and it is you.'},
 10:{t:'Bank the fire at bedtime',d:'Bank the stove before you turn in.',c:'The fire dies at three in the morning and you wake in a cold boat.'},
 11:{t:'Ease off for oncoming boats',d:'Pass at 2.6 mph or less, on the right, without touching.',c:'Your wash shoves them into the reeds, and people talk.'},
 12:{t:'Look after the batteries',d:'Go to bed with the batteries at half or better, and no engine after eight at night.',c:'A night below half wears them for good, and the fridge gives up before morning.'},
 14:{t:'Never below a quarter of diesel',d:'Fill up before the tank drops under a quarter.',c:'The engine sucks the dirt off the bottom of the tank and stops. An hour and a half bleeding it.'},
 17:{t:'Tickover past moored boats',d:'2.4 mph or less, all the way past.',c:'You pull their pins out. You stop, walk back and knock them in again.'},
 23:{t:'Keep off the cill',d:'Going down, bring her forward of the white line before you empty the lock.',c:'The stern hangs up while the bow drops. You have seconds to drop the paddles.'},
 24:{t:'Drop the pawl',d:'Pawl in the teeth and windlass off, every time you wind a paddle up.',c:'The paddle crashes down, the windlass spins, and you wind it all again.'},
 28:{t:'Let the damp out',d:'Sleep with a window open a finger\'s width.',c:'You wake to streaming windows and a wet pillow.'},
 31:{t:'Getting off the mud',d:'If she grounds, come out of gear and reverse off gently. Never drive forward.',c:'More forward throttle digs her in deeper.'},
 34:{t:'Lift the fenders',d:'Fenders up as soon as you have cast off.',c:'A lock or a long run tears one off, and it has to be bought again.'}
};
const CRFT={t:0,q:[],hull:null,frame:0,msg:{}}; // not saved
function crfSt(){ const c=S.crf||(S.crf={g:{},x:{}}); for(const k of ['g','x']) if(!c[k]) c[k]={}; return c; }
function crfOn(n){ if(!S||!PERI||(typeof L3!=='undefined'&&L3.on)) return false; if(S.crf&&S.crf.off) return false; const r=S.lsn&&S.lsn.seen&&S.lsn.seen[n]; return !!r&&!r.later; }
function crfSay(t,quiet){ log('Figaro: "'+t+'"','warn'); if(!quiet) toast('Figaro: '+t); lastPanel=''; }
// one nudge per occasion: key names the occasion, and is cleared when the occasion is over
function crfNudge(k,t){ const c=crfSt(), N=c.n||(c.n={}); if(N[k]) return false; N[k]=1; crfSay(t); return true; }
function crfClear(k){ const N=S.crf&&S.crf.n; if(N&&N[k]) delete N[k]; }
function crfGood(n,t){ if(!t||!crfOn(n)) return; const c=crfSt(); if(c.g[n]===day()) return; c.g[n]=day(); S.happy=clamp(S.happy+1,0,100); log(t,'good'); }
function crfPost(who,t,kind){ try{ const n=(typeof NEIGH!=='undefined'?NEIGH:[]).find(q=>(q.name||'').indexOf(who)===0||(q.id||'')===who.toLowerCase()); if(!who||!n){ const s=cutCast(); cutPost(s.who,s.boat,kind||'chat',t,10+Math.random()*20); } else cutPost(n.name,n.boat,kind||'chat',t,10+Math.random()*20); }catch(e){} }
function crfSlip(n,t){ const c=crfSt(); c.x[n]=(c.x[n]||0)+1; log(t,'warn'); lastPanel=''; }
function crfName(){ try{ const C=cutSt(); C.std=Math.max(0,C.std-1); }catch(e){} }
function crfPay(v){ S.money-=crq(v); }
// ---- the stern (or bow) caught on the cill ----
function crfOver(i){ const k=LOCKS[i], a=S.x+BOAT_LEN/2, b=S.x-BOAT_LEN/2; return k.up?(wd(a-k.x1)>-CILL):(wd(b-k.x0)<CILL); }
function crfCill(i,dt,r){ if(!crfOn(23)) return false; const c=crfSt(), k=LOCKS[i], s=S.locks[i];
  if(!c.hang){ c.hang={i,c0:s.c,t:0,low:s.c}; S.throttle=0; S.speed=0; S.ffwd=1; shake=6; crfSay('She is hanging on the cill! Drop the paddles, Arthur! Now!'); }
  // the water keeps falling, but slowly enough for a quick hand on the windlass (about nine seconds at normal speed)
  const h=c.hang, step=0.12*(SB?dt/5:dt)/Math.max(1,CLKS[CLKI]), back=Math.max(0,r-step); if(h.i===i&&back>0){ s.c+=back; if(k.dn>=0) S.locks[k.dn].c-=back; }
  h.low=Math.min(h.low,s.c); if(h.c0-s.c>1.1) crfSwamp(); return true; }
function crfRefill(i){ const k=LOCKS[i], s=S.locks[i]; s.pLo=0; s.pHi=0; s.c=k.hi; if(k.dn>=0){ const b=S.locks[k.dn]; b.c=LOCKS[k.dn].lo; b.pHi=0; } if(k.upc>=0) S.locks[k.upc].pLo=0; }
function crfSwamp(){ const c=crfSt(), h=c.hang; if(!h) return; c.hang=null; crfRefill(h.i); S.hull=Math.max(5,S.hull-18); S.happy=clamp(S.happy-14,0,100); S.stove=false; S.cabin=Math.min(S.cabin,7); shake=14;
  CRFT.q.push(()=>{ crfPay(60); simulate(180,false); crfSlip(23,'Water came over the bow before the paddles were down. Figaro refilled the lock and she floated off, but it is three hours of pumping and 60 credits of new boards and dry bedding.'); toast('Swamped on the cill. Three hours lost.'); }); }
function crfHangTick(){ const c=crfSt(), h=c.hang; if(!h) return; const k=LOCKS[h.i], s=S.locks[h.i]; if(!k||!s||!boatInChamber(h.i)){ c.hang=null; return; }
  if(!s.pLo&&!h.held){ h.held=1; log('The paddles are down and the water has stopped. She hangs there, creaking.','good'); if(k.upc>=0||k.dn>=0){ crfRefill(h.i); log('The lock keeper lets a little water back in from above.'); } else crfSay('Good! Now a little water from the top. Raise the top paddles (4), and she will float.'); }
  if(h.held&&s.pLo) h.held=0;
  if(s.c>=h.c0-0.02&&!s.pLo){ c.hang=null; S.hull=Math.max(5,S.hull-4); s.pHi=0; crfSlip(23,'She lifts, scrapes and floats free. A bent rudder guard and a bad fright, nothing worse. Bring her forward of the white line before you try again.'); toast('Floating again'); } }
// the boat's own frame leans while one end is held up
function crfTilt(F,o){ const h=S&&S.crf&&S.crf.hang; if(!h||!o.me) return F; const s=S.locks[h.i], k=LOCKS[h.i]; if(!s||!k) return F; const up=clamp(h.c0-s.c,0,1.3), e=((k.highX-S.x)*(S.dir||1)>0)?1:-1; return (a,b,c)=>{ const p=F(a,b,c+up*(0.5+e*a/BOAT_LEN)); p[3]=a; p[4]=b; p[5]=c; return p; }; }
// ---- wrappers round the game's own steps ----
const _crfTick=tick; tick=function(dt,sl){ _crfTick(dt,sl); try{ crfTick(dt,sl); }catch(e){ crfErr(e); } };
const _crfPhys=physics; physics=function(dt){ if(!S||!PERI) return _crfPhys(dt); let P=null; try{ P=crfPre(dt); }catch(e){ crfErr(e); } if(P==='hold') return; _crfPhys(dt); try{ if(P) crfPost2(P,dt); }catch(e){ crfErr(e); } };
const _crfLock=lockAct; lockAct=function(a){ try{ if(crfLockPre(a)===false) return; }catch(e){ crfErr(e); } const i=nearLock(), s=i>=0?S.locks[i]:null, b=s?{pLo:s.pLo,pHi:s.pHi,k:[s.pLo,s.pHi,s.tLo,s.tHi].join()}:null; _crfLock(a); try{ if(s) crfLockPost(i,a,b); }catch(e){ crfErr(e); } };
const _crfAct=act; act=function(a,arg){ let go=true; try{ if(S&&PERI) go=crfActPre(a,arg); }catch(e){ crfErr(e); } if(go===false){ lastPanel=''; updateHUD(true); return; } const was=S&&{weed:S.weed,moored:S.moored,T:S.T}; _crfAct(a,arg); try{ if(was&&PERI) crfActPost(a,was,go); }catch(e){ crfErr(e); } };
const _crfPanel=panelHTML; panelHTML=function(){ let h=_crfPanel(), b=''; try{ b=crfBtns(); }catch(e){ crfErr(e); } return b+h; };
const _crfDuo=duoFrame; duoFrame=function(dt){ _crfDuo(dt); try{ crfFrame(dt); }catch(e){ crfErr(e); } };
function crfErr(e){ if(!window.__crfE){ window.__crfE=1; console.warn('craft',e); } }
const crfBusy=()=>teaHold()||LSN.on||LSN.ask||SCENE||S.foot||S.zz||(typeof PUB!=='undefined'&&PUB)||(typeof njOn==='function'&&njOn());
// ---- time passing: stores, engine, nights ----
function crfTick(dt,sl){ if(!S||!PERI) return; const c=crfSt(), hrs=dt/60, eng=((!S.moored&&S.throttle!==0&&S.diesel>0)||S._charging);
  crfHangTick();
  if(eng&&crfOn(8)&&c.chk!==day()){ c.run=(c.run||0)+hrs; }
  if(c.day!==day()){ if(c.day!=null&&(c.run||0)>0.4&&crfOn(8)) c.miss=Math.min(3,(c.miss||0)+1); c.run=0; c.day=day(); if(c.n){ delete c.n.eng; delete c.n.bed; } c.tell=0; }
  if(eng&&!S._charging&&crfOn(8)&&(c.miss||0)>0&&c.chk!==day()&&!c.dead&&c.run>0.12){
    if(c.miss===1&&!c.tell){ c.tell=1; crfSay('Do you hear that squeal? The belt is slipping. Moor up and lift the boards, Arthur.'); }
    else if(c.miss===2&&!c.tell){ c.tell=1; crfSay('The needle is climbing. She is running hot, and that belt is nearly through. Check her today, per favore.'); }
    else if(c.miss>=3&&c.run>0.4){ c.miss=0; c.dead='belt'; S.throttle=0; crfSlip(8,'Bang, a flapping noise, then silence. The belt has gone. Three mornings without lifting the boards.'); toast('The engine belt has snapped'); } }
  if(crfOn(14)&&!c.dead){ if(S.diesel<30&&S.diesel>12) crfNudge('fuel','We are under a quarter of a tank. The dirt lives at the bottom, Arthur. Find some diesel.'); if(eng&&S.diesel<=12&&!c.dirt){ c.dirt=1; c.dead='dirt'; S.throttle=0; S._charging=0; crfSlip(14,'The engine coughs twice and stops. She has sucked the dirt off the bottom of the tank.'); toast('Dirt in the fuel. The engine has stopped.'); } }
  if(S.diesel>40){ c.dirt=0; crfClear('fuel'); }
  if(crfOn(3)){ if(S.cassette>=80) crfNudge('cass','The cassette is four fifths full. The next Elsan, please, before it introduces itself.'); if(S.cassette>=100&&!c.spill){ c.spill=1; CRFT.q.push(()=>{ simulate(120,false); S.cassette=90; S.happy=clamp(S.happy-10,0,100); S.energy=clamp(S.energy-8,0,100); crfSlip(3,'The cassette has overflowed. Two hours with a bucket, every window open and Figaro reading aloud from the instructions.'); toast('The cassette has spilled'); }); } }
  if(crfOn(7)){ const w=waterCap(); if(S.water<w*0.15) crfNudge('water','The tap is starting to cough. Water next, Arthur, wherever there is some.'); if(S.water<=0&&!c.dry){ c.dry=1; CRFT.q.push(()=>{ simulate(60,false); S.energy=clamp(S.energy-6,0,100); crfSlip(7,'The tank ran dry and the pump has filled the pipes with air. An hour bleeding every tap on the boat. There is still no tea.'); toast('The water tank ran dry'); }); } if(S.water>w*0.3){ c.dry=0; crfClear('water'); } }
  if(crfOn(12)&&S.moored&&hourF()>=17&&hourF()<20&&S.battery<50) crfNudge('bat','The batteries are under half. An hour of engine now, before eight, and they will see out the night.');
  if(c.low&&S.T>c.low){ c.low=0; log('The pound has filled again. There is water under her.','good'); } }
// ---- before and after each step on the water ----
function crfPre(dt){ const c=crfSt(); if(teaHold()||(LSN.ask&&S.moored)) return 'hold';
  if(c.hang){ S.speed=0; S.throttle=0; S.ffwd=1; return 'hold'; }
  if(S.moored){ return {v:S.lockVisit,m:1}; }
  if(c.dead){ if(S.throttle){ S.throttle=0; crfNudge('dead','She will not start, Arthur. The button is on the panel.'); } }
  if(c.ag){ const a=c.ag; S.speed=0; S.ffwd=1; if(S.auto){ c.ag=null; return 'hold'; }
    if(S.throttle<0){ a.d-=dt*0.3; } else if(S.throttle>0){ if(!a.f){ a.f=1; crfSay('No, no, out of gear! Forward only digs her in. Reverse, gently.'); } a.d=Math.min(3,a.d+dt*0.15); if(a.d>=1.8&&!a.w){ a.w=1; crfSlip(31,'She has ploughed herself deeper into the mud.'); } }
    if(a.d<=0){ c.ag=null; c.agT=PTc+90; S.speed=-0.6; S.lat*=0.7; S.yaw*=0.4; if(!a.w) crfGood(31,'She slides back off the mud, sweet as anything.'); else log('She comes off the mud at last.','good'); lastPanel=''; }
    return 'hold'; }
  if(c.low&&S.throttle>2) S.throttle=2;
  return {v:S.lockVisit,x:S.x,sp:Math.abs(S.speed),b:S.stats.bumps||0,hull:S.hull,mw:S.mooredWarn}; }
function crfPost2(P,dt){ const c=crfSt(); if(P.m||S.moored) return; const D=S.dir||1, sp=Math.abs(S.speed), far=lockDist(S.x);
  // leaving a lock
  if(P.v&&S.lockVisit!==P.v&&!S.auto){ const k=LOCKS[P.v.i], s=S.locks[P.v.i], side=Math.sign(S.x-(k.x0+CHAMBER/2)), nx=S.lockVisit; if(side!==P.v.side&&!(nx&&LOCKS[nx.i].g0===k.g0)&&crfOn(1)){ if(s.tLo||s.tHi||s.pLo||s.pHi){ { c.open={i:P.v.i,x:S.x}; lkSlip('We left it open behind us.'); crfSay('We have left the lock open, Arthur. Walk back and close up before the water runs away.'); } } else { crfGood(1,'Gates shut, paddles down, tidy as you found it.'); lkEnd(P.v.i); } } }
  if(c.open){ const o=c.open, s=S.locks[o.i]; if(!(s.tLo||s.tHi||s.pLo||s.pHi)){ c.open=null; lkEnd(o.i); } else if(Math.abs(S.x-o.x)>(SB?160:120)){ c.open=null; s.tLo=s.tHi=s.pLo=s.pHi=0; c.low=S.T+45; c.lk=null; crfName(); crfPost('','Somebody left '+String(LOCKS[o.i].name).replace(/ \(lock.*/,'')+' wide open and the pound is half empty. A teal boat, I am told. With a robot.','chat'); crfSlip(1,'The water has run away through the open lock. It is all mud and shopping trolleys, and you can only creep for the next three quarters of an hour. The Telegraph knows who it was.'); toast('Low water: slow going for 45 minutes'); } }
  if(S.auto){ CRFT.sw=null; CRFT.tr=null; CRFT.mo=null; return; }
  // on the mud
  if(crfOn(31)&&(S.stats.bumps||0)>P.b&&P.sp>1.5&&far>20&&bridgeDist(S.x)>14&&!inTunnel(S.x)&&PTc>(c.agT||0)&&!ltTidal(S.x)){ c.ag={d:1}; S.throttle=0; S.speed=0; S.ffwd=1; crfSay('We are aground, Arthur. Out of gear. Then reverse, gently, back the way we came.'); return; }
  // swing bridges
  if(crfOn(5)){ const b=swingAhead(70); if(b){ const d=(b.x-S.x)*D, w=CRFT.sw&&CRFT.sw.i===b.i?CRFT.sw:(CRFT.sw={i:b.i,h:0,done:0}); if(d>16&&d<60&&sp>2) crfNudge('sw'+b.i,'Swing bridge, Arthur. Ease off to a crawl until it is clear.');
      if(d<14&&d>2&&!w.h&&(sp>2||(P.hull-S.hull>1.5))){ w.h=1; S.speed*=0.4; S.hull=Math.max(0,S.hull-2); shake=5; crfPay(10); crfSlip(5,'You come in too fast and clip '+b.name+'. A scraped cabin side, 10 credits for paint, and a van driver shaking his head.'); }
      if(d<0&&!w.done){ w.done=1; if(!w.h) crfGood(5,'Through '+b.name+' at a crawl, not a mark on her.'); } } else if(CRFT.sw){ crfClear('sw'+CRFT.sw.i); CRFT.sw=null; } }
  // oncoming boats
  if(crfOn(11)){ let t=null; for(const q of TRAFFIC){ if(q.v0*D>=0) continue; const d=wd(q.x-S.x)*D; if(d>-14&&d<95&&(!t||d<t.d)) t={q,d}; }
    if(t){ const w=CRFT.tr&&CRFT.tr.q===t.q?CRFT.tr:(CRFT.tr={q:t.q,h:0,done:0}); if(t.d>14&&sp>2.6&&!w.n){ w.n=1; crfSay('Here comes '+t.q.name+'. Slow down and keep right.',true); } if(t.d<12&&t.d>-10&&(sp>2.6||(t.q.bump>animT))) w.h=1;
      if(t.d<-9&&!w.done){ w.done=1; if(w.h){ crfName(); S.happy=clamp(S.happy-2,0,100); crfSlip(11,'Your wash shoves '+t.q.name+' into the reeds. Their steerer says one word, clearly.'); } else crfGood(11,'You ease past '+t.q.name+' and everybody waves.'); } } }
  // moored boats
  if(crfOn(17)){ let n=1e9; for(const m of MOORED){ const d=(wd(m.x-S.x))*D; if(d>-22&&d<60) n=Math.min(n,Math.abs(d)); }
    if(n<60){ const w=CRFT.mo||(CRFT.mo={h:0,near:0}); if(n<22) w.near=1; if(sp>2.4&&!w.n&&n>=20){ w.n=1; crfSay('Moored boats ahead. Tickover, Arthur, all the way past.'); }
      if(S.mooredWarn>P.mw+1&&!w.h){ w.h=1; if(w.n||P.sp>2.4){ S.throttle=0; S.speed=0; crfName(); CRFT.q.push(()=>{ simulate(20,false); S.energy=clamp(S.energy-4,0,100); crfSlip(17,'Your wash has pulled a mooring pin clean out of the bank. You stop, walk back with the hammer and knock it in again. Twenty minutes and an apology.'); }); } } }
    else if(CRFT.mo){ if(CRFT.mo.near&&!CRFT.mo.h) crfGood(17,'Past the moored boats without spilling a cup.'); CRFT.mo=null; } }
  // tunnels: Figaro reminds you on the way up to the mouth
  if(crfOn(9)){ let tn=null; for(const t of TUNNELS){ const d=((D>0?t.x0:t.x1)-S.x)*D; if(d>-26&&d<120){ tn={t,d}; break; } }
    if(tn){ if(!c.horn&&!c.tq&&tn.d>0&&tn.d<70&&!crfBusy()){ c.tq=1; S.throttle=0; S.speed=0; dutyOpen('tun',()=>crfHorn(),()=>crfSay(DUTY.tun.skip)); return; } c.tun=tn.d>-2?1:0;
      if(tn.d<-20&&!c.horn&&!c.tm){ c.tm=1; const t=tn.t; S.x=(D>0?t.x0-34:t.x1+34); S.speed=0; S.throttle=0; S.yaw=0; S.lat=0; CRFT.q.push(()=>{ simulate(30,false); S.hull=Math.max(0,S.hull-2); crfSlip(9,'A lamp in the dark, coming the other way, and nobody knew you were there. You back all the way out to let them by. Half an hour, and some paint.'); c.tm=0; c.tq=0; }); }
      if(tn.d<-20&&c.horn===1){ c.horn=2;  } }
    else if(!inTunnel(S.x)){ c.tun=0; c.horn=0; c.tq=0; } }
  // fenders left hanging, and the weed hatch lid
  if(c.fend){ c.fx=(c.fx||0)+Math.abs(S.x-P.x); if(lockAt(S.x)>=0||c.fx>(SB?500:350)){ const lk=lockAt(S.x)>=0; c.fend=0; crfPay(12); if(lk){ S.throttle=0; S.speed=0; } crfSlip(34,lk?'The fenders jam her against the lock wall. One tears off and sinks. 12 credits for another.':'One of the fenders you left hanging has caught on something and gone. 12 credits for another.'); } }
  if(c.lid&&S.throttle!==0){ c.lt=(c.lt||0)+dt; if(c.lt>14){ c.lid=0; S.throttle=0; CRFT.q.push(()=>{ simulate(60,false); S.hull=Math.max(5,S.hull-4); crfPay(10); crfSlip(4,'The loose hatch lid has let the canal into the engine room. An hour on the pump, and 10 credits for a new seal.'); toast('Water in the engine room'); }); } } }
function crfHorn(){ const c=crfSt(); c.horn=1; if(!S.headlight&&S.battery>0){ S.headlight=true; S.lightOff=false; } try{ if(SND.ctx&&SND.on){ sndTone({f0:233,f1:230,dur:2.2,vol:0.09,pan:0}); sndTone({f0:294,f1:291,dur:2.2,vol:0.07,pan:0}); } }catch(e){} log('Lamp on. One long note rolls away into the dark.'); }
// ---- working the locks ----
function crfLockPre(a){ if(S.auto) return; const i=nearLock(); if(i<0) return; const c=crfSt(), k=LOCKS[i], s=S.locks[i]; if(c.hang) return;
  if(a==='pLo'&&!s.pLo&&crfOn(23)&&boatInChamber(i)&&s.c>k.hi-0.2&&crfOver(i)&&!s.tHi&&!s.tLo){ if(crfNudge('cill'+i,'Wait. We are sitting over the cill. Bring her forward of the white line before you let the water out.')){ lkSlip('We were over the cill.'); return false; } } }
function crfLockPost(i,a,b){ const c=crfSt(), s=S.locks[i], k=LOCKS[i]; if(S.auto) return; const moving=Math.abs(s.gLo-s.tLo)>0.02||Math.abs(s.gHi-s.tHi)>0.02||b.pLo||b.pHi; if(b.k===[s.pLo,s.pHi,s.tLo,s.tHi].join()&&!moving&&!/in the way|tide|Wait:/.test((S.log[S.log.length-1]||{}).msg||'')){ lkSlip('The lock will not have it. Something comes first.'); return; }
  const up=(a==='pLo'||a==='pHi')&&s[a]&&!b[a]; if(!up){ if((a==='pLo'||a==='pHi')&&c.pawl&&c.pawl.i===i&&c.pawl.a===a) c.pawl=null; return; }
  { const l=c.lk; if(l&&l.i===i&&!l.ok.in&&a===(l.up?'pHi':'pLo')&&Math.abs(s.c-(l.up?k.lo:k.hi))<0.3) lkSlip('The lock was ready for us, and now the water is going the wrong way.'); }
  if(crfOn(24)&&!c.hang){ c.pawl={i,a,t:11}; crfSay('Pawl in the teeth, windlass off the spindle. Then you may let go.',!!crfSt().g[24]); }
  if(a==='pLo'&&crfOn(23)&&boatInChamber(i)&&s.c>k.hi-0.2&&!crfOver(i)&&LOCKS[i].upc<0){ crfClear('cill'+i); crfGood(23,'Stern well clear of the cill.'); } }
function crfPawl(){ const c=crfSt(); if(!c.pawl) return; c.pawl=null; log('Click. The pawl drops into the teeth and the windlass goes back in your belt.'); crfSt().g[24]=day(); if(c.lk){ lkTick(); c.lk.ok.pw=1; } }
// ---- the game's own actions ----
function crfNight(){ const c=crfSt(), L=[]; if(crfOn(10)&&S.stove&&!c.bank&&S.coal>0) L.push([10,'bank the fire']); const w=S.peri; if(crfOn(28)&&!(w.winK||w.winS||w.winL||w.winP)) L.push([28,'open a window a finger\'s width']); return L; }
function crfActPre(a,arg){ const c=crfSt();
  if(c.dead&&a==='charge'){ say('The engine will not run until it has been mended.'); return false; }
  if(a==='charge'&&crfOn(12)&&(hourF()>=20||hourF()<8)&&MOORED.some(m=>Math.abs(wd(m.x-S.x))<60)&&crfNudge('late'+day(),'It is quiet hours, Arthur. No engines between eight and eight. The neighbours are asleep.')) return false;
  const again=()=>act(a,arg), t=teaSt(), ask=(id,go,no)=>{ if(TEA.pass===id){ TEA.pass=null; return false; } const run=()=>{ TEA.pass=id; again(); TEA.pass=null; }; t.done[id]=day(); dutyOpen(id,()=>{ if(go) go(); run(); },()=>{ if(DUTY[id].skip) crfSay(DUTY[id].skip); run(); }); return true; };
  if(!S.foot&&!S.auto&&!crfBusy()){ // the job's list comes up first; the job itself is done when the list is
    if(a==='castoff'&&S.moored&&crfOn(8)&&c.chk!==day()&&t.done.morn!==day()&&!c.dead&&ask('morn',()=>{ simulate(5,false); c.chk=day(); c.run=0; if(c.miss){ c.miss=0; log('The belt was slack and dusty. You tighten it, just in time.','good'); } c.nof=1; })) return false;
    if(a==='sleep'&&crfOn(10)&&S.stove&&S.coal>0&&!c.bank&&(hourF()>=18||hourF()<4)&&t.done.bed!==day()&&ask('bed',()=>{ simulate(5,false); c.bank=1; if(crfOn(28)) S.peri.winL=1; })) return false;
    if(a==='weed'&&S.weed&&Math.abs(S.speed)<=0.2&&crfOn(4)&&ask('weed',()=>{ c.nol=1; })) return false;
    if(a==='fuelboat'&&crfOn(14)&&S.money>=60&&ask('fuel')) return false;
    if(a==='moor'&&!S.moored&&crfOn(6)&&!c.ag&&t.done.moor!==day()&&Math.abs(S.speed)<=0.35&&!canMoorHere()&&ask('moor')) return false; }
  if(!S.foot||S.foot.who!=='f'){ if(a==='water'&&crfOn(7)&&S.water<waterCap()-5&&ask('water')) return false; if(a==='elsan'&&crfOn(3)&&S.cassette>5&&ask('cass')) return false; }
  if(a==='sleep'){ const L=crfNight(); if(L.length&&!crfOn(10)&&crfNudge('bed','Before you turn in: open a window a finger\'s width. The button is on the panel.')) return false; return {L,bat:S.battery,fire:S.stove&&crfOn(10)}; }
  if(a==='moor'&&c.ag){ say('She is on the mud. Get her off first.'); return false; }
  return true; }
function crfActPost(a,was,pre){ const c=crfSt();
  if(a==='castoff'&&was.moored&&!S.moored&&crfOn(34)&&!S.auto){ if(c.nof) c.nof=0; else { c.fend=1; c.fx=0; crfSay('Fenders up, Arthur, or a lock will have them.',!!c.g[34]); } }
  if(a==='moor'&&S.moored){ c.fend=0; c.open=null; if(c.ag) c.ag=null; }
  if(a==='weed'&&was.weed&&!S.weed&&crfOn(4)){ if(c.nol) c.nol=0; else { c.lid=1; c.lt=0; } }
  if(a==='charge'&&crfOn(12)&&S.T>was.T&&(Math.floor(was.T/60)%24>=20||Math.floor(was.T/60)%24<8)&&MOORED.some(m=>Math.abs(wd(m.x-S.x))<60)){ crfName(); S.happy=clamp(S.happy-3,0,100); crfSlip(12,'Somebody bangs on the cabin side. "Some of us are asleep!" There goes a little of your good name.'); }
  if(a==='sleep'&&pre&&pre.L&&S.T>was.T){ crfClear('bed'); crfClear('bat'); for(const [n] of pre.L){ if(n===10){ S.stove=false; S.cabin=Math.min(S.cabin,5); S.energy=clamp(S.energy-14,0,100); crfSlip(10,'The fire died at three in the morning. You can see your breath, and you have slept badly in your coat.'); } if(n===28){ simulate(30,false); S.happy=clamp(S.happy-5,0,100); crfSlip(28,'Every window is streaming and the pillow is damp. Half an hour with a cloth before you can start the day.'); } }
    if(pre.fire&&!pre.L.some(q=>q[0]===10)){ c.bank=0; if(S.stove) S.cabin=Math.max(S.cabin,14); crfGood(10,'The stove is still glowing. A warm boat to wake up to.'); }
    if(crfOn(28)&&!pre.L.some(q=>q[0]===28)) crfGood(28,'Clear windows and a dry pillow.');
    if(crfOn(12)){ if(pre.bat<50){ const B=lifeSt().bat; B.h=Math.max(0.3,B.h-0.015); if(S.food>0) S.food--; crfSlip(12,'The batteries went down in the night and the fridge with them. A meal has spoiled, and the batteries will never hold quite as much again.'); } else crfGood(12,'Plenty left in the batteries this morning.'); } }
  if(a==='sleep') c.bank=0; }
function crfDo(k){ const c=crfSt();
  if(k==='pawl') return crfPawl();
  if(k==='fend'){ c.fend=0; log('You lift the fenders and lay them on the roof.'); c.g[34]=day(); return; }
  if(k==='lid'){ c.lid=0; log('You seat the lid, clamp it down and give it a wobble.'); return; }
  if(k==='win'){ S.peri.winL=1; log('You open the saloon window a finger\'s width.','good'); return; }
  if(k==='back'){ const o=c.open; if(!o) return; S.throttle=0; S.speed=0; const s=S.locks[o.i]; simulate(10,false); s.tLo=s.tHi=s.pLo=s.pHi=0; c.open=null; S.energy=clamp(S.energy-3,0,100); log('You walk back, wind the paddles down and lean the gates shut. Ten minutes well spent.','good'); return; }
  if(k==='pole'){ const a=c.ag; if(!a) return; simulate(10,false); S.energy=clamp(S.energy-7,0,100); c.ag=null; c.agT=PTc+90; S.lat*=0.7; S.yaw*=0.4; log('You set the pole against the bank and lean. Nothing, nothing, and then she slides.','good'); return; }
  if(k==='mend'){ const d=c.dead; if(!d) return; S.throttle=0; S.speed=0; if(d==='belt'){ if(S.money<45) log('The boatyard man says you can owe him.'); crfPay(45); simulate(120,false); log('A man from the nearest boatyard cycles out with a new belt. Two hours and 45 credits. Figaro holds the torch and says nothing at all.','good'); c.chk=day(); } else { simulate(90,false); S.energy=clamp(S.energy-8,0,100); log('Filter out, filter clean, and an hour and a half bleeding the air from the pipes. She fires on the third turn. Now find some diesel.','good'); } c.dead=null; crfClear('dead'); return; } }
// ---- the buttons, at the top of the actions panel ----
function crfBtn(l,k){ return `<button data-crf="${k}" class="primary" style="display:block;width:100%;margin:0 0 6px;background:#8a5a1f;border-color:#e3b55b;color:#fff;font-weight:600">${l}</button>`; }
function crfBtns(){ if(!S||!PERI||S.zz||S.foot||(typeof PUB!=='undefined'&&PUB)) return ''; const c=crfSt(), h=[];
  if(c.hang){ const s=S.locks[c.hang.i]; h.push(s.pLo?`<button data-a="lock" data-arg="pLo" class="primary" style="display:block;width:100%;margin:0 0 8px;background:#b5482f;border-color:#e89a7a;color:#fff;font-weight:700;font-size:16px;padding:10px"><kbd>3</kbd>DROP THE PADDLES!</button>`:`<div class="sub">She is hanging on the cill. Raise the top paddles (4) to float her off.</div>`); }
  if(c.pawl) h.push(crfBtn('<kbd>E</kbd>Drop the pawl, windlass off','pawl'));
  if(c.dead) h.push(crfBtn(c.dead==='belt'?'Ring the boatyard for a new belt (2h, 45 credits)':'Clean the filter and bleed the engine (90 min)','mend'));
  if(c.ag) h.push('<div class="sub" style="margin-bottom:6px">Aground. Out of gear, then reverse gently (↓).</div>'+crfBtn('Push off with the pole (10 min)','pole'));
  if(c.open) h.push(crfBtn('Walk back and close the lock (10 min)','back'));
  if(c.lid) h.push(crfBtn('<kbd>E</kbd>Clamp the weed hatch lid','lid'));
  if(c.fend&&!S.moored) h.push(crfBtn('<kbd>E</kbd>Lift the fenders','fend'));
  if(S.moored&&(hourF()>=18||hourF()<4)&&!crfOn(10)&&crfNight().some(q=>q[0]===28)) h.push(crfBtn('Open a window a finger\'s width','win'));
  const n=S.moored&&teaCount().txt; if(n) h.push('<div class="tcount">'+(TEA.im[4]?`<img src="${TEA_PIC[teaSt().due?4:teaSt().p]}" alt="">`:'')+'<span>'+n.charAt(0).toUpperCase()+n.slice(1)+'</span></div>');
  return h.join('')+lkHTML(); }
document.getElementById('panel').addEventListener('click',e=>{ const b=e.target.closest('button[data-crf]'); if(!b) return; e.stopImmediatePropagation(); try{ crfDo(b.dataset.crf); }catch(x){ crfErr(x); } lastPanel=''; updateHUD(true); },true);
window.addEventListener('keydown',e=>{ if((e.key||'').toLowerCase()!=='e'||!S||!PERI||S.inside||S.foot||!document.body.classList.contains('playing')||LSN.on||LSN.ask||e.ctrlKey||e.metaKey||e.altKey) return; const t=e.target&&e.target.tagName; if(t==='INPUT'||t==='TEXTAREA') return; const c=crfSt(), k=c.pawl?'pawl':c.lid?'lid':(c.fend&&!S.moored)?'fend':null; if(!k) return; e.preventDefault(); e.stopImmediatePropagation(); crfDo(k); lastPanel=''; updateHUD(true); },true);
// ---- every frame: queued events wait until nothing else is on screen ----
function crfFrame(dt){ if(!S||!PERI) return; const c=crfSt(); teaFrame(dt); if(teaHold()) return;
  if(c.pawl&&!LSN.on&&!LSN.ask){ c.pawl.t-=dt; if(c.pawl.t<=0){ const p=c.pawl, s=S.locks[p.i]; c.pawl=null; if(s&&s[p.a]){ s[p.a]=0; const k=LOCKS[p.i]; if(p.a==='pHi'&&k.upc>=0) S.locks[k.upc].pLo=0; if(p.a==='pLo'&&k.dn>=0) S.locks[k.dn].pHi=0; S.energy=clamp(S.energy-6,0,100); S.happy=clamp(S.happy-2,0,100); shake=5; lkSlip('The paddle came down on its own.'); crfSlip(24,'The paddle slips, crashes down, and the windlass spins past your ear. Nobody is hurt. Wind it up again, and this time drop the pawl.'); toast('The paddle crashed down'); } } }
  // stores put right in good time
  const v={w:S.water,c:S.cassette,d:S.diesel}, o=CRFT.v; if(o&&S===CRFT.s){ if(v.c<5&&o.c>=40){ c.spill=0; crfClear('cass'); } } CRFT.v=v; CRFT.s=S;
  if(CRFT.q.length&&!crfBusy()){ const f=CRFT.q.shift(); f(); CRFT.v=null; lastPanel=''; updateHUD(true); } }
// ---- the Boat Book page ----
function crfBook(n){ const D=CRF[n], k=dutyOf(n); if((!D&&!k)||!S) return ''; const t=teaSt(), r=S.lsn&&S.lsn.seen&&S.lsn.seen[n], q=k&&t.best[k]; if(!r||r.later) return `<div class="cf"><b>On the water</b>Figaro looks after this until you have had the lesson.</div>`;
  return `<div class="cf"><b>${t.perf[n]?'Learnt, and its scone earned':k?(tried(n)?'Learnt'+(q?', first try '+q+' out of 10':''):ONE_TRY?'One try for the scone':q?'Best score '+q+' out of 10':'Not scored yet'):'On the water'}</b>${D?D.d+' <em>'+D.c+'</em>':'The steps, in the right order.'}${k==='lock'?(ONE_TRY?(tried(1)?'':' Your first single lock decides the scone.'):' Scored at every single lock.'):k?`<br><button data-crfl="${n}">${tried(n)||t.perf[n]?'Do the list again':'Do the list'}</button>`:''}</div>`; }
function crfBookTop(){ if(!S||!PERI) return ''; const c=crfSt(), t=teaSt(); return `<div class="cf cft">${teaPlate(t.p,300)}<b>The Cream Tea</b>${teaRow()}${t.p>=4?'The next perfect score starts a new plate.':(4-t.p)+' more perfect '+(4-t.p>1?'scores':'score')+' to '+(t.due?'another cream':'a Cream Tea')+'.'}${t.due?' Each pub serves one cream.':''}${teaTen()}Lessons perfected: ${perfN()} of ${LSN_DATA.length}.${t.had?' Eaten so far: '+t.had+'.':''}<br><button data-crfs="1">${c.off?'Duties and scores are off: turn on':'Duties and scores are on: turn off'}</button></div>`; }
{ const st=document.createElement('style'); st.textContent=`#lbk .cf{margin:6px 0 10px;padding:8px 12px;background:rgba(122,90,44,.12);border-left:3px solid #7a5a2c;font-size:14px;line-height:1.45}#lbk .cf b{display:block;font:600 11px system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7a5a2c;margin-bottom:3px}#lbk .cf i{display:inline-block;width:9px;height:9px;border-radius:50%;border:1px solid #7a5a2c;margin-left:4px}#lbk .cf i.on{background:#7a5a2c}#lbk .cf em{color:#6b5a44}#lbk .cf button[data-crfl]{margin:8px 0 0}#lbk .cf button{font:600 12px system-ui,sans-serif;background:transparent;color:#4a2f1d;border:1px solid #4a2f1d;border-radius:6px;padding:4px 10px;cursor:pointer;margin-left:6px}
#lbk .cft{text-align:center;border-left:0;padding:14px}#lbk .cft button{margin:8px 0 0}#lbk .cft svg{max-width:100%;height:auto}`; document.head.appendChild(st);
  document.addEventListener('click',e=>{ const l=e.target&&e.target.closest&&e.target.closest('button[data-crfl]'); if(l&&S&&!TEA.on){ e.stopPropagation(); if(S.crf&&S.crf.off){ toast('Duties are turned off'); return; } lbClose(); listOpen(+l.dataset.crfl); return; } const b=e.target&&e.target.closest&&e.target.closest('button[data-crfs]'); if(!b||!S) return; e.stopPropagation(); const c=crfSt(); c.off=c.off?0:1; if(c.off){ c.hang=c.ag=c.dead=c.open=c.pawl=c.lk=null; c.fend=c.lid=c.low=c.miss=0; CRFT.q.length=0; } lbOpen(); },true); }
// ---- the Cream Tea (Beau, 2026-12-24): duties are lists, ticked through in order, told and scored. Four perfect scores make a Cream Tea, served at the next pub ----
// After four, the next perfect score starts a new plate (Beau, 2026-12-24); teas earned wait in `due`, and each pub visit serves one.
// State: S.tea = {p: perfect scores on the plate (0 to 4), due: teas earned and not yet served, pre: opening scene seen, had: teas eaten, best:{list:score}, done:{list:day}}
// Steps carry a rank r: a step may be ticked once every step of a lower rank is ticked, so steps that may be done in any order share a rank. y is what Figaro says if it is picked too soon.
const DUTY={
 morn:{t:'Good morning, engine',s:'Before we cast off',n:[8],skip:'You cast off without looking at her. The engine remembers these things, Arthur.',x:()=>[
  {r:1,t:'Lift the deck boards',y:''},
  {r:2,t:'Oil: dipstick between the marks',y:'Through solid steel, Signore? The boards come up first.'},
  {r:2,t:'Coolant, while she is cold',y:'You cannot see the header tank from up here. Boards first.'},
  {r:2,t:'Thumb on the belt, torch in the bilge',y:'The belt is under the boards, and so is the bilge.'},
  {r:3,t:'Turn the key',y:'Never wake her before you have looked at her. A hot engine scalds, and a turning belt bites.'},
  {r:4,t:'Watch both red lights go out',y:'There are no lights to watch until the key is turned.'},
  ...(crfOn(34)?[{r:5,t:'Lift the side fenders',y:'They are what keeps us off the stone while we stand here. Engine first.'}]:[]),
  {r:5,t:'Bow and stern ropes in',y:'And drift down the canal with no engine? The ropes come last.'}]},
 water:{t:'The water point',s:'Filling the tank',n:[7],x:()=>[
  {r:1,t:'Tie up, bow by the tap',y:''},
  {r:2,t:'Run the tap for half a minute',y:'First tie her up. She will not wait for you.'},
  {r:3,t:'Our own blue hose, in the cap stamped WATER',y:'Who had a dirty hose on that tap before us? Run it first.'},
  {r:4,t:'Listen for the rising note',y:'Nothing is singing yet. The hose is not in.'},
  {r:5,t:'Tap off, cap on tight',y:'We have not heard her say she is full.'},
  {r:6,t:'Drain the hose and coil it',y:'While the water is running through it? Tap off first.'}]},
 cass:{t:'The Elsan',s:'Emptying the cassette',n:[3],x:()=>[
  {r:1,t:'Unlock the door with the Trust key',y:''},
  {r:2,t:'Twist the spout round',y:'Not on the towpath, Arthur, per carità. Inside first.'},
  {r:3,t:'Air button in, and pour slowly',y:'It has nowhere to come out. Turn the spout.'},
  {r:4,t:'Rinse it with the hose, twice',y:'You rinse an empty box, not a full one.'},
  {r:5,t:'A capful of green fluid and a little water',y:'You would only rinse it away again.'}]},
 weed:{t:'The weed hatch',s:'Something round the propeller',n:[4],skip:'Quick, yes. But did anybody clamp that lid? Do it before the engine pushes.',x:()=>[
  {r:1,t:'Engine off',y:''},
  {r:2,t:'Key out, and into your pocket',y:'It will not come out while she is running.'},
  {r:3,t:'Undo the clamp and lift the lid',y:'Never while that key can turn. Off is a promise. The key in your pocket is a guarantee.'},
  {r:4,t:'Turn the propeller by hand and unwind it',y:'With the lid still on? You have long arms, Signore.'},
  {r:5,t:'Rubbish on the roof, for the bin',y:'You have not pulled anything out yet.'},
  {r:5,t:'Seal checked, lid flat, clamp tight',y:'The propeller is still wearing a jumper. Clear it first.'},
  {r:6,t:'Start her up and look at the wash',y:'With the hatch open? She would throw the canal into the engine room!'}]},
 fuel:{t:'The fuel boat',s:'Diesel, coal and gas',n:[14],x:()=>[
  {r:1,t:'Wave him alongside',y:''},
  {r:2,t:'Tell him your split, honestly',y:'He cannot hear you from there. Wave.'},
  {r:3,t:'Hose in the cap stamped DIESEL',y:'He must ask your split before he pumps a drop.'},
  {r:4,t:'Wipe the cap, not one drop in the canal',y:'There is nothing to wipe. We have not filled her.'},
  {r:4,t:'Pay the man',y:'For what? The tank is still empty, Arthur.'}]},
 bed:{t:'Goodnight, Merrily',s:'Before you turn in',n:[10],skip:'Straight to bed? Then I hope you like a cold breakfast.',x:()=>[
  {r:1,t:'Slide out the ash pan and tip it in the metal bucket',y:''},
  {r:2,t:'Fill her up with coal',y:'On top of all that ash? She could not breathe. Ash first.'},
  {r:3,t:'Bottom wheel open one finger',y:'You set the air when the coal is on, not before.'},
  {r:4,t:'Press the test button on the alarm',y:'Settle the fire first. Then we ask the alarm if it approves.'},
  ...(crfOn(28)?[{r:4,t:'Open a window a finger\'s width',y:'First the fire, then the air.'}]:[]),
  {r:5,t:'Lamps out',y:'And do the rest in the dark?'}]},
 tun:{t:'Into the tunnel',s:'Stop short, and get ready',n:[9],skip:'No lamp and no horn. Then let us hope nobody is coming the other way.',x:()=>[
  {r:1,t:'Tunnel lamp on, up and to the right',y:''},
  {r:1,t:'Cabin lights on, curtains open',y:''},
  {r:1,t:'Coat on, torch in your pocket',y:''},
  {r:2,t:'Check that the way is clear',y:'Get yourself ready first. Lamp, lights, coat. Then we see if it is our turn.'},
  {r:3,t:'One long note on the horn',y:'You announce us when it is our turn, not before.'},
  {r:4,t:'In at walking pace, eyes on the far dot',y:'In silence? Somebody may be in there.'}]},
 moor:{t:'Mooring up',s:'Making her fast',n:[6],x:()=>{ const p=placeNear(S.x); return [
  {r:1,t:'Step off with the centre line and hold her',y:''},
  p?{r:2,t:'Find the mooring rings at bow and stern',y:'She is drifting away behind you. Centre line first.'}:{r:2,t:'Two pins in, leaning away from the boat',y:'She is drifting away behind you. Centre line first.'},
  {r:3,t:'Bow rope forward',y:p?'Tied to what? Find the rings.':'Tied to what? There is only grass. The pins, Signore.'},
  {r:3,t:'Stern rope back',y:p?'Tied to what? Find the rings.':'Tied to what? There is only grass. The pins, Signore.'},
  {r:4,t:'Through the ring, back to the boat, and tie off',y:'Lead both ropes first. Then the knots.'},
  {r:5,t:'Kettle on',y:'I admire the spirit. But a boat is not moored until the ropes are tied.'}]; }}
};
// Beau's award pictures, by number of perfect scores on the plate; the drawn plate stands in where there is none
const TEA_PIC={1:'art/tea/scone1.webp',2:'art/tea/scone2.webp',3:'art/tea/scone3.webp',4:'art/tea/scone4.webp'};
const TEA_N=['','One scone','Devonshire Double','Hat-trick with jam','Cream on the side'];
// w: speaker, t: words, k: key of the recording in audio/tea.json
const TEA_X={
 pre:[['A','You know what I want, Figaro? A Cream Tea. Two scones, jam, and cream on the side.'],['F','A Cream Tea! Signore, a Cream Tea is not ordered. It is earned.'],['A','Earned? I\'m eighty. I\'ve earned it.'],['F','It is earned when you arrive at the pub. Safely. With the boat the right way up.'],['A','And how do I manage that?'],['F','There are a few lessons to be learned first. I teach you, and then the duties are yours. A list, to be done in the right order.'],['A','And if I get it wrong?'],['F','Then I tell you. And I score you. I have been looking forward to the scoring.'],['A','And if I get it right?'],['F','A perfect score is a scone. Two is a Devonshire Double. Three is a Hat-trick with jam. And four, Signore, gets you cream on the side.'],['A','Right. Where\'s this list?'],['F','Pazienza. First the lesson. Then the scone.']],
 p1:[['F','Perfetto! Every duty in its place. That, Signore, is one scone.']],
 p2:[['F','Two perfect scores! Two scones! Ladies and gentlemen, the Devonshire Double!']],
 p3:[['F','Three perfect scores! I have goose pimples, and I am made of brass. Hat-trick with jam!']],
 p4:[['F','Four perfect scores! Cream on the side! The Cream Tea is earned, Signore. Now bring us safely to a pub.']],
 ten:[['F','Ten Cream Teas, Signore! Forty lessons, and every one of them perfect. I have nothing left to teach you. Now you are a boatman.']],
 again:[['F','Perfect again, Signore! But that lesson has already earned its scone. The next one is waiting in the next lesson.']],
 near:[['F','So close. But the scone stays in the kitchen, Signore.']],
 poor:[['F','Mamma mia. The boat is still floating, and that is the best I can say.']],
 pub:[['F','Signor Arthur Bennett. Safely moored, the right way up. Your Cream Tea.'],['A','Now that is a sight. Jam first, then cream.'],['F','On a Devonshire Double? Cream first, Signore. Even I know that, and I do not eat.'],['A','She always did jam first. I\'ll do one of each.'],['F','One of each. Merrily would call that a perfect score.']],
 no1:[['F','Not yet, Signore.']], no2:[['F','Ah, ah! Something comes before that.']], no3:[['F','Wrong order, Arthur.']]};
// ---- a list for every other lesson, opened once when the lesson ends ("now you"), and again from the Boat Book until it is perfect ----
// l: [rank, step, what Figaro says if it is picked too soon]
const LIST=(n,t,s,l)=>{ DUTY['l'+n]={t,s,n:[n],x:()=>l.map(q=>({r:q[0],t:q[1],y:q[2]||''}))}; };
LIST(2,'Blacking the hull','In the dry dock',[[1,'Float her into the dock and shut the gate'],[2,'Let the water out until she stands on the blocks','With the gate open? You would drain the whole canal, Arthur.'],[3,'Pressure-wash the weed off','She is still in the water.'],[4,'Scrape and wire-brush the rust','Under all that weed? Wash her first.'],[5,'First coat of blacking','Over rust? It would fall off by Easter. Scrape and brush.'],[6,'Wait a day, then the second coat','A second coat on what?']]);
LIST(5,'The swing bridge','One farmer waiting, one boat coming',[[1,'Step off at the landing with the Trust key'],[2,'Let the tractor cross','From the boat? Step off first.'],[3,'Close the barriers','On the tractor, Signore? Let him cross.'],[4,'Key in the lock on the bridge','The road is still open. Barriers first.'],[5,'Back against the beam, and walk her fully open','She is locked. You could push until Tuesday.'],[6,'Bring Merrily through, slowly','Through what? The bridge is shut.'],[7,'Swing her shut and lock her','We are not through yet!'],[8,'Open the barriers and take the key','Onto an open canal? Shut the bridge first.']]);
LIST(11,'Passing another boat','Boat ahead',[[1,'Stay in the deep middle until he is close'],[2,'Ease the throttle','Not yet. We are still far apart.'],[3,'Move right, one boat\'s width','Too fast for the shallow edge. Ease off first.'],[4,'Pass left side to left side, and wave','You are still in the middle. Move over, then wave.'],[5,'Back to the deep middle','He is still beside us!']]);
LIST(12,'Looking after the batteries','The lights have gone dim',[[1,'Read the gauge on the house batteries'],[2,'Below half: switch off what we do not need','How do you know? Look at the gauge.'],[3,'Look at the clock: is it before eight at night?','First stop spending. Then we earn some back.'],[4,'Run the engine for an hour or two','And if it is nine o\'clock? The neighbours are asleep. Look at the time.'],[5,'Engine off, and let the sun do the rest tomorrow','It has not run yet.']]);
LIST(13,'The staircase','Going down Bingley Five Rise',[[1,'Tie up and find the lock keeper'],[2,'Wait while every chamber is set','Who says it is our turn? Ask the keeper.'],[3,'Into the top chamber when he says','Are the chambers below ready for our water? Wait.'],[4,'Empty this chamber into the one below','We are not in it yet.'],[5,'Gates open, and down to the next','The water is not level. Those gates will not move for you.'],[6,'Out at the bottom, and wave to everybody','We are still up here, Arthur.']]);
LIST(15,'Changing the gas','The hob has gone out, mid-onion',[[1,'Close the valve on the empty bottle'],[2,'Nut off with the spanner, clockwise','With the valve open? Close it first.'],[3,'Swap in the spare bottle','The old one is still attached.'],[4,'Nut tight, then open the valve','Tight on what? The new bottle is not in.'],[5,'Soapy water on the joint, and look for bubbles','There is no gas in it yet to make a bubble.'],[6,'Back to the onions','Before we know it does not leak? Never.']]);
LIST(16,'Winding her','Turning Merrily round',[[1,'Find the winding hole on the map'],[2,'Bow into the notch, slowly','Which notch? The map, Signore.'],[3,'Tiller hard over','She would swing into the bank. Put her nose in first.'],[4,'A little power, and round she comes','With the tiller straight? You would climb the field.'],[5,'A touch of reverse to bring the bow out','She has not come round yet.'],[6,'Away, the other way','We are still nose first in a hedge.']]);
LIST(17,'Past moored boats','Dot has a full cup of tea',[[1,'See the moored boats ahead'],[2,'Drop to tickover two boat lengths before them','Before what? Look first.'],[3,'Look behind: no white along the bank','At this speed? I can tell you what you will see. Slow down.'],[4,'Pass them all, still at tickover','First be sure your wash is flat.'],[5,'Throttle up when the last one is well behind','Dot is still beside us. So is her tea.']]);
LIST(18,'Ropes and knots','Tying her up for the night',[[1,'Pull her in with the centre line'],[2,'Bow line twice round the ring','She is a metre from the bank. Centre line first.'],[3,'Two half hitches','A hitch on nothing? Twice round the ring first.'],[4,'The same again at the stern','Finish the bow before you run away.'],[5,'Coil the loose ends on deck','You will need those ends in a moment. Tie first.']]);
LIST(19,'Man overboard','That lad has gone in!',[[1,'Engine to neutral'],[2,'Throw the life ring','The propeller, Arthur! Neutral first.'],[3,'Shout: stand up!','Give him something to hold. Then shout.'],[4,'Meet him at the bank, away from the boat','He does not know he can stand. Tell him!'],[5,'Pull him out','You are not at the bank yet, and nobody jumps in.'],[6,'Blanket, hot tea, and a good wash','He is still in the canal, Signore.']]);
LIST(20,'The Ribble Link','A river, and a tide',[[1,'Book the passage'],[2,'Engine checked, anchor on its chain','For what day? Book it first.'],[3,'Lifejackets on','Yes, but the boat first. Is the anchor ready?'],[4,'Out of the lock when the keeper says','Without a lifejacket? Not even me.'],[5,'Follow the deep channel','We are still in the lock.'],[6,'Turn at the Asland Lamp into the Ribble','You must find it first. Follow the channel.']]);
LIST(21,'Reading the map','Where are we, and how far is the pie?',[[1,'Read the number on the bridge'],[2,'Find that bridge on the map','Which bridge? Read the plate.'],[3,'Count the miles to the tankard','From where? Find us first.'],[4,'Add the locks','Miles first, then the locks. It is the boatman\'s sum.'],[5,'Divide by three','Divide what? You have not finished adding.']]);
LIST(22,'Sharing a wide lock','Sol is right behind us',[[1,'Wait for Sol'],[2,'In first, slowly, on our own side','And leave him behind? Wait for him.'],[3,'Sol comes in beside us','There is no beside us yet. We go in first.'],[4,'Ropes round the bollards','Let him in, then we hold still.'],[5,'Paddles up, a little at a time','With two boats loose in there? Ropes first.'],[6,'Out one at a time, and the last closes the gates','The water has not moved yet.']]);
LIST(23,'Keeping off the cill','Going down',[[1,'Into the lock, and top gates shut'],[2,'Find the white line on the lockside','Come in first, and shut the gates.'],[3,'Bring her forward of it','Forward of what? Look for the line.'],[4,'Paddles up, and watch the stern','Her stern is over the cill. Forward, forward!'],[5,'Bottom gates open when the water is level','It is not level. Let it out first.']]);
LIST(24,'Paddle and pawl','One paddle, up and down again',[[1,'Windlass on the spindle'],[2,'Wind her up','With your fingers? The windlass.'],[3,'Look: is the pawl in the teeth?','You have not wound anything yet.'],[4,'Windlass off','And if the pawl is not holding? Look first.'],[5,'To lower: windlass on, and take the weight','Take the windlass off between, always.'],[6,'Lift the pawl, and wind her down by hand','It would fly out of your hand. Take the weight first.']]);
LIST(25,'Fourteen days','A nice spot, and a woman with a tablet',[[1,'Pay the licence'],[2,'Read the sign at the mooring','No licence, no mooring. Pay first.'],[3,'Stay as long as the sign allows, fourteen days at most','How long is that here? Read the sign.'],[4,'Cast off for somewhere new','Already? Enjoy it first.'],[5,'Moor in a new place, not round the bend','We are still tied to the old one.']]);
LIST(26,'The safety examiner','Every four years',[[1,'Book the examiner'],[2,'Show him the gas, the fuel lines and the wiring','He is not here. Nobody booked him.'],[2,'Show him the extinguishers and the fire blanket','He is not here. Nobody booked him.'],[2,'Test the smoke and carbon monoxide alarms','Let him hear it. Book him first.'],[2,'Show him the vents are clear','He is not here. Nobody booked him.'],[3,'Take the certificate','He has not seen everything yet.'],[4,'Renew the licence','Without the certificate? They will say no.']]);
LIST(27,'Rubbish','The bin is full',[[1,'Bottles and tins in their own bag'],[2,'Squash the rest small and tie the bag','Sort it first. You will not want to untie it.'],[3,'Into the locker on the bow','Loose? The ducks would be in it by noon. Bag it.'],[4,'Find the next rubbish point on the map','Tidy it away first. It may be two days.'],[5,'Into the right bins, or carry it on','Which bins? Find them first.']]);
LIST(28,'Letting the damp out','The windows are streaming',[[1,'Wipe the glass before it reaches the wood'],[2,'Open a window a finger\'s width','First stop the puddle on the sill.'],[2,'Check that the roof vents are clear','First stop the puddle on the sill.'],[3,'Keep the stove going','Heat with no way out only makes more damp. Air first.'],[4,'Pull the cushions away from the wall','Dry air first. Then let it in behind them.']]);
LIST(29,'Before the freeze','Ice is coming',[[1,'Read the forecast'],[2,'Fill the water tank','How cold, and when? Look first.'],[2,'Coal on the roof, food in the cupboard','How cold, and when? Look first.'],[3,'Moor near a tap and a shop','Stock up first, while we can still move.'],[4,'Stove in, day and night','Settle her somewhere first.'],[5,'Stay put until it thaws','The pipes will not wait. Light the stove.']]);
LIST(30,'Stoppages','Planning a winter journey',[[1,'Read the stoppage notices'],[2,'Mark which locks are shut, and until when','You do not know which. Read the notices.'],[3,'Look for another way round','Round what? Mark the shut locks.'],[4,'No other way? Pick the right side to wait','Look for another way before you give up.'],[5,'Moor near a tap and a shop','On which side? Choose first.'],[6,'Kettle on','I admire you. But we are drifting.']]);
LIST(31,'Off the mud','She has stopped, and she is leaning',[[1,'Out of gear'],[2,'Gentle reverse, back the way we came','She is still pushing forward. Out of gear.'],[3,'Push off the bank with the pole','Try the easy way first. Reverse.'],[4,'Both of us onto the side that floats','Before that, the pole.'],[5,'Keep to the deep middle','We are not off the mud yet.']]);
LIST(32,'Going backwards','Straight, if you please',[[1,'Stop, and look behind you'],[2,'Tiller over','Look where you are going first.'],[3,'A short burst ahead, to point her','With the tiller straight she points nowhere new.'],[4,'Back into reverse, slowly','Which way is she pointing? Point her first.'],[5,'When the stern walks left, point her again','She has not walked anywhere yet.']]);
LIST(33,'A windy mooring','It is blowing off the bank',[[1,'Keep the power on'],[2,'Nose a little into the wind','With no power the rudder is asleep.'],[3,'Bow in first','We are still sliding sideways. Nose into the wind.'],[4,'A rope ashore, quickly','You would have to jump. Bow in first.'],[5,'Stern in, and tie her','Hold the bow, or she blows away.'],[6,'Tea, until it drops','Is she tied? Then not yet.']]);
LIST(34,'Dressed for travelling','Casting off',[[1,'Ropes in'],[2,'Lift the side fenders','While we are still tied, they are working. Ropes first.'],[3,'Look at the bow button and its weak link','The side fenders first. They are about to touch the water.'],[4,'Away','One moment, Signore. You have not finished.']]);
LIST(35,'Over the aqueduct','Sixty feet up',[[1,'Slow down and look across'],[2,'Wait if there is a boat on it','How do you know? Look first.'],[3,'On, slowly, down the middle','Is it our turn? Wait and see.'],[4,'Look at the view, but do not stop','We are not on it yet.'],[5,'Off the far end before you speed up','Hurry in a stone trough and she only sits lower.']]);
// Beau 2026-12-24, on trial: one attempt at each lesson's scone. "He doesnt have to get it all right to learn it. The second time he attempts it, there's no points allocated.
// It's just something that is done in the game". The first wrong step, or a finished list, uses the attempt; after that the job is done with no score and no score card.
// To score every go again, set ONE_TRY to false.
const ONE_TRY=true, lsnOf=id=>id==='lock'?1:DUTY[id].n[0], tried=n=>ONE_TRY&&!!teaSt().tried[n];
const tryUse=id=>{ const t=teaSt(), n=lsnOf(id); if(!t.tried[n]) t.tried[n]=day(); };
const dutyOf=n=>n===1?'lock':Object.keys(DUTY).find(k=>DUTY[k].n[0]===n);
// Beau 2026-12-24: "ten cream teas is the perfect score": 40 lessons, four perfect scores to a tea
const TEN=10, teasN=()=>Math.min(TEN,Math.floor(perfN()/4));
const teaTen=()=>{ const n=teasN(); return `<div class="ten" role="img" aria-label="${n} of ${TEN} Cream Teas earned">${Array.from({length:TEN},(_,i)=>`<i class="${i<n?'on':''}">${i<n?`<img src="${TEA_PIC[4]}" alt="" onerror="this.remove()">`:''}</i>`).join('')}</div><div class="tenl">${n>=TEN?'Ten Cream Teas. The perfect score.':n+' of ten Cream Teas earned. Ten is the perfect score.'}</div>`; };
const perfN=()=>LSN_DATA.filter(L=>teaSt().perf[L.n]).length;
// a lesson has just been taught: its own list follows. Lessons with a real job (water, tunnel, lock...) wait for the job.
function listNext(){ const t=teaSt(), seen=S.lsn&&S.lsn.seen||{}; if(!t.asked){ t.asked={}; for(const n in seen) if(!seen[n].later) t.asked[n]=1; return false; }
  const bk=document.getElementById('lbk'); if(bk&&bk.classList.contains('on')) return false;
  for(const n in seen){ if(seen[n].later||t.asked[n]) continue; t.asked[n]=1; if(DUTY['l'+n]&&!t.perf[n]){ listOpen(+n); return true; } } return false; }
function listOpen(n){ const id=dutyOf(n); if(!DUTY[id]) return; dutyOpen(id,()=>{},()=>{ if(!teaSt().best[id]) log('Figaro: "Another time, then. The list is in your book, Signore."'); }); if(TEA.on) TEA.on.free=1; }
const TEA={on:null,pk:null,im:{},a:null,wait:0,n:0};
function teaSt(){ const t=S.tea||(S.tea={p:0}); if(!t.best) t.best={}; if(!t.done) t.done={}; if(!t.tried) t.tried={}; if(!t.perf){ t.perf={}; for(const k in t.best) if(t.best[k]===10){ if(k==='lock') t.perf[1]=1; else if(DUTY[k]) t.perf[DUTY[k].n[0]]=1; } } for(const n in t.perf) if(!t.tried[n]) t.tried[n]=1; if(t.due==null) t.due=t.p>=4?1:0; return t; }
function teaPack(){ if(TEA.pk) return; TEA.pk={}; for(const k in TEA_PIC){ const i=new Image(); i.onload=()=>{ TEA.im[k]=1; }; i.src=TEA_PIC[k]; } fetch('audio/tea.json').then(r=>r.ok?r.json():null).then(j=>{ if(j) TEA.pk=j; }).catch(()=>{}); }
function teaHush(){ if(TEA.a){ TEA.a.onended=TEA.a.onerror=null; try{ TEA.a.pause(); }catch(e){} } }
function teaVoice(k,done){ teaHush(); let on=true; try{ on=voxOn(); }catch(e){} const b=on&&TEA.pk&&TEA.pk[k]; if(!b){ return false; } try{ voxStop(); }catch(e){} const a=TEA.a||(TEA.a=new Audio()); a.src='data:audio/mpeg;base64,'+b; a.volume=1; a.onended=done||null; a.onerror=done||null; a.play().catch(()=>{ if(done) setTimeout(done,2500); }); return true; }
// the plate, drawn: a scone, two scones, the jam, the cream
function teaPlate(n,w){ const sc=(x,y,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><ellipse cx="0" cy="21" rx="33" ry="6" fill="#6b4a2a" opacity=".25"/><path d="M-30 2 C-33 14 -31 21 -25 22 C-9 26 10 26 25 22 C31 20 33 13 30 2Z" fill="#e2b877"/><path d="M-30 6 C-12 11 12 11 30 6 L30 10 C12 15 -12 15 -30 10Z" fill="#f4dcae"/><path d="M-31 3 C-34 -12 -19 -20 0 -20 C19 -20 34 -12 31 3 C16 9 -16 9 -31 3Z" fill="#c98740"/><path d="M-26 -3 C-24 -13 -12 -17 2 -17 C15 -17 25 -12 27 -4 C15 -9 -12 -10 -26 -3Z" fill="#e0a65c" opacity=".85"/><g fill="#5a3320"><ellipse cx="-12" cy="17" rx="2.6" ry="1.8"/><ellipse cx="9" cy="18" rx="2.6" ry="1.8"/><ellipse cx="20" cy="13" rx="2" ry="1.5"/><ellipse cx="-3" cy="-7" rx="2.2" ry="1.4" opacity=".7"/></g></g>`;
  const gh='opacity=".16" style="filter:grayscale(1)"', at=(i,g)=>`<g ${n>=i?(n===i?'class="tnew"':''):gh}>${g}</g>`;
  return `<svg viewBox="0 0 320 150" width="${w||320}" role="img" aria-label="${n?TEA_N[Math.min(4,n)]:'An empty plate'}"><ellipse cx="160" cy="128" rx="140" ry="15" fill="#3b2a18" opacity=".14"/><ellipse cx="160" cy="116" rx="138" ry="23" fill="#fdfaf2" stroke="#c9b48d"/><ellipse cx="160" cy="114" rx="126" ry="19" fill="none" stroke="#1f5a5c" stroke-width="2"/><ellipse cx="160" cy="113" rx="100" ry="13" fill="#f3ecdc"/>`+
  at(3,`<g transform="translate(76 78)"><path d="M-21 -20 L21 -20 L18 28 C10 33 -10 33 -18 28Z" fill="#9c1f2c"/><path d="M-21 -20 L21 -20 L18 28 C10 33 -10 33 -18 28Z" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/><path d="M-15 -14 L-13 22" stroke="#fff" stroke-opacity=".55" stroke-width="3" stroke-linecap="round"/><ellipse cx="0" cy="-20" rx="21" ry="5.5" fill="#c22f3d" stroke="#f1e4d6"/><path d="M4 -21 L25 -50" stroke="#b9b4a8" stroke-width="3.4" stroke-linecap="round"/><rect x="-13" y="-4" width="26" height="15" rx="2" fill="#fbf3df"/><path d="M-8 3.5 h16" stroke="#7a5a2c" stroke-width="1.4"/></g>`)+
  at(4,`<g transform="translate(246 86)"><path d="M-27 -10 C-26 14 -14 23 0 23 C14 23 26 14 27 -10Z" fill="#1f5a5c"/><path d="M-20 -4 C-18 9 -11 16 -4 18" stroke="#8fc0bd" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/><ellipse cx="0" cy="-10" rx="27" ry="7" fill="#e9dcbd"/><path d="M-25 -11 C-27 -25 -12 -22 -9 -30 C-4 -41 12 -36 11 -27 C20 -29 28 -20 25 -10 C12 -5 -12 -5 -25 -11Z" fill="#fff8e4"/><path d="M-13 -17 C-6 -24 4 -24 12 -18 M-4 -29 C1 -32 6 -31 7 -27" stroke="#e3cf9f" stroke-width="2" fill="none" stroke-linecap="round"/></g>`)+
  at(2,sc(187,85,5))+at(1,sc(137,91,-4))+'</svg>'; }
function teaUI(cls,html){ let el=document.getElementById('tea'); if(!el){ el=document.createElement('div'); el.id='tea'; document.body.appendChild(el); el.addEventListener('click',e=>{ const b=e.target.closest('button'); e.stopPropagation(); if(b) teaPick(b.dataset.t); else if(TEA.on&&TEA.on.line) TEA.on.line(); }); } el.className=cls; el.innerHTML='<div class="tc" role="dialog" aria-modal="true">'+html+'</div>'; return el; }
function teaClose(){ teaHush(); clearTimeout(TEA.tm); const el=document.getElementById('tea'); if(el) el.remove(); TEA.on=null; lastPanel=''; updateHUD(true); }
// the running count: creams lined up for the pub, and what is left over on the plate now
function teaCount(){ const t=teaSt(), L=t.p<4?t.p:0, w=[]; if(t.due) w.push(t.due+(t.due>1?' creams':' cream')+' lined up'); if(L) w.push(L===1?'one scone':L===2?'a Devonshire Double':'a Hat-trick with jam'); return {due:t.due,left:L,txt:w.join(', plus ')}; }
function teaRow(){ const c=teaCount(), one=(n,x,l)=>`<span><img src="${TEA_PIC[n]}" alt="" onerror="this.remove()"><b>${x}</b>${l}</span>`; return c.txt?`<div class="trow">${c.due?one(4,c.due,c.due>1?'Creams lined up':'Cream lined up'):''}${c.left?one(c.left,1,TEA_N[c.left]):''}</div>`:''; }
// a list to tick through; go(score) runs when it is finished, no() when it is left
function dutyOpen(id,go,no){ const D=DUTY[id], x=D.x().map((q,i)=>({...q,i,ok:0})); teaPack(); for(const k in keys) keys[k]=0; const o=x.slice(); do{ for(let i=o.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [o[i],o[j]]=[o[j],o[i]]; } }while(o.every((q,i)=>!i||q.r>=o[i-1].r));
  TEA.on={k:'duty',id,D,x,o,m:0,go,no,sc:!tried(lsnOf(id)),msg:tried(lsnOf(id))?'No points this time, Signore. Just the job.':ONE_TRY?'One try for the scone, Signore. Take your time.':'Tick them in the right order, Signore.',bad:-1}; S.ffwd=1; dutyDraw(); }
function dutyDraw(){ const d=TEA.on, n=d.x.filter(q=>q.ok).length; teaUI('duty',`<small>${d.D.s}</small><h2>${d.D.t}</h2><ol>${d.o.map((q,i)=>`<li><button data-t="${i}" class="${q.ok?'ok':d.bad===i?'bad':''}" ${q.ok?'disabled':''}><i>${q.ok?q.ok:''}</i><span>${q.t}</span>${q.ok?'':`<kbd>${i+1}</kbd>`}</button></li>`).join('')}</ol><p class="${d.bad>=0?'no':''}" aria-live="polite"><b>Figaro</b>${d.msg}</p><footer><span>${n} of ${d.x.length} done${d.sc&&d.m?', '+d.m+(d.m>1?' slips':' slip'):''}</span><button data-t="skip" class="q">Leave the list</button></footer>`); }
function teaPick(t){ const d=TEA.on; if(!d) return; if(d.k==='scene'){ if(t==='skip') d.end(); else d.line(); return; } if(d.k==='res'){ const f=d.then; teaClose(); if(f) f(); return; }
  if(t==='skip'){ const f=d.no; teaClose(); if(f) f(); return; } const q=d.o[+t]; if(!q||q.ok) return;
  if(d.x.some(z=>!z.ok&&z.r<q.r)){ d.m++; d.bad=+t; d.msg=q.y; if(d.sc) tryUse(d.id); dutyDraw(); teaVoice('no'+(1+(TEA.n++)%3)); return; }
  q.ok=d.x.filter(z=>z.ok).length+1; d.bad=-1; d.msg=d.x.every(z=>z.ok)?'Finito.':['Sì.','Bene.','Esatto.','Avanti.','Va bene.'][q.ok%5]; dutyDraw(); if(d.x.every(z=>z.ok)){ const g=d.go, m=d.m, sc=d.sc, id=d.id, T=d.D.t; teaClose(); g(); if(sc) teaScore(id,T,m); else log('Figaro: "Fatto, Signore. All done."'); } }
// the score: ten, less two for every slip. Each lesson earns its scone once, the first time its list is perfect
function teaScore(id,title,m){ const t=teaSt(), s=Math.max(1,10-2*m); t.best[id]=ONE_TRY?s:Math.max(t.best[id]||0,s); let k; const n=lsnOf(id), first=!m&&!t.perf[n]; tryUse(id); if(first) t.perf[n]=day(); if(!m){ if(first){ t.p=t.p>=4?1:t.p+1; k='p'+t.p; if(t.p===4) t.due++; if(perfN()===TEN*4) k='ten'; } else k='again'; S.happy=clamp(S.happy+3,0,100); } else k=s>=6?'near':'poor';
  const L=TEA_X[k][0][1]; log('Figaro: "'+(m?['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine'][s]+' out of ten. ':'')+L+'"',m?'warn':'big'); if(first&&t.p===4) diary(k==='ten'?'Ten Cream Teas. Forty lessons, every one of them perfect. Figaro shook my hand.':'Four perfect scores. Figaro owes me a Cream Tea at the next pub.');
  TEA.q={title,s,k,L}; }
function teaShow(){ const r=TEA.q; TEA.q=null; const t=teaSt(); teaPack(); for(const k in keys) keys[k]=0; TEA.on={k:'res'}; S.ffwd=1; const pic=r.s===10&&r.k!=='again'&&TEA.im[t.p]?TEA_PIC[t.p]:''; teaUI('res'+(pic?' award':''),`${pic?`<img src="${pic}" alt="Figaro and Arthur admire ${TEA_N[t.p].toLowerCase()}">`:''}<small>${r.title}</small><h2 class="${r.s===10?'gold':''}">${r.s}<em>out of ten</em></h2>${pic?'':teaPlate(t.p,300)}<h3>${r.k==='ten'?'Ten Cream Teas':r.k==='again'?'Perfect again':r.s===10?TEA_N[t.p]:(t.p?'On the plate: '+TEA_N[t.p]:'No scone this time')}</h3><p><b>Figaro</b>${r.L}</p>${t.due>(t.p===4?1:0)?teaRow():''}<footer><span>${t.p<4?(4-t.p)+' more perfect '+(4-t.p>1?'scores':'score')+' to '+(t.due?'another cream':'a Cream Tea'):(r.k==='ten'?'The perfect score':teasN()+' of ten Cream Teas earned')}</span><button data-t="go">Carry on</button></footer>`); teaVoice(r.k); }
// Arthur and Figaro talking: the opening, and the tea itself
function teaScene(key,n,end){ const X=TEA_X[key]; teaPack(); for(const k in keys) keys[k]=0; let i=-1; const d=TEA.on={k:'scene'}; S.ffwd=1;
  d.end=()=>{ teaClose(); if(end) end(); }; d.line=()=>{ clearTimeout(TEA.tm); if(TEA.on!==d) return; if(++i>=X.length) return d.end(); const [w,t]=X[i], pl=key==='pre'?(i===0||i===9?4:0):n; teaUI('scene '+(w==='A'?'a':'f'),`<div class="pl">${teaPlate(pl,300)}</div><p><b>${w==='A'?'Arthur':'Figaro'}</b>${t}</p><footer><span>${i+1} of ${X.length}</span><button data-t="skip" class="q">Skip</button><button data-t="n">${i<X.length-1?'Next':'Carry on'}</button></footer>`); const nx=()=>{ if(TEA.on===d) TEA.tm=setTimeout(d.line,450); }; if(!teaVoice(key+(X.length>1?i:''),nx)) TEA.tm=setTimeout(d.line,2200+t.length*55); }; d.line(); }
function teaPub(){ const t=teaSt(); if(t.due>0) teaScene('pub',4,()=>{ t.due--; if(t.p>=4) t.p=0; t.had=(t.had||0)+1; S.happy=clamp(S.happy+18,0,100); S.energy=clamp(S.energy+15,0,100); log('A Cream Tea, properly earned: two scones, jam, and cream on the side. '+(t.due?'There '+(t.due>1?'are '+t.due+' more teas':'is another tea')+' owed at the next pub.':'The plate goes back clean.'),'big'); diary('A Cream Tea at last. One scone with the jam first, one with the cream.'); try{ save(); }catch(e){} });
  else if(t.pre&&S.lsn&&Object.keys(S.lsn.seen||{}).length) crfSay(t.p?TEA_N[t.p]+', so far. '+(4-t.p)+' more perfect '+(4-t.p>1?'scores':'score')+', Signore, and they will bring the whole Cream Tea.':'No Cream Tea yet, Signore. Four perfect scores first.'); }
// ---- the lock: the same kind of list, ticked by the work itself. A step the lock refuses is a step out of order ----
function lkList(){ const v=S.lockVisit, c=crfSt(); if(!v||S.auto||!crfOn(1)) return null; const k=LOCKS[v.i]; if(k.upc>=0||k.dn>=0) return null; if(c.lk&&c.lk.i===v.i&&c.lk.sd===v.side) return c.lk;
  const up=(k.highX-k.lowX)*(S.dir||1)>0, x=up?[['in','Bottom gates open, and in she goes'],['sh','Bottom gates shut behind you'],['pd','Wind up the top paddles'],['pw','Pawl in the teeth, windlass off'],['op','Top gates open'],['cl','Out, and close up behind you']]:[['in','Top gates open, and in she goes'],['sh','Top gates shut behind you'],['ln','Forward of the white line'],['pd','Wind up the bottom paddles'],['pw','Pawl in the teeth, windlass off'],['op','Bottom gates open'],['cl','Out, and close up behind you']];
  const y=x.filter(q=>(q[0]!=='pw'||crfOn(24))&&(q[0]!=='ln'||crfOn(23))), o=y.map(q=>q[0]); for(let i=o.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [o[i],o[j]]=[o[j],o[i]]; }
  return c.lk={i:v.i,sd:v.side,up,x:y,o,ok:{},m:0,sc:!tried(1)}; }
function lkTick(){ const l=lkList(); if(!l) return; const s=S.locks[l.i], K=l.ok, inb=boatInChamber(l.i), A=l.up?'tLo':'tHi', P=l.up?'pHi':'pLo', B=l.up?'tHi':'tLo'; const set=k=>{ if(!K[k]&&l.x.some(q=>q[0]===k)){ K[k]=1; lastPanel=''; } };
  if(inb) set('in'); if(K.in&&inb&&!s[A]) set('sh'); if(K.sh&&!l.up&&inb&&!crfOver(l.i)) set('ln'); else if(K.ln&&!K.pd&&crfOver(l.i)){ K.ln=0; lastPanel=''; } if(K.sh&&inb&&s[P]) set('pd'); if(K.pd&&s[B]) set('op'); }
function lkSlip(t){ const l=S.crf&&S.crf.lk; if(l&&!l.end){ l.m++; if(l.sc) tryUse('lock'); l.msg=t||'Wrong order, Arthur.'; teaPack(); teaVoice('no'+(1+(TEA.n++)%3)); lastPanel=''; } }
function lkEnd(i){ const c=crfSt(), l=c.lk; if(!l||l.i!==i||l.end) return; l.end=1; if(l.ok.pd){ l.ok.cl=1; if(l.sc) teaScore('lock',String(LOCKS[i].name||'The lock').replace(/ \(lock.*/,''),l.m); } c.lk=null; }
function lkHTML(){ const l=lkList(); if(!l) return ''; const T={}; for(const q of l.x) T[q[0]]=q[1]; return `<div class="lk"><b>${ONE_TRY&&l.sc?'Working the lock: one try for the scone':'Working the lock, in the right order'}</b>${l.o.map(k=>`<div class="${l.ok[k]?'ok':''}"><i></i>${T[k]}</div>`).join('')}${l.m?`<em>${l.sc?l.m+(l.m>1?' slips. ':' slip. '):''}${l.msg}</em>`:''}</div>`; }
const teaHold=()=>!!TEA.on;
const _teaLsn=lsnFrame; lsnFrame=function(dt){ if(TEA.on||TEA.q) return; _teaLsn(dt); };
const _teaPubE=pubEnter; pubEnter=function(p){ const was=PUB; _teaPubE(p); if(PUB&&!was&&PERI) TEA.pub=2; };
const _teaKill=startGame; startGame=function(f){ if(TEA.on) teaClose(); TEA.q=null; TEA.wait=0; TEA.pub=0; return _teaKill(f); };
function teaFrame(dt){ if(!S||!PERI||(S.crf&&S.crf.off)) return; teaPack(); if(TEA.on) return; lkTick(); const t=teaSt();
  if(TEA.pub>0&&PUB){ TEA.pub-=dt; if(TEA.pub<=0){ TEA.pub=0; teaPub(); } return; }
  if(crfBusy()||(typeof VX!=='undefined'&&(VX.ch||VX.speaking))||(typeof elModalOpen==='function'&&elModalOpen())){ return; }
  if(TEA.q&&!crfSt().hang) return teaShow();
  if(!crfSt().hang&&!crfSt().pawl&&listNext()) return;
  if(!t.pre&&!(typeof DUO!=='undefined'&&(DUO.cur||DUO.q.length))&&!S.inside){ TEA.wait+=dt; if(TEA.wait>12){ t.pre=day(); teaScene('pre',0,()=>log('Four perfect scores earn a Cream Tea at the pub. ‘Summat Figaro Learn’d Me’ keeps the count.','good')); } } }
window.addEventListener('keydown',e=>{ if(!TEA.on||e.ctrlKey||e.metaKey) return; const k=(e.key||'').toLowerCase(); if(k==='tab') return; e.stopImmediatePropagation(); e.preventDefault(); if(e.repeat) return; if(k==='escape') teaPick(TEA.on.k==='res'?'go':'skip'); else if(TEA.on.k!=='duty'){ if(k===' '||k==='enter') teaPick('go'); } else if(/^[1-9]$/.test(k)) teaPick(String(+k-1)); else if((k===' '||k==='enter')&&document.activeElement&&document.activeElement.dataset&&document.activeElement.dataset.t) teaPick(document.activeElement.dataset.t); },true);
{ const st=document.createElement('style'); st.textContent=`#tea{position:fixed;inset:0;z-index:9000;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(20,14,8,.38)}#tea.scene{align-items:flex-end;padding-bottom:6vh;background:linear-gradient(rgba(20,14,8,0) 30%,rgba(20,14,8,.55))}
#tea .tc{box-sizing:border-box;width:min(520px,100%);max-height:94vh;overflow:auto;background:#f5ecd8;color:#33261a;border-radius:6px;padding:22px 26px 18px;box-shadow:0 18px 60px rgba(0,0,0,.45),inset 0 0 60px rgba(150,110,50,.16);font:17px/1.45 Georgia,'Times New Roman',serif}#tea.scene .tc{width:min(640px,100%)}
#tea small{display:block;color:#6f5530;font-style:italic;font-size:15px}#tea h2{margin:2px 0 12px;font-size:28px;font-weight:600;line-height:1.15;color:#1c4b4d}#tea ol{list-style:none;margin:0;padding:0;border-top:1px solid #d3bd93}#tea li{border-bottom:1px solid #d3bd93}
#tea li button{display:flex;align-items:center;gap:12px;width:100%;min-height:46px;padding:7px 4px;background:none;border:0;font:inherit;color:inherit;text-align:left;cursor:pointer}#tea li button:hover:not(:disabled){background:rgba(31,90,92,.09)}#tea li span{flex:1}#tea li i{flex:none;width:25px;height:25px;border:2px solid #7a5a2c;border-radius:50%;display:flex;align-items:center;justify-content:center;font:600 14px Georgia,serif}#tea li .ok{color:#6f624c;cursor:default;opacity:1}#tea li .ok i{background:#1f5a5c;border-color:#1f5a5c;color:#fff}#tea li .bad{animation:teab .35s;background:rgba(160,50,30,.1)}#tea li .bad i{border-color:#a0321e}#tea li kbd{font:12px system-ui,sans-serif;color:#6f5530;background:none;border:1px solid #c9b48d;border-radius:4px;padding:1px 6px}
#tea p{margin:14px 0 0;min-height:3em}#tea p b{display:block;font-size:14px;color:#7a5a2c}#tea p.no{color:#8a2a18}#tea footer{display:flex;align-items:center;gap:10px;margin-top:12px;font-size:14px;color:#6f5530}#tea footer span{flex:1}#tea footer button{min-height:40px;padding:6px 18px;border-radius:5px;border:1px solid #1f5a5c;background:#1f5a5c;color:#fff;font:600 15px Georgia,serif;cursor:pointer}#tea footer .q{background:none;color:#4a3a26;border-color:#b79d6c}#tea button:focus-visible{outline:3px solid #c98740;outline-offset:1px}
#tea.res .tc{text-align:center}#tea.res p{min-height:0}#tea.res footer{text-align:left}#tea.res h2{font-size:64px;line-height:1;margin:6px 0 4px}#tea.res h2 em{font-size:18px;font-weight:400;margin-left:8px;color:#6f5530}#tea.res h2.gold{color:#a8701c}#tea.award .tc{overflow:visible;margin-top:min(230px,30vh);padding-top:min(170px,22vh);position:relative}#tea.award img{position:absolute;left:50%;top:0;width:min(400px,52vh,86vw);height:auto;margin-left:calc(min(400px,52vh,86vw)/-2);margin-top:calc(min(400px,52vh,86vw)*-.6);filter:drop-shadow(0 14px 22px rgba(0,0,0,.5));animation:teap .75s cubic-bezier(.2,.9,.3,1.3) both}#tea.award h2{font-size:44px}#tea.res h3{margin:4px 0 0;font-size:25px;font-weight:600}#tea svg{max-width:100%;height:auto}#tea .tnew{animation:tean .7s cubic-bezier(.2,.9,.3,1.2) both}#tea.scene .pl{text-align:center}#tea.scene p{font-size:21px;margin-top:6px}#tea.scene.a p b{color:#1f5a5c}
@keyframes teap{from{transform:scale(.3) rotate(-14deg);opacity:0}}@keyframes teab{25%{transform:translateX(-5px)}60%{transform:translateX(5px)}}@keyframes tean{from{transform:translateY(-26px);opacity:0}}@media(prefers-reduced-motion:reduce){#tea *{animation:none!important}}
.ten{display:flex;flex-wrap:wrap;justify-content:center;gap:7px;margin:16px auto 6px}#lbk .cf .ten i{flex:none;display:block;margin:0;padding:0;box-sizing:border-box;width:38px;height:38px;border-radius:50%;border:2px dashed #b79d6c}#lbk .cf .ten i.on{border:2px solid #a8701c;background:#a8701c}#lbk .ten img{display:block;width:100%;height:100%;border-radius:50%;object-fit:cover;margin:0;box-shadow:none}.tenl{font-weight:600;margin-bottom:4px}@media(max-width:480px){.ten{max-width:220px}}.trow{display:flex;justify-content:center;flex-wrap:wrap;gap:8px 26px;margin:12px 0 8px}.trow span{display:flex;align-items:center;gap:8px;font:600 16px Georgia,serif;color:#33261a}.trow img,#tea.award .trow img{position:static;width:58px;height:58px;margin:0;animation:none;filter:none}#lbk .cf .trow b,.trow b{display:inline;margin:0;font:700 27px Georgia,serif;color:#a8701c;letter-spacing:0}#panel .tcount{display:flex;align-items:center;gap:10px;margin:0 0 8px;font:15px/1.3 Georgia,serif;color:#f1dcae}#panel .tcount img{width:42px;height:42px}
@media(max-width:480px){.trow{gap:4px 14px}.trow span{font-size:14px;gap:6px}.trow img,#tea.award .trow img{width:38px;height:38px}#tea.award>.tc>img{width:68vw;margin-left:-34vw;margin-top:-41vw}#tea.award .tc{padding-top:30vw}}@media(max-height:600px){#tea.award .tc{margin-top:21vh;padding:19vh 26px 10px}#tea.award>.tc>img{width:42vh;margin-left:-21vh;margin-top:-23vh}#tea.award .trow{margin:4px 0 0}#tea.award .trow img{width:30px;height:30px}#tea.award h2{font-size:32px;margin:0}#tea.award p{margin-top:4px}#tea.award footer{margin-top:4px}}
#panel .lk{margin:0 0 8px;padding:8px 10px;border-radius:6px;background:rgba(245,236,216,.96);color:#33261a;font:14px/1.35 Georgia,serif}#panel .lk b{display:block;margin-bottom:4px;color:#1c4b4d}#panel .lk div{display:flex;gap:8px;align-items:center;padding:2px 0}#panel .lk i{flex:none;width:13px;height:13px;border:1.5px solid #7a5a2c;border-radius:50%}#panel .lk .ok{color:#6f624c}#panel .lk .ok i{background:#1f5a5c;border-color:#1f5a5c}#panel .lk em{display:block;margin-top:4px;color:#8a2a18}`; document.head.appendChild(st); }
//</CRAFT>
