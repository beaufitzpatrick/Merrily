//<LOOK>
// Arthur's look along the journey, stage by stage as Beau set it out (2026-12-24): "After foulridge tunnel, Arthur emerges with Merrily's vest on but still only stubble. At Burnley, they moor up for 14 days.
// That's when the mooring for 14 days lesson kicks in. When they come out of that break, Arthur has his classic beard. When they hit Blackburn and every stop after that, you can buy a scarf for Arthur to wear.
// After Wigan, you can buy Arthur's beret, making up his full transformation by Wigan. From Wigan, he has a 14 day beard. By level 2, he has a fully long beard that he has in his standard triptych"
// 0 the office suit; 1 Merrily's waistcoat, stubble; 2 the 14 day beard; 3 and his scarf; 4 and his beret; 5 Beau's Arthur with the long beard (Level 2 and on).
// He never changes in plain sight: the picture goes dark, or he is below, asleep or in a pub, or the camera cuts.
const ALK={now:-1,T:['asuit','astub','avest','ascarf','aberet'],asked:{},FULL:5,dark:0,PRICE:{s:12,h:18}};
function alkSt(){ const k=S.cruise||S; if(!k.lk){ k.lk={}; if(WORLD==='ll'){ const f=alkFoul(), p=PL('bnl'); if(k.alk===2) k.lk.full=1; if(f&&S.x<f.x0) k.lk.v=1; if(p&&S.x<p.x-400){ k.lk.v=k.lk.b=k.lk.stay=1; } } } return k.lk; }
function alkFoul(){ return TUNNELS.find(t=>/^Foulridge/.test(t.name||t.n||'')); }
function alkWant(){ if(PG==='f'||(typeof L3!=='undefined'&&L3.on)||WORLD==='lt') return 5; if(!S) return 0; const k=alkSt(); return k.full?5:!k.v?0:!k.b?1:!k.s?2:!k.h?3:4; }
function alkHidden(){ return !!(ALK.dark||(S&&(S.inside||S.zz||(typeof PUB!=='undefined'&&PUB)))); }
function alkFetch(i){ const n=ALK.T[i]; if(!n||ALK.asked[n]) return; ALK.asked[n]=1; meshFetch(n,'art/arthur-'+n.slice(1)+'-mesh.png',n==='aberet'?'art/arthur-tex.webp':'art/arthur-'+n.slice(1)+'-tex.webp'); }
function alkReady(i){ return i>=ALK.FULL||GLR.meshOk(ALK.T[i]); }
function alkTry(ok){ const w=alkWant(); if(w===ALK.now) return; alkFetch(w); if(ok&&alkReady(w)) ALK.now=w; }
function alkMesh(cx,cz){
  alkTry(ALK.now<0||alkHidden()||(ALK.cx!=null&&Math.hypot(cx-ALK.cx,cz-ALK.cz)>12));
  ALK.cx=cx; ALK.cz=cz; if(ALK.now<0){ if(!ALK.t0) ALK.t0=Date.now(); return Date.now()-ALK.t0<90000?'':'art'; }   /* his suit is still on its way from the server: better no Arthur for a moment than the wrong one */
  return ALK.now>=ALK.FULL?'art':ALK.T[ALK.now]; }
// the picture goes dark, he changes, and it comes back once his new look has arrived
function alkFade(mid,done,txt,hold){ if(ALK.dark||ALK.fading) return false; ALK.fading=1; let el=document.getElementById('alkF'); if(!el){ el=document.createElement('div'); el.id='alkF'; el.style.cssText='position:fixed;inset:0;z-index:60;background:#050807;opacity:0;transition:opacity .7s;pointer-events:none;display:flex;align-items:center;justify-content:center;text-align:center;color:#eadfc4;font:italic 26px Georgia,serif;padding:24px'; document.body.appendChild(el); }
  el.textContent=txt||''; void el.offsetWidth; el.style.opacity=1; if(txt) el.style.pointerEvents='auto';
  setTimeout(()=>{ ALK.dark=1; try{ mid(); }catch(e){ console.warn('look',e); } const t0=Date.now(), go=()=>{ alkTry(true); if((ALK.now!==alkWant()&&Date.now()-t0<8000)||Date.now()-t0<(hold||350)) return setTimeout(go,120); ALK.dark=0; ALK.fading=0; el.style.opacity=0; el.style.pointerEvents='none'; lastPanel=''; if(done) done(); }; go(); },760);
  return true; }
function alkBusy(){ try{ if(LSN.on||LSN.ask) return true; }catch(e){} return !!(SCENE||S.foot||S.inside||S.zz||(typeof PUB!=='undefined'&&PUB)||(typeof VX!=='undefined'&&VX.ch)); }
// the fourteen days at Burnley still lie ahead: Lesson 25 waits for them
function alkStayAhead(){ if(!S||WORLD!=='ll') return false; const k=alkSt(), p=PL('bnl'); return !k.full&&!k.stay&&!!p&&S.x>p.x-400; }
function alkTick(){ if(!S||PG==='f'||(typeof L3!=='undefined'&&L3.on)||ALK.fading) return; const L=document.getElementById('land'); if(L&&L.classList.contains('on')) return;
  if(WORLD==='lt'){ const k=S.cruise&&alkSt(); if(k&&!k.full){ if(k.v&&(!k.s||!k.h)) log('Figaro has had '+(!k.s&&!k.h?'a scarf and a beret':!k.s?'a scarf':'a beret')+' put by for Arthur since Wigan. He wears '+(!k.s&&!k.h?'both':'it')+' now, and his beard has come in properly.'); k.v=k.b=k.s=k.h=k.stay=k.full=1; } return; }
  if(ALK.now>=0&&alkHidden()) alkTry(true);   // he is not drawn while below, asleep or in the pub, so the change is made from here
  if(WORLD!=='ll') return; const k=alkSt(); if(k.full) return; if(ALK.now>=0&&ALK.now===alkWant()) alkFetch(ALK.now+1);
  if(!k.v){ const f=alkFoul(); if(!f) return; const u=(S.x-f.x0)/(f.x1-f.x0), say_=()=>{ log('In the dark under Foulridge, Arthur has hung up his suit jacket and put on Merrily\'s waistcoat. He has not shaved since Skipton.'); try{ diary('Put on Merrily\'s waistcoat in Foulridge Tunnel.'); }catch(e){} };
    if(u>0.2&&u<0.7&&!alkBusy()) alkFade(()=>{ k.v=1; },say_); else if(u<=0){ k.v=1; say_(); } return; }
  if(!k.stay) return alkBurnley(k);
  if(S.moored&&!S.foot&&(!k.s||!k.h)&&!alkBusy()){ const p=placeNear(S.x), g=!k.s?'s':'h', w=k.win||(k.win={}); if(p&&!w[g+p.id]&&alkShop(p).includes('data-arg="'+g+'"')){ w[g+p.id]=1; const t=g==='s'?'a wine-red scarf':'a tweed beret'; log('There is '+t+' in a shop window at '+(p.short||p.name)+'. It would suit Arthur. Look on the Town page.','big'); toast('For Arthur: '+t); } } }
function alkBurnley(k){ const p=PL('bnl'); if(!p) return; const d=S.x-p.x; if(d>700) return;
  if(d<-2500){ k.stay=k.b=1; return; }
  if(!k.told){ k.told=1; log('Burnley ahead. Figaro wants to rest here for fourteen days, the most the Trust allows. Moor up (M) when you reach the wharf.','big'); toast('Moor up at Burnley'); }
  if(S.zz&&d<0){ try{ zzWake(1); }catch(e){} return; }
  if(!S.moored&&d<-90&&!alkBusy()&&!k.on){ S.throttle=0; S.speed=0; alkFade(()=>{ for(const o of [0,-20,20,-40,40,-60,60,-80,90,120]){ S.x=p.x+o; if(!canMoorHere()) break; } S.speed=0; S.throttle=0; S.moored=true; k.on=Date.now(); log('Arthur was for pressing on, but Figaro has brought her in to the visitor moorings at Burnley.'); }); return; }
  if(!S.moored||Math.abs(d)>300) return; if(!k.on) k.on=Date.now(); if(ALK.on!==k.on){ ALK.on=k.on; ALK.t1=Date.now(); } if(alkBusy()) return;
  const w=Date.now()-ALK.t1, st=lsnSt(); let quiet=true; try{ quiet=!lsnBreath()&&!lsnTeaFirst(); }catch(e){}
  if(!st.seen[25]&&LSN_DATA.some(l=>l.n===25)&&(quiet||w<90000)){ if(quiet&&w>1800) lsnAsk(25); return; }
  if(w<1800) return; S.throttle=0; S.speed=0;
  alkFade(()=>alkFortnight(k),()=>{ log('Fourteen days at Burnley have gone by. The cupboards are full, the water is fresh and Arthur has a proper beard. Time to cast off: the rule is the rule.','good'); try{ diary('Fourteen days moored at Burnley. Arthur has let his beard grow.'); }catch(e){} try{ save(); }catch(e){} try{ updateHUD(true); }catch(e){} },'Fourteen days at Burnley',3400); }
function alkFortnight(k){ S.moored=true; k.b=k.stay=1; delete k.on; const T1=(Math.floor(S.T/1440)+14)*1440+510; let d0=day(); for(const q of S.deliveries||[]) q.due+=14;
  while(S.T<T1){ const a=S.T; S.T=Math.min(T1,a+60); if(S.life) try{ lifeTick(a); }catch(e){} if(day()!==d0){ d0=day(); newDay(); } }
  S.food=Math.max(S.food,8); S.water=Math.max(S.water,waterCap()*0.9); S.cassette=Math.min(S.cassette,8); S.energy=Math.max(S.energy,90); S.battery=Math.max(S.battery,85); S.happy=Math.max(S.happy,70); S.coal=Math.max(S.coal,2); S.iceUntil=Math.min(S.iceUntil||0,S.T);
  S.cc={x:S.x,since:S.T,warned:0,lastFine:0}; try{ const c=crfSt(); c.run=0; c.miss=0; c.day=day(); }catch(e){} try{ delete lsnSt().m25; }catch(e){} try{ setWeather(); }catch(e){} try{ DUO.q.length=0; DUO.cur=null; }catch(e){} }
// the scarf from Blackburn on, the beret from Wigan on, at every stop
function alkShop(p){ if(!p||!S||WORLD!=='ll'||typeof p.m!=='number') return ''; const k=alkSt(); if(k.full||!k.b) return ''; let h=''; const sc=PL('bla'), be=PL('wig');
  if(!k.s&&sc&&p.m<=sc.m+0.1) h+=btn('Wine-red scarf for Arthur £'+ALK.PRICE.s,'alkbuy','s',S.money<ALK.PRICE.s,'primary');
  if(!k.h&&be&&p.m<=be.m+0.1) h+=k.s?btn('Tweed beret for Arthur £'+ALK.PRICE.h,'alkbuy','h',S.money<ALK.PRICE.h,'primary'):'<div class="sub">There is a tweed beret in the window too. Figaro says the scarf comes first.</div>';
  return h?'<div class="sect">For Arthur</div>'+h:''; }
{ const _f=fixShopBtns; fixShopBtns=function(p){ return _f(p)+(S&&(S.foot||!GLR.ok||S.gfx===0)?alkShop(p):''); }; const _s=svcLines; svcLines=function(p,skip){ return (S&&S.moored&&!S.foot?alkShop(p):'')+_s(p,skip); };
  const _a=act; act=function(a,g){ if(a!=='alkbuy') return _a(a,g); const k=alkSt(), c=ALK.PRICE[g], p=S.foot?placeNear(S.foot.s,230):placeNear(S.x); if(!c||k[g]||(g==='h'&&!k.s)||ALK.fading||!alkShop(p)) return; if(S.money<c) return say("You can't afford that.");
    alkFade(()=>{ S.money-=crq(c); k[g]=1; },()=>{ log(g==='s'?'Bought a wine-red scarf (£'+c+'). Arthur throws it round his neck and over one shoulder.':'Bought a tweed beret (£'+c+'). Arthur sets it straight in the shop window. That is him, complete.','good'); try{ diary(g==='s'?'A new scarf from '+(p.short||p.name)+'.':'A beret from '+(p.short||p.name)+'.'); save(); }catch(e){} try{ updateHUD(true); }catch(e){} }); }; }
if(typeof window!=='undefined'&&PG!=='f'&&WORLD!=='lt') setTimeout(()=>alkFetch(S?alkWant():0),600);
if(typeof window!=='undefined') setInterval(()=>{ try{ alkTick(); }catch(e){ if(!ALK.err){ ALK.err=1; console.warn('look',e); } } },250);
//</LOOK>
