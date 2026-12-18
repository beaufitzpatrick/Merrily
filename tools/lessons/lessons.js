//<LESSONS> Figaro's boat lessons (2026-12-18): picture-and-voice lessons that play at the right moment on the canal, kept in the Boat Book below deck
const LSN_DATA=[{"n":1,"id":"windlass","title":"The Windlass","where":"Your first lock landing","img":["l01_1","l01_2","l01_3","l01_4","l01_5","l01_6","l01_7","l01_8","l01_9","l01_10"],"x":[{"w":"F","p":3,"t":"Allora. A lock ahead. Before we go up, Signore, a question. What is in my hand?","s":6.35},{"w":"A","p":3,"t":"Looks like the starting handle off a Morris Minor.","s":2.69},{"w":"F","p":1,"t":"Close! It is a windlass. Without it we are a very pretty boat going nowhere.","s":6.27},{"w":"A","p":1,"t":"Go on then. What's it for?","s":1.49},{"w":"F","p":2,"t":"You see the post by the gate, with the little square spindle on top? Underneath is a paddle, a wooden shutter under the water. The windlass goes on the spindle. You wind, a rack and pinion lifts the paddle, and the water comes through.","s":14.37},{"w":"A","p":4,"t":"So the gates don't let the water in at all. It's little doors at the bottom.","s":5.09},{"w":"F","p":6,"d":"delighted","t":"Esatto! You never force a gate. The water does the work. You only open the door for it.","s":6.77},{"w":"A","p":7,"t":"Which doors first, then?","s":1.49},{"w":"F","p":7,"t":"That depends where the water is. We are going up, so the chamber must be empty to let us in at the bottom. In we go, close the gates behind us, then wind the paddles at the top end.","s":11.96},{"w":"F","p":5,"t":"She fills, we rise, and the top gates open with a push of your back on the beam.","s":5.88},{"w":"A","p":5,"t":"And if it's full when we get here?","s":1.85},{"w":"F","p":9,"t":"Then we empty it first. Unless a boat is coming down, in which case we wait and let them have it. Every lockful goes downhill and never comes back, Arthur. Water is money for a canal.","s":13.24},{"w":"A","p":10,"t":"When it's done, how do I get the paddle down? Just let go?","s":3.19},{"w":"F","p":10,"d":"horrified","t":"Never! Hear that clicking? That is the pawl, a little catch on the ratchet that holds the paddle up. Hold the windlass firm, lift the pawl, and wind it down slowly. Let it drop and the windlass spins like a propeller. I have seen it break a wrist.","s":18.36},{"w":"A","p":10,"t":"So hold it, don't trust it, and never walk off and leave it on the spindle.","s":4.86},{"w":"F","p":2,"d":"impressed","t":"You just said in one breath what took me a whole manual. Bravo.","s":5.49},{"w":"A","p":8,"t":"Why's it got two holes?","s":1.38},{"w":"F","p":8,"t":"Because the old canal companies never agreed on anything. Spindles come in different sizes, and one end usually fits. And keep it away from the edge. It sinks like a promise.","s":11.55},{"w":"A","p":8,"t":"Should've had a bit of string on it.","s":1.91},{"w":"F","p":8,"d":"laughs","t":"Some boaters do! The canal bed is paved with windlasses.","s":5.15},{"w":"A","p":9,"t":"Right. Pass it here. I'll do this one, you watch.","s":3.0},{"w":"F","p":9,"d":"quietly, to himself","t":"She said you would argue with everything. She never said you would listen.","s":4.91}],"learn":["A windlass is the crank handle that winds the paddle gear on a lock.","Paddles are shutters under the water; the water moves the boat, never force a gate.","Going up: empty chamber, in, close the gates behind, wind the top paddles, push the top gate open with your back on the beam.","Let an oncoming boat have a lock that is already set for them; water is precious.","Lower paddles by winding them down with the pawl lifted. Never let them drop, never leave the windlass on the spindle.","Two sockets fit different spindle sizes. Keep the windlass away from the edge."]}];
const LSN={on:null,a:null,T:0,wait:0};
function lsnSt(){ if(!S) return {seen:{}}; S.lsn=S.lsn||{seen:{}}; return S.lsn; }
function lsnUI(){ if(document.getElementById('lsn')) return; const st=document.createElement('style'); st.textContent=`
#lsn{position:fixed;inset:0;z-index:46;background:#050807;opacity:0;pointer-events:none;transition:opacity 1s ease;font-family:Georgia,"Iowan Old Style",serif;color:#f3ead6;overflow:hidden}#lsn.on{opacity:1;pointer-events:auto}
#lsn .im{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;transition:opacity 1.4s ease}#lsn .im.on{opacity:1}
#lsn .im.kb0{animation:lsnKa 26s ease-out forwards}#lsn .im.kb1{animation:lsnKb 26s ease-out forwards}
@keyframes lsnKa{from{transform:scale(1.02) translate(0,0)}to{transform:scale(1.11) translate(-1.6%,-1%)}}@keyframes lsnKb{from{transform:scale(1.11) translate(1.4%,.8%)}to{transform:scale(1.03) translate(0,0)}}
#lsn .vg{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%),linear-gradient(to top,rgba(0,0,0,.6),rgba(0,0,0,0) 34%)}
#lsn .ttl{position:absolute;left:0;right:0;top:34%;text-align:center;opacity:0;transition:opacity 1.2s ease;text-shadow:0 2px 16px rgba(0,0,0,.9)}#lsn .ttl.on{opacity:1}
#lsn .ttl small{display:block;font:600 12px/1 system-ui,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#e0c48c;margin-bottom:14px}#lsn .ttl span{font-size:clamp(30px,5vw,58px);font-style:italic}#lsn .ttl em{display:block;margin-top:12px;font-size:15px;color:#d8cfbb}
#lsn .sub{position:absolute;left:50%;bottom:64px;transform:translateX(-50%);width:min(820px,90vw);padding:12px 20px;border-radius:12px;background:rgba(8,12,12,.66);text-align:center;font-size:20px;line-height:1.5;text-shadow:0 1px 3px #000;opacity:0;transition:opacity .3s}#lsn .sub.on{opacity:1}
#lsn .sub b{display:block;font:600 11px/1 system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;margin-bottom:6px}#lsn .sub b.A{color:#e8a875}#lsn .sub b.F{color:#86d4c9}#lsn .sub em{display:block;font-size:13px;color:#b9b09c;margin-bottom:2px}
#lsn .hd{position:absolute;left:18px;top:14px;font:600 11px/1 system-ui,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#e0c48c;text-shadow:0 1px 6px #000}
#lsn .ctl{position:absolute;right:16px;bottom:16px;display:flex;gap:8px}#lsn .ctl button{font:600 12px system-ui,sans-serif;color:#f3ead6;background:rgba(20,26,24,.72);border:1px solid rgba(224,196,140,.45);border-radius:8px;padding:7px 12px;cursor:pointer}#lsn .ctl button:hover{background:rgba(60,52,36,.85)}
#lsn .pr{position:absolute;left:18px;bottom:24px;font:12px system-ui,sans-serif;color:#cfc6b2;text-shadow:0 1px 4px #000}
#lbk{position:fixed;inset:0;z-index:45;display:none;align-items:center;justify-content:center;background:rgba(6,9,8,.72)}#lbk.on{display:flex}
#lbk .bk{width:min(860px,94vw);max-height:88vh;overflow:auto;background:linear-gradient(#f4ecd8,#ece0c4);color:#2c241a;border-radius:6px 14px 14px 6px;box-shadow:0 20px 60px rgba(0,0,0,.6),inset 10px 0 18px -10px rgba(80,50,20,.5);border-left:14px solid #4a2f1d;padding:26px 30px;font-family:Georgia,"Iowan Old Style",serif}
#lbk h2{margin:0;font-size:30px;font-style:italic;font-weight:400}#lbk .sb{font:600 11px system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#7a5a2c;margin:6px 0 18px}
#lbk .ls{display:flex;gap:16px;padding:14px 0;border-top:1px solid rgba(90,60,30,.22)}#lbk .ls img{width:200px;height:113px;object-fit:cover;border-radius:4px;box-shadow:0 2px 8px rgba(0,0,0,.3);flex:none}
#lbk .ls h3{margin:0 0 4px;font-size:21px;font-weight:400}#lbk .ls h3 small{display:block;font:600 10px system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#7a5a2c;margin-bottom:4px}#lbk .ls .wh{font-size:13px;color:#6b5a44;margin-bottom:8px}
#lbk ul{margin:6px 0 8px 18px;padding:0;font-size:15px;line-height:1.45}#lbk .ls button,#lbk .cl{font:600 12px system-ui,sans-serif;background:#4a2f1d;color:#f4ecd8;border:0;border-radius:6px;padding:7px 12px;cursor:pointer;margin-right:6px}#lbk .ls button.g{background:transparent;color:#4a2f1d;border:1px solid #4a2f1d}
#lbk .lk{opacity:.55;font-style:italic;padding:14px 0;border-top:1px solid rgba(90,60,30,.22)}#lbk .tr{display:none;font-size:14px;line-height:1.5;margin-top:8px}#lbk .tr.on{display:block}#lbk .tr p{margin:0 0 5px}#lbk .tr b{font:600 10px system-ui,sans-serif;letter-spacing:.15em;text-transform:uppercase;margin-right:6px;color:#7a5a2c}
@media (max-width:620px){#lbk .ls{flex-direction:column}#lbk .ls img{width:100%;height:auto}}
`; document.head.appendChild(st);
  const el=document.createElement('div'); el.id='lsn'; el.innerHTML='<div class="im"></div><div class="im"></div><div class="vg"></div><div class="hd"></div><div class="ttl"></div><div class="sub"></div><div class="pr"></div><div class="ctl"><button data-l="b">◀ Back</button><button data-l="n">Next ▶ <small>Space</small></button><button data-l="x">Close <small>Esc</small></button></div>';
  document.body.appendChild(el);
  el.querySelector('.ctl').addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; e.stopPropagation(); const k=b.dataset.l; if(k==='n') lsnStep(1); else if(k==='b') lsnStep(-1); else lsnEnd(true); });
  const bk=document.createElement('div'); bk.id='lbk'; document.body.appendChild(bk);
  bk.addEventListener('click',e=>{ if(e.target===bk) return lbClose(); const b=e.target.closest('button'); if(!b) return; const n=+b.dataset.n;
    if(b.dataset.k==='x') return lbClose(); if(b.dataset.k==='w'){ lbClose(); lsnPlay(n,true); } if(b.dataset.k==='t'){ const t=bk.querySelector('#lbt'+n); if(t) t.classList.toggle('on'); } }); }
const lsnEsc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
function lsnImg(L,p){ return 'art/lessons/'+L.img[p-1]+'.webp'; }
function lsnPic(p){ const c=LSN.on; if(!c||c.pic===p) return; c.pic=p; c.flip=1-(c.flip||0); const el=document.getElementById('lsn'), ims=el.querySelectorAll('.im'), a=ims[c.flip], b=ims[1-c.flip];
  a.style.backgroundImage=`url(${lsnImg(c.L,p)})`; a.classList.remove('kb0','kb1'); void a.offsetWidth; a.classList.add('on','kb'+(p%2)); b.classList.remove('on'); }
function lsnPlay(n,replay){ const L=LSN_DATA.find(l=>l.n===n); if(!L||LSN.on||(typeof VX!=='undefined'&&VX.ch)) return false; lsnUI(); try{ voxStop(); }catch(e){} if(typeof DUO!=='undefined'){ DUO.q.length=0; DUO.cur=null; }
  for(const im of L.img){ const i=new Image(); i.src='art/lessons/'+im+'.webp'; }
  const c=LSN.on={L,i:-1,T:null,replay:!!replay,pic:0}; const el=document.getElementById('lsn');
  el.querySelector('.hd').textContent=`Figaro's lessons · Lesson ${L.n}`; el.querySelector('.pr').textContent=''; el.querySelector('.sub').classList.remove('on');
  const tt=el.querySelector('.ttl'); tt.innerHTML=`<small>Lesson ${L.n} of 100+</small><span>${lsnEsc(L.title)}</span><em>Space for the next line · Esc to close</em>`;
  lsnPic(L.x[0].p); el.classList.add('on'); setTimeout(()=>{ if(LSN.on===c) tt.classList.add('on'); },500);
  c.T=setTimeout(()=>{ if(LSN.on!==c) return; tt.classList.remove('on'); c.T=setTimeout(()=>lsnStep(1),1100); },3600);
  if(!replay&&S){ lsnSt().seen[n]={d:day(),at:lsnWhere()}; try{ diary(`Lesson ${n} from Figaro: ${L.title}.`); }catch(e){} }
  return true; }
function lsnWhere(){ try{ const i=nearLock(); if(i>=0&&LOCKS[i].name) return LOCKS[i].name; }catch(e){} try{ const p=placeNear(S.x,2000); if(p) return p.name; }catch(e){} return ''; }
function lsnAudio(){ if(!LSN.a){ LSN.a=new Audio(); LSN.a.preload='auto'; } return LSN.a; }
function lsnStep(dir){ const c=LSN.on; if(!c) return; clearTimeout(c.T); const el=document.getElementById('lsn'), sub=el.querySelector('.sub'); el.querySelector('.ttl').classList.remove('on');
  c.i=Math.max(0,c.i+dir); const x=c.L.x[c.i]; if(!x) return lsnEnd(false);
  lsnPic(x.p); el.querySelector('.pr').textContent=`${c.i+1} / ${c.L.x.length}`;
  const who={A:'Arthur',F:'Figaro'}[x.w]||''; sub.classList.remove('on');
  setTimeout(()=>{ if(LSN.on!==c||c.L.x[c.i]!==x) return; sub.innerHTML=`<b class="${x.w}">${who}</b>`+(x.d?`<em>(${lsnEsc(x.d)})</em>`:'')+lsnEsc(x.t); sub.classList.add('on'); },180);
  const a=lsnAudio(); a.onended=null; try{ a.pause(); }catch(e){}
  const next=()=>{ if(LSN.on===c&&c.L.x[c.i]===x){ clearTimeout(c.T); c.T=setTimeout(()=>lsnStep(1),x.w==='F'?650:500); } };
  let on=true; try{ on=voxOn(); }catch(e){}
  if(on){ a.src=`audio/lessons/l${String(c.L.n).padStart(2,'0')}_${String(c.i).padStart(2,'0')}.mp3`; a.volume=1; try{ VX.speaking=true; voxDuck(true); }catch(e){}
    a.onended=()=>{ try{ VX.speaking=false; }catch(e){} next(); }; a.onerror=()=>{ try{ VX.speaking=false; }catch(e){} };
    a.play().catch(()=>{ try{ VX.speaking=false; }catch(e){} }); }
  c.T=setTimeout(next,((on?x.s:0)||0)*1000+(on?4000:Math.max(2600,900+x.t.length*55))); }
function lsnEnd(user){ const c=LSN.on; if(!c) return; clearTimeout(c.T); LSN.on=null; if(LSN.a){ LSN.a.onended=null; try{ LSN.a.pause(); }catch(e){} } try{ VX.speaking=false; voxDuck(false); }catch(e){}
  const el=document.getElementById('lsn'); el.classList.remove('on'); el.querySelector('.sub').classList.remove('on');
  if(!c.replay) try{ toast(`Lesson ${c.L.n}, ${c.L.title}, is in the Boat Book below deck`); }catch(e){} }
window.addEventListener('keydown',e=>{ if(LSN.on){ if(e.key===' '||e.code==='Space'){ e.preventDefault(); e.stopImmediatePropagation(); lsnStep(1); } else if(e.key==='ArrowLeft'){ e.preventDefault(); e.stopImmediatePropagation(); lsnStep(-1); } else if(e.key==='Escape'){ e.preventDefault(); e.stopImmediatePropagation(); lsnEnd(true); } else { e.stopImmediatePropagation(); } return; }
  const bk=document.getElementById('lbk'); if(bk&&bk.classList.contains('on')&&e.key==='Escape'){ e.preventDefault(); e.stopImmediatePropagation(); lbClose(); } },true);
// the Boat Book: every lesson learnt so far, to watch again or read
function lbOpen(){ lsnUI(); const st=lsnSt(), got=LSN_DATA.filter(l=>st.seen[l.n]); const bk=document.getElementById('lbk');
  let h=`<div class="bk"><button class="cl" data-k="x" style="float:right">Close</button><h2>The Boat Book</h2><div class="sb">Figaro's lessons · ${got.length} of 100+ learnt</div>`;
  for(const L of got){ const r=st.seen[L.n]||{};
    h+=`<div class="ls"><img src="${lsnImg(L,L.x[0].p)}" alt=""><div><h3><small>Lesson ${L.n}</small>${lsnEsc(L.title)}</h3><div class="wh">Learnt ${r.at?'at '+lsnEsc(r.at)+', ':''}day ${r.d||1}</div><ul>${L.learn.map(t=>'<li>'+lsnEsc(t)+'</li>').join('')}</ul>`+
       `<button data-k="w" data-n="${L.n}">Watch again</button><button class="g" data-k="t" data-n="${L.n}">Read the conversation</button>`+
       `<div class="tr" id="lbt${L.n}">${L.x.map(x=>`<p><b>${x.w==='A'?'Arthur':'Figaro'}</b>${x.d?'<i>('+lsnEsc(x.d)+')</i> ':''}${lsnEsc(x.t)}</p>`).join('')}</div></div></div>`; }
  h+=got.length?`<div class="lk">More lessons are waiting along the cut. They join the book as Figaro teaches them.</div>`:`<div class="lk">No lessons yet. Figaro will start at the first lock.</div>`;
  bk.innerHTML=h+'</div>'; bk.classList.add('on'); }
function lbClose(){ const bk=document.getElementById('lbk'); if(bk) bk.classList.remove('on'); }
// when each lesson plays: lesson 1 at the first lock landing, with the boat stopped short of the chamber
function lsnFrame(dt){ if(!S||LSN.on||typeof PERI==='undefined'||!PERI||(typeof VX!=='undefined'&&VX.ch)) return; const st=lsnSt();
  if(document.getElementById('escM')&&document.getElementById('escM').style.display==='flex') return;
  if(!st.seen[1]){ let ok=false; try{ const dd=lockDist(S.x), i=_li; ok=i>=0&&dd<45&&dd>0&&((LOCKS[i].x0+LOCKS[i].x1)/2-S.x)*(S.dir||1)>0&&Math.abs(S.speed)<0.4&&!S.foot&&!S.inside&&!SCENE&&!(typeof PUB!=='undefined'&&PUB); }catch(e){}
    if(ok){ const now=performance.now(); if(!LSN.wait) LSN.wait=now; if(now-LSN.wait>2200){ LSN.wait=0; lsnPlay(1); } return; } }
  LSN.wait=0; }
// while a lesson plays the boat holds still and Figaro leaves the lock alone
const _lsnPhys=physics; physics=function(dt){ if(LSN.on&&S&&!S.moored){ S.speed=0; return; } return _lsnPhys(dt); };
const _lsnFlk=figLockStep; figLockStep=function(dt){ if(LSN.on) return; return _lsnFlk(dt); };
const _lsnDuoFrame=duoFrame; duoFrame=function(dt){ _lsnDuoFrame(dt); try{ lsnFrame(dt); }catch(e){} };
//</LESSONS>
