//<TALK> Every line spoken (Beau, 2027-01-01): chatter that was still silent, neighbours aboard their boats, notice board jobs, memory films.
// Voices are ElevenLabs renders in small packs (audio/vox-t2*.mp3): n chatter, v neighbours, j jobs, m memory films, l family letters, p publicans, q letters on the reviews site. Same key as VOX_DUR: "W|text", W = A F N H, a neighbour's id, or C.<customer id>.
// One voice at a time: a new line always stops the one before, and chatter and lessons wait while a visit, a job or a film is talking.
const TLK={on:null,P:/*TLK_PK*/{}};
if(PG!=='f'){ Object.assign(VOX_DUR,/*TLK_DUR*/{}); Object.assign(VOX_PK,TLK.P); }
function tlkLoad(i){ i='t2'+i; if(PG==='f'||!VOX_PK[i]||lopt().voice===0) return null; return voxPack(i); }
// call fn once pack i is in (six seconds at most)
function tlkWhen(i,fn){ const p=tlkLoad(i), t0=performance.now(); if(!p) return; if(p.buf) return fn(); const iv=setInterval(()=>{ if(p.buf||performance.now()-t0>6000){ clearInterval(iv); if(p.buf) fn(); } },120); }
function tlkStop(){ const o=TLK.on; if(!o) return; TLK.on=null; clearTimeout(o.T); if(o.el) o.el.classList.remove('tk'); voxStop(); }
// speak a list of [w,t], lighting up each line in els as it is spoken; a line with no recording is left on screen for a moment and passed over
function tlkPlay(L,els,hold){ tlkStop(); if(VX.ch||!voxOn()||!L.some(x=>voxHas(x[0],x[1]))) return 0; DUO.q.length=0; DUO.cur=null; if(DUO.el) DUO.el.classList.remove('on'); voxStop(); const o=TLK.on={i:-1,T:null,el:null};
  if(!document.getElementById('tlkC')){ const st=document.createElement('style'); st.id='tlkC'; st.textContent='#nbT .ln{transition:background .3s}[data-tp].tk{background:rgba(201,164,90,.28);border-radius:4px}#nbT .ln.tk{background:rgba(227,181,91,.14);border-radius:6px;box-shadow:0 0 0 4px rgba(227,181,91,.14)}'; document.head.appendChild(st); }
  const next=()=>{ if(TLK.on!==o) return; clearTimeout(o.T); if(hold&&!hold()) return tlkStop(); if(o.el) o.el.classList.remove('tk'); o.i++; const x=L[o.i]; if(!x){ TLK.on=null; return; }
    o.el=els&&els[o.i]||null; if(o.el){ o.el.classList.add('tk'); const b=o.el.parentNode; if(b&&b.scrollHeight>b.clientHeight&&(o.el.offsetTop+o.el.offsetHeight>b.scrollTop+b.clientHeight||o.el.offsetTop<b.scrollTop)) b.scrollTop=Math.max(0,o.el.offsetTop-40); }
    const i=o.i, go=()=>{ if(TLK.on===o&&o.i===i){ clearTimeout(o.T); o.T=setTimeout(next,320); } }, d=voxSay(x[0],x[1],go); o.T=setTimeout(go,d?(d+2.5)*1000:Math.min(4500,800+x[1].length*36)); };
  next(); return 1; }
if(PG!=='f') for(const [i,ms] of [['n',7000],['m',14000],['v',20000],['r',26000]]) setTimeout(()=>tlkLoad(i),ms);
// "Good morning. It is misty and 9 degrees.": the weather and the number are two recordings
{ const _say=voxSay; voxSay=function(w,t,done){ const m=w==='F'&&/^(Good morning\. It is \w+) (and -?\d+ degrees\.)$/.exec(t); if(m){ const b=m[2].replace('-','minus '), d=voxHas('F',b); if(d&&voxHas('F',m[1])){ const a=_say('F',m[1],()=>_say('F',b,done)); return a?a+d+0.1:0; } } return _say(w,t,done); }; }
// the narrator's lines in the chatter
{ const _ds=duoShow; duoShow=function(dt){ const c0=DUO.cur, r=_ds(dt), c=DUO.cur; if(c&&c!==c0&&c.w==='N'&&c.t){ const e=VOX_DUR[voxKey('N',c.t)]; if(e&&e[1].slice(0,2)==='t2'){ const d=voxSay('N',c.t); if(d) DUO.curT=Math.max(DUO.curT,d+0.35); } } return r; }; }
// nothing else speaks, and no lesson is offered, during a visit, a job or a film
const tlkBusy=()=>!!(TLK.on||MEMPLAY||NJ||nbShown());
{ const _s=SKIPDUO; SKIPDUO=function(){ return tlkBusy()||_s(); }; const _l=lsnFrame; lsnFrame=function(dt){ if(tlkBusy()) return; return _l(dt); }; const _v=vchFrame; vchFrame=function(dt){ if(tlkBusy()){ vchWait=0; return; } return _v(dt); }; }
// ---- neighbours aboard: the talk is spoken line by line, once the person has a voice ----
const tlkNb=(n,w)=>w==='B'?(n.id==='hattie'?'H':n.id):w;
{ const _sh=nbShow; nbShow=function(n,L,end){ _sh(n,L,end); tlkStop(); const M=L.map(x=>[tlkNb(n,x[0]),x[1]]), tok=TLK.nb={};
    const wt=TLK.nbWait; tlkWhen('v',async()=>{ if(wt) await Promise.race([wt,new Promise(r=>setTimeout(r,5000))]); if(TLK.nb!==tok||!nbShown()) return; if(M.some((x,i)=>L[i][0]==='B')&&!M.some((x,i)=>L[i][0]==='B'&&voxHas(x[0],x[1]))) return; tlkPlay(M,document.querySelectorAll('#nbT .ln'),nbShown); }); };
  const _cl=nbClose; nbClose=function(){ TLK.nb=null; tlkStop(); return _cl(); }; }
// ---- notice board jobs and Nell's visits: every speaker, not only Arthur and Figaro ----
const tlkWho=o=>{ const j=NJOBS.find(q=>q.who===o.who); return 'C.'+(j?j.id:({'Nell Hargreaves':'nell','Sandra Holt':'sandra','The Daily Klaxon':'nell'})[o.who]||''); };
{ const _go=njGo; njGo=function(){ tlkStop(); voxStop(); const r=_go(), n=NJ&&NJ.wait==='line'&&NJ.node; if(Array.isArray(n)){ const w=n[0]==='C'?tlkWho(NJ.sc):n[0]==='C2'?'C.nell':n[0]; if(!VX.speaking) tlkWhen('j',()=>{ if(NJ&&NJ.node===n&&!VX.speaking) voxSay(w,n[1]); }); } return r; };
  const _pl=njPlay; njPlay=function(o){ tlkLoad('j'); tlkStop(); DUO.q.length=0; DUO.cur=null; if(DUO.el) DUO.el.classList.remove('on'); return _pl(o); };
  const _bo=njBoardOpen; njBoardOpen=function(){ tlkLoad('j'); return _bo(); };
  const _en=njEnd; njEnd=function(){ tlkStop(); voxStop(); return _en(); };
  const _fi=njFinish; njFinish=function(j,p,q){ const k=njSt().req, kept=k&&k.id===j.id&&k.ok&&day()<=k.due, r=_fi(j,p,q), L=[j.rv0].concat(q.ch.map(o=>o.rv)).concat(kept?['He said he would come, and he came.']:[]).map(t=>['C.'+j.id,t]); tlkWhen('j',()=>{ if(NJ===q) tlkPlay(L,null,()=>NJ===q); }); return r; };
  const _ce=njCallEnd; njCallEnd=function(k){ const r=_ce(k), q=NJ, p=document.querySelector('#njO .pap p'); if(p&&q){ const t=p.textContent; tlkWhen('j',()=>{ if(NJ===q) tlkPlay([['N',t]],null,()=>NJ===q); }); } return r; }; }
// ---- memory films: the caption is read, and the picture stays until it has been ----
{ const _nx=memNext; memNext=function(){ voxStop(); const r=_nx(), P=MEMPLAY; if(!P) return r; const sh=MEMS[P.id].shots[P.i], i=P.i; if(!sh||!sh.t||sh.vid) return r; const t0=performance.now();
    tlkWhen('m',()=>{ if(MEMPLAY!==P||P.i!==i) return; const d=voxHas('N',sh.t); if(!d||!voxOn()) return; const gone=performance.now()-t0, lead=Math.max(0,650-gone), base=Math.max(((sh.push||[0,0,0,5])[3])*1000,2600+sh.t.length*45)-gone;
      clearTimeout(P.t); P.t=setTimeout(memNext,Math.max(base,lead+d*1000+1100)); setTimeout(()=>{ if(MEMPLAY===P&&P.i===i) voxSay('N',sh.t); },lead); }); return r; };
  const _en=memEnd; memEnd=function(){ voxStop(); return _en(); }; }
// ---- letters under Life, Family: a button reads each one aloud in its writer's own voice (only once those voices are in) ----
const tlkLw=(m,t)=>m.from==='A'?(/^Arthur writes/.test(t)?'N':'A'):'K.'+m.from, tlkKey=x=>!!VOX_DUR[voxKey(x[0],x[1])];
function tlkLines(m){ const o=[]; m.body.split('\n').forEach((p,i)=>{ const t=p.trim(); if(!t) return; const w=tlkLw(m,t); if(tlkKey([w,t])) return o.push([w,t,i]); for(const s of t.split(/(?<=[.!?]) (?=[A-Z])/)) if(tlkKey([w,s])) o.push([w,s,i]); }); return o; }
function tlkLet(m){ if(PG==='f'||!VOX_PK.t2l||lopt().voice===0) return m.body; const L=tlkLines(m); if(L.reduce((n,x)=>n+x[1].length,0)<m.body.length*0.4) return m.body;
  return `<button data-tl="${m.id}" style="float:right;margin:0 0 4px 10px">Read aloud</button>`+m.body.split('\n').map((p,i)=>p?`<span data-tp="${m.id}:${i}">${p}</span>`:'').join('\n'); }
document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('button[data-tl]'); if(!b) return; e.stopPropagation(); const id=+b.dataset.tl, was=TLK.let===id&&TLK.on; tlkStop(); TLK.let=0; document.querySelectorAll('button[data-tl]').forEach(q=>q.textContent='Read aloud'); if(was) return;
  const m=warSt().war.mail.find(x=>x.id===id); if(!m) return; TLK.let=id; b.textContent='Stop'; const L=tlkLines(m);
  tlkWhen('l',()=>{ if(TLK.let!==id||!lifeShown()) return; tlkPlay(L,L.map(x=>document.querySelector(`[data-tp="${id}:${x[2]}"]`)),()=>lifeShown()&&TLK.let===id); const o=TLK.on, iv=setInterval(()=>{ if(TLK.on===o&&o) return; clearInterval(iv); const q=document.querySelector(`button[data-tl="${id}"]`); if(q&&TLK.let===id&&!TLK.on) q.textContent='Read aloud'; },300); }); },true);
{ const _lc=lifeClose; lifeClose=function(){ if(TLK.let){ TLK.let=0; tlkStop(); } return _lc(); }; }
// ---- publicans: each pub's landlord or landlady speaks what they say in the log, in a voice from that town ----
const TLP={"ll:liv":"P.liv","ll:mag":"P.liv","ll:bur":"P.lam","ll:adl":"P.lam","ll:cho":"P.lam","ll:bnl":"P.lam","lt:bsj":"P.lam","ll:par":"P.laf","ll:wig":"P.laf","ll:bla":"P.laf","ll:chu":"P.laf","ll:bar":"P.elf","ll:fou":"P.elf","ll:gar":"P.daf","ll:ski":"P.daf","ll:kil":"P.daf","ll:ema":"P.yom","ll:sil":"P.yom","ll:bin":"P.yom","ll:app":"P.lem","ll:rod":"P.lem","ll:lee":"P.lem","lt:ruf":"P.prf","lt:tar":"P.prf","lt:prj":"P.prf","lt:bol":"P.prf","lt:gar":"P.lcm","lt:bil":"P.lcm","lt:lan":"P.lcm","lt:car":"P.lcm","lt:sal":"P.scm","lt:gal":"P.scm","ll:bwk":"P.scf","lt:hes":"P.scf","lt:tew":"P.scf"};
// the quotes in a line of the log, as recordings; "X last time, yesterday. Same again?" is two
function tlkQuotes(w,t){ const o=[]; for(const m of t.matchAll(/"([^"]+)"/g)){ const q=m[1], a=/^(.+ last time), (.+\. Same again\?)$/.exec(q), b=/They rang through\. Said .*? might be along/.exec(q); if(a) o.push([w,a[1]+'.'],[w,a[2].charAt(0).toUpperCase()+a[2].slice(1)]); else o.push([w,b?b[0]+'.':q]); } return o.filter(x=>VOX_DUR[voxKey(x[0],x[1])]); }
function tlkPub(t){ const w=TLP[TLK.pub]; if(!w||PG==='f') return; const L=tlkQuotes(w,t); if(L.length) tlkWhen('p',()=>{ if(!NJ&&!MEMPLAY&&!nbShown()) tlkPlay(L); }); }
{ const _in=rmPubIn; rmPubIn=function(){ TLK.pub=rmPubKey(); tlkLoad('p'); return _in(); }; const _by=rmPubBye; rmPubBye=function(){ const t=_by(); if(t) tlkPub(t); return t; };
  const _lg=log; log=function(msg,cls){ const r=_lg(msg,cls); try{ if(PUB&&/^The land(lady|lord) (looks up|waves your)/.test(msg)) tlkPub(msg); }catch(e){} return r; }; }
// ---- letters that come in on the reviews site: a button reads each one aloud, with the answer and any letter back; an answer is read as it is sent ----
function tlkPostL(id,only){ const q=NJ_POST.find(x=>x.id===id), a=njSt().post[id], o=[], add=(w,t)=>t.split('\n').forEach(p=>{ p=p.trim(); if(p&&VOX_DUR[voxKey(w,p)]) o.push([w,p]); }); if(!q) return o; if(!only) add('L.'+id,q.b); if(a){ add(a.by==='f'?'F':'A',q[a.by]); if(a.re&&q.re&&!only) add('L.'+id,q.re); } return o; }
const tlkPostB=id=>PG==='f'||!VOX_PK.t2q||lopt().voice===0?'':`<button class="q" data-tq="${id}" style="float:right;margin:0 0 4px 10px">${TLK.post===id&&TLK.on?'Stop':'Read aloud'}</button>`;
function tlkPost(id,only){ tlkStop(); TLK.post=id; const lab=x=>document.querySelectorAll('button[data-tq]').forEach(b=>b.textContent=x&&b.dataset.tq===id?'Stop':'Read aloud'); lab(1); const L=tlkPostL(id,only);
  tlkWhen('q',()=>{ if(TLK.post!==id||!revShown()) return; tlkPlay(L,null,()=>revShown()&&TLK.post===id); const o=TLK.on, iv=setInterval(()=>{ if(o&&TLK.on===o) return; clearInterval(iv); if(TLK.post===id){ TLK.post=0; lab(0); } },300); }); }
document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('button[data-tq],button[data-nw^="post:"]'); if(!b) return; if(b.dataset.nw){ const id=b.dataset.nw.split(':')[1]; setTimeout(()=>tlkPost(id,1),60); return; }
  e.stopPropagation(); const id=b.dataset.tq; if(TLK.post===id&&TLK.on){ tlkStop(); return; } tlkPost(id); },true);
{ const _rc=revClose; revClose=function(){ if(TLK.post){ TLK.post=0; tlkStop(); } return _rc(); }; }
// ---- neighbours naming a place: the line is recorded once in two halves and each place name once, in the neighbour's own voice; the page joins them into one recording ----
const TLR=/*TLK_PLACES*/null; if(TLR&&PG!=='f') VOX_PK.t2r=TLR.len;
// the pieces of a line, or null if it is not one of these
function tlkPieces(n,t){ const P=x=>TLR.p.indexOf(x), N=(x,c)=>{ const i=P(x); return i<0?null:(TLR.n[n.id][i][c]||TLR.n[n.id][i][0]); }; if(!TLR||!TLR.q[n.id]) return null; let m;
  for(const k in TLR.q[n.id]){ const [a,b]=n.recall[k].split('{pl}'), q=TLR.q[n.id][k]; if(t.startsWith(a)&&t.endsWith(b)&&t.length>a.length+b.length){ const x=N(t.slice(a.length,t.length-b.length),q[2]); return x?[q[0],x,q[1]]:null; } }
  if(m=/^That was (.+) back, at (.+)\. And here we both are at (.+)\. It's a small canal\.$/.exec(t)){ const d=TLR.d[n.id], x=N(m[2],0), y=N(m[3],0); if(!y) return null; return d[m[1]]&&x?[d[m[1]],x,d.m,y,d.t]:[d.m,y,d.t]; }
  return null; }
// a line that opens with a count or a passer-by's name: the rest of it is recorded
function tlkRest(n,w,t){ const T=RM_NB[n.id]; if(!T) return ''; const r=/ places since /.test(t)&&t.endsWith(T.long)?T.long:t.endsWith(T.word.slice(T.word.indexOf('. ')+2))?T.word.slice(T.word.indexOf('. ')+2):''; return r&&VOX_DUR[voxKey(w,r)]?r:''; }
const tlkPcm=(C,B,e)=>C.decodeAudioData(B.slice(e[0],e[0]+e[1])).then(b=>b.getChannelData(0));
async function tlkJoin(w,t,Q){ const k=voxKey(w,t); if(VOX_DUR[k]) return; const B=VX.pk.t2r&&VX.pk.t2r.buf; if(!B) return; const C=new OfflineAudioContext(1,2400,24000);
  if(TLR.off==null){ const c=await tlkPcm(C,B,TLR.c); let i=0; while(i<c.length&&Math.abs(c[i])<.1) i++; TLR.off=Math.max(0,i-2402); } // how far this browser's decoder shifts a recording
  const A=[]; for(const e of Q){ const c=await tlkPcm(C,B,e); A.push(c.subarray(TLR.off,TLR.off+e[2])); } const n=A.reduce((s,a)=>s+a.length,0), b=new ArrayBuffer(44+n*2), v=new DataView(b), W=(o,s)=>{ for(let i=0;i<s.length;i++) v.setUint8(o+i,s.charCodeAt(i)); };
  W(0,'RIFF'); v.setUint32(4,36+n*2,true); W(8,'WAVEfmt '); v.setUint32(16,16,true); v.setUint16(20,1,true); v.setUint16(22,1,true); v.setUint32(24,24000,true); v.setUint32(28,48000,true); v.setUint16(32,2,true); v.setUint16(34,16,true); W(36,'data'); v.setUint32(40,n*2,true);
  let o=44; for(const a of A) for(let i=0;i<a.length;i++,o+=2) v.setInt16(o,Math.max(-1,Math.min(1,a[i]))*32767,true); VX.url[k]=URL.createObjectURL(new Blob([b],{type:'audio/wav'})); VOX_DUR[k]=[n/24000,'t2r',0,0]; }
{ const _sh=nbShow; nbShow=function(n,L,end){ const J=[]; if(TLR&&PG!=='f'&&VOX_PK.t2r&&lopt().voice!==0) for(const [b,t] of L){ if(b!=='B') continue; const w=tlkNb(n,b); if(VOX_DUR[voxKey(w,t)]) continue; const Q=tlkPieces(n,t); if(Q) J.push([w,t,Q]); else { const r=tlkRest(n,w,t); if(r) VOX_DUR[voxKey(w,t)]=VOX_DUR[voxKey(w,r)]; } }
    if(!J.length) return _sh(n,L,end); TLK.nbWait=new Promise(ok=>tlkWhen('r',()=>Promise.all(J.map(j=>tlkJoin(...j))).catch(e=>console.warn('join',e)).then(ok))); const r=_sh(n,L,end); TLK.nbWait=null; return r; }; }
//</TALK>
