//<PLAY1230>
// ---------- Beau's play-through, 2026-12-30: lessons spaced out, a name for every boat, the Esc panel ----------
// "The lessons come too thick and fast. I would like the pacing of the lessons to be more spaced out. You can do lessons as far as Lancaster."
// The lessons still to come are shared out over the water left to Lancaster. Those that belong to one place (Foulridge Tunnel, Five Rise, Tarleton Lock, the Lune Aqueduct) keep their place; the first lock's comes at the first lock with 300 m of quiet behind it.
const LSP={here:{1:1,9:1,13:1,20:1,35:1},lx:null,t:0};
const LSP_LAN=(()=>{ if(!LT) return null; const a=LT_AQ.find(q=>/Lune/.test(q.name)), p=PLACES.find(q=>q.id==='lan'); return a?a.x+600:p?p.x+600:null; })();
function lspLeft(){ const n=LSN_DATA.filter(l=>!lsnSt().seen[l.n]&&!LSP.here[l.n]).length||1; let m; if(LT) m=Math.max(0,LSP_LAN-S.x); else if(WORLD==='ll'){ const b=PLACES.find(q=>q.id==='bur'||q.id==='bsj'); m=Math.max(0,S.x-(b?b.x:8000))+15000; } else m=n*1400; return clamp(m/n,900,2000); }
// a lesson that belongs to a place just ahead: the others wait for it instead of landing right on top of it
function lspNear(){ const st=lsnSt(), d=S.dir||1, at=(n,x)=>x!=null&&!st.seen[n]&&(x-S.x)*d>-60&&(x-S.x)*d<900, mid=k=>k?(k.x0+k.x1)/2:null; const t=TUNNELS.find(q=>/^F/.test(q.name||'')), a=LT?LT_AQ.find(q=>/Lune/.test(q.name)):null; return at(9,mid(t))||at(13,mid(LOCKS.find(k=>/Five Rise/.test(k.name||''))))||at(20,mid(LOCKS.find(k=>/Tarleton Lock/.test(k.name||''))))||at(35,a?a.x:null); }
function lspOpen(){ const st=lsnSt(); if(LSP_LAN!=null&&S.x>LSP_LAN) return false; if(lspNear()) return false; if(st.last==null) return true; return (st.trv||0)-st.last>=lspLeft()&&performance.now()-LSP.t>300000; }
{ const _ask=lsnAsk; lsnAsk=function(n){ const r=_ask.apply(this,arguments); if(r&&S){ const st=lsnSt(); st.last=st.trv||0; LSP.t=performance.now(); } return r; }; }
// "see if you can look at the nature of the lesson and tie it to the event". Three kinds of lesson:
//   where: it belongs to a place, or the boat cannot go on without it (first lock, weed on the propeller): always at its event;
//   now:   something is running out, cold or in the way: at its event, with only a short breather since the last lesson;
//   the rest wait for the long gap and then for a FRESH event of their own kind, never one from a mile back.
Object.assign(LSP.here,{4:1}); LSP.now={3:1,5:1,7:1,8:1,10:1,12:1,14:1};
const lspNow=()=>lsnSt().last==null||performance.now()-LSP.t>150000;
// what happened while a lesson was held back is over: the watchers are brought up to the present, so nothing old sets a lesson off
function lspFresh(){ const st=lsnSt(); LSN.h=LSN.h31=S.hull; LSN.m=LSN.m18=LSN.m34=!!S.moored; LSN.mw17=S.mooredWarn||0; LSN.d16=S.dir||1; LSN.x16=S.x; LSN.w16=(typeof WORLD!=='undefined'?WORLD:'')+''; LSN.in23=lockAt(S.x)>=0; try{ const d=lockDist(S.x), q=S.locks[_li]; LSN.u24=d<60&&!!q&&!!(q.pHi||q.pLo); }catch(e){} for(const k of LSP_P) delete st['p'+k]; }
const LSP_P=[2,6,15,16,17,18,21,23,24,27,31,34];
// an event that is waiting for a quiet moment is dropped once she is 250 m or two hours past it
function lspStale(){ const st=lsnSt(), P=LSP.p||(LSP.p={}); for(const k of LSP_P){ if(!st['p'+k]){ delete P[k]; continue; } const q=P[k]||(P[k]={x:S.x,T:S.T}); if(Math.abs(S.x-q.x)>250||S.T-q.T>120){ delete st['p'+k]; delete P[k]; } } }
{ const _lf=lsnFrame; lsnFrame=function(dt){ if(!S) return _lf(dt); const st=lsnSt(); if(LSP.s!==S){ LSP.s=S; LSP.lx=S.x; LSP.p={}; if(st.last==null&&Object.keys(st.seen).length) st.last=st.trv||0; }
    const dx=Math.abs(S.x-LSP.lx); LSP.lx=S.x; if(dx<50) st.trv=(st.trv||0)+dx; lspStale();
    if(LSN.on||LSN.ask||lspOpen()) return _lf(dt); const held=[], past=LSP_LAN!=null&&S.x>LSP_LAN, now=lspNow(); for(const l of LSN_DATA) if(!st.seen[l.n]&&(past||!(LSP.here[l.n]||LSP.now[l.n]&&now)||(l.n===1&&st.last!=null&&(st.trv||0)-st.last<300))){ st.seen[l.n]={hold:1}; held.push(l.n); }
    try{ return _lf(dt); } finally{ for(const n of held) if(st.seen[n]&&st.seen[n].hold) delete st.seen[n]; if(!LSN.ask&&!LSN.on) lspFresh(); } }; }
// "Make sure each boat has a different name. No repeats"
const BNM=`Marsh Harrier|Quiet Water|Teasel|Lapwing|Slow Coach|Foxglove|Heron's Rest|Pennine Rose|Meander|Blue Moon|Wagtail|Penny Farthing|Thistledown|Old Speckled Hen|Sandpiper|Willow Herb|Tea and Sympathy|Bluebell|Curlew's Call|Dormouse|Patience|Rambling Rose|Tern Again|Hazel|Water Vole|Festina Lente|Jackdaw|Marigold|Isabella|The Long Weekend|Siskin|Lady Jane|Moorhen|Cobweb|Good Intentions|Pendle Witch|Skylark|Honeysuckle|Knot Working|Redwing|Clementine|Barley Mow|Fieldfare|Grey Wagtail|Muddy Waters|Primrose|Sundowner|Goldcrest|Hawthorn|Shuttleworth|Florence|Bullfinch|Never Say Never|Coot's Corner|Meadowsweet|Ragged Robin|Whimbrel|Emmeline|Brass Monkey|Woodpigeon|Celandine|Kittiwake|Daisy May|Gone Fishing|Yellowhammer|Lark Rise|Bilberry|Ribblesdale|Linnet|Slack Water|Hebden Lass|Firecrest|Rosebay|Harebell|Old Bess|Dabchick|Peggotty|Aire Head|Sedge Warbler|Unhurried|Weavers' Rest|Tuppence|Greenfinch|Silverdale|Oystercatcher|Maid of Gargrave|Stonechat|Mistle Thrush|Annie Elizabeth|Wych Elm|Bobbin|Turnstone|Cinder Path|Pickled Walnut|Dunlin|Speedwell|Aunt Ada|Reed Bunting|Heatherbell|Loose Change|Chaffinch|Blackthorn|Lancashire Lass|Partridge|Copperfield|Snipe|Elderflower|Windhover|Gingerbread|Nightjar|Queenie|Bittern|Fell Pony|Ploughman|Goosander|Lavender Blue|Wheatear|Harvest Mouse|Plover|Clogs and Shawl|Shelduck|Buttercup|Sixpence|Avocet|Ivy Leaf|Morecambe Bay|Pochard|Granny Smith|Whinchat|Coltsfoot|Red Admiral|Teal|Miss Marple|Gadwall|Cowslip|Early Doors|Wigeon|Tansy|Sweet Fanny Adams|Pintail|Comma|Garganey|Betony|Eliza Doolittle|Smew|Orange Tip|Dotterel|Campion|Hest Bank Shrimper|Rook's Nest|Yarrow|Twite|Wool Gatherer|Brambling|Bracken|Crossbill|Uncle Monty|Rock Pipit|Samphire|Ring Ouzel|Dolly Mixture|Sanderling|Burnet Rose|Holly Blue|Knot|Cloud Nine|Tree Sparrow|Wood Avens|Godwit|Barnacle Bill|Heartsease|Spoonbill|Percy Thrower|Vetch|Scoter|Milkwort|Great Expectations|Merganser|Saxifrage|Painted Lady|Swift Half|Sorrel|Hobby|Ptarmigan|Tilly Mint|Eider|Comfrey|Bonny Lass|Osprey|Woodruff|Dipper`.split('|').filter((n,i,a)=>a.indexOf(n)===i&&!BOAT_NAMES.includes(n)&&!NEIGH.some(q=>q.boat===n));
const BNO=(()=>{ const A='Alan,Joan,Derek,Maureen,Geoff,Brenda,Keith,Sheila,Barry,Pauline,Roy,Glenys,Trevor,Hilda,Stan,Doreen,Norman,Eileen,Clive,Winnie,Desmond,Marjorie,Frank,Beryl,Gordon,Edna,Leonard,Mavis,Cyril,Audrey'.split(','), B='Ackroyd,Barlow,Catterall,Dewhurst,Entwistle,Fairclough,Greenhalgh,Hargreaves,Ingham,Jowett,Kershaw,Lomax,Metcalfe,Nuttall,Ormerod,Pilling,Ramsbottom,Sutcliffe,Tattersall,Varley,Whitaker,Yates,Aspden,Bracewell,Crabtree,Duckworth,Eccles'.split(','); return i=>A[i%A.length]+' '+B[(i*7+Math.floor(i/A.length))%B.length]; })();
const bnPlain=m=>!m.nb&&!m.gath&&!m.cal&&!m.calb&&!m.flo&&!m.flob;
const BNP={q:[],T:0};
{ const own=Object.keys(CUT_OWN); let k=LT?100:0; const used=new Set(['Merrily',...NEIGH.map(n=>n.boat)]); if(LT) own.forEach(n=>used.add(n)); // the regulars are met on Level 1; on Level 2 their names are kept for when they turn up
  for(const m of MOORED){ if(!used.has(m.name)){ used.add(m.name); continue; } let n=null; while(k<BNM.length&&used.has(BNM[k])) k++; n=k<BNM.length?BNM[k]:'Number '+(k+1); m.name=n; used.add(n); if(!CUT_OWN[n]) CUT_OWN[n]=BNO(k); k++; }
  BNP.used=used; }
// boats under way: a fresh name each time, never one already used on this journey's water
function bnNew(){ const A='Morning,Silver,Northern,Little,Wandering,Autumn,Misty,Golden,Drifting,Copper,Evening,Hidden,Winter,Quiet,Wild,Ruby,Amber,Dusky,Far,Merry,Velvet,Summer,Moonlit,Windy,Gentle,Rusty,Highland,Emerald,Saltaire,Craven'.split(','), B='Otter,Star,Lady,Rover,Dream,Swallow,Spirit,Fox,Daughter,Traveller,Badger,Queen,Harvest,Piper,Song,Hare,Tide,Pearl,Falcon,Weaver,Lantern,Breeze,Orchard,Magpie,Dragon,Rambler,Willow,Acorn,Finch,Heron,Bell'.split(','); let i=0; try{ i=(+localStorage.getItem('merrily-boatnames')||0); }catch(e){} const N=A.length*B.length; let n; do{ const j=(i*347+11)%N; n=A[Math.floor(j/B.length)]+' '+B[j%B.length]; i++; }while(BNP.used&&BNP.used.has(n)); try{ localStorage.setItem('merrily-boatnames',String(i%N)); }catch(e){} return n; }
// when one of the regulars turns up somewhere, a moored boat of that name further off takes another for as long as they are there
function bnSweep(){ if(!S) return; const seen=new Set(['Merrily']), C=S.cut, ds=m=>Math.abs(wd(m.x-S.x)); for(const m of MOORED) if(!bnPlain(m)) seen.add(m.name); if(C&&C.bd) seen.add(C.bd.name);
  for(const t of (C&&C.tasks)||[]) if(t.k==='give'&&t.boat&&Number.isFinite(t.x)){ const m=MOORED.filter(q=>bnPlain(q)&&Math.abs(q.x-t.x)<12)[0]; if(m&&!m.keep&&!seen.has(t.boat)){ m.bn0=m.bn0||m.name; m.name=t.boat; m.keep=t; } if(m&&m.keep) seen.add(m.name); }
  for(const m of MOORED) if(m.keep&&!((C&&C.tasks)||[]).includes(m.keep)&&ds(m)>200){ m.keep=null; }
  for(const t of TRAFFIC){ if(seen.has(t.name)) t.name=bnNew(); seen.add(t.name); }
  for(const m of MOORED){ if(!bnPlain(m)||m.keep) continue; const want=m.bn0||m.name; if(m.name!==want&&!seen.has(want)&&ds(m)>200) m.name=want; if(seen.has(m.name)&&(ds(m)>200||m.bn0==null)){ m.bn0=want; m.name=bnNew(); if(!CUT_OWN[m.name]) CUT_OWN[m.name]=CUT_OWN[want]&&!BOAT_NAMES.includes(want)?CUT_OWN[want]:BNO(BNP.T%700); } seen.add(m.name); } }
{ const _df=duoFrame; duoFrame=function(dt){ BNP.t=(BNP.t||0)-dt; if(BNP.t<=0){ BNP.t=1; BNP.T++; try{ bnSweep(); }catch(e){ if(!BNP.e){ BNP.e=1; console.warn('boat names',e); } } } return _df(dt); }; }
// "when i press esc, the panel of options should come up: Save game, giving me the option to rename the save, load game, exit to main menu, etc"
const ESC={pg:'main',ed:0,ask:null};
const escE=t=>String(t==null?'':t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const escName=m=>m.label||'Day '+m.day+', '+m.where;
const escWhen=t=>{ const m=Math.round((Date.now()-t)/60000); return m<1?'just now':m<60?m+' min ago':m<1440?Math.round(m/60)+' h ago':Math.round(m/1440)+(m<2160?' day ago':' days ago'); };
function slotName(i,n){ try{ const v=JSON.parse(localStorage.getItem(slotKey(i))||'null'); if(!v||!v.meta) return false; n=String(n||'').trim().slice(0,40); if(n) v.meta.label=n; else delete v.meta.label; localStorage.setItem(slotKey(i),JSON.stringify(v)); return true; }catch(e){ return false; } }
{ const _ss=slotSave; slotSave=function(i,n){ const o=slotMeta(i), t0=Date.now(), r=_ss.call(this,i), m=slotMeta(i); if(m&&(!o||m.saved>=t0)){ const l=n!=null?n:o&&o.label; if(l) slotName(i,l); } return r; }; }
function escCss(){ if(document.getElementById('escCss')) return; const st=document.createElement('style'); st.id='escCss'; st.textContent=`
#escM.v2{background:rgba(4,12,13,.6);backdrop-filter:blur(3px);-webkit-backdrop-filter:blur(3px)}
#escM.v2 .eb{width:min(480px,94vw);max-height:92vh;display:flex;flex-direction:column;background:linear-gradient(180deg,rgba(16,47,48,.97),rgba(10,32,34,.97));border:1px solid #B99A58;border-radius:4px;outline:1px solid rgba(185,154,88,.35);outline-offset:-7px;color:#EDE3CE;box-shadow:0 24px 70px rgba(0,0,0,.55)}
#escM.v2 h3{background:none;color:#F2E6C9;font-size:27px;text-align:center;padding:24px 20px 2px;letter-spacing:.5px}
#escM.v2 .s0{text-align:center;color:#B99A58;font-size:13px;padding:0 20px 12px}
#escM.v2 .ec{padding:6px 24px 24px;overflow:auto}
#escM.v2 h4{color:#B99A58;font-size:13px;letter-spacing:.04em;text-transform:none;margin:16px 0 6px}
#escM.v2 button{background:none;border:0;border-left:2px solid transparent;border-radius:0;color:#EDE3CE;font-size:20px;padding:9px 12px;margin:0}
#escM.v2 button:hover,#escM.v2 button:focus-visible{background:rgba(185,154,88,.12);border-left-color:#E7C27A;color:#E7C27A;outline:none}
#escM.v2 button.pri{background:none;color:#E7C27A}
#escM.v2 button:disabled{opacity:.45;cursor:default}
#escM.v2 button.sm{display:inline-block;width:auto;font-size:14px;border:1px solid #8E7045;border-radius:3px;padding:6px 11px;margin:3px 5px 3px 0}
#escM.v2 button.sm.on,#escM.v2 button.go{background:#E7C27A;color:#102F30;border-color:#E7C27A}
#escM.v2 .s,#escM.v2 p{font-size:13.5px;line-height:1.45;color:#cdbf9f;margin:4px 0}
#escM.v2 .sv{border-top:1px solid rgba(185,154,88,.28);padding:10px 0 8px;font-size:17px;overflow-wrap:anywhere} #escM.v2 .sv i{display:block;font-style:normal;font-size:13px;color:#cdbf9f;margin:1px 0 5px}
#escM.v2 input{box-sizing:border-box;width:100%;font:inherit;font-size:17px;color:#F2E6C9;background:rgba(0,0,0,.28);border:1px solid #B99A58;border-radius:3px;padding:9px 11px;margin:4px 0 8px} #escM.v2 input:focus{outline:2px solid #E7C27A;outline-offset:1px}
#escM.v2 .row{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:7px 0;font-size:16px;border-top:1px solid rgba(185,154,88,.18)} #escM.v2 .row span:last-child{white-space:nowrap}
@media (max-height:560px){#escM.v2 h3{padding-top:14px;font-size:22px}#escM.v2 button{font-size:17px;padding:6px 12px}}`; document.head.appendChild(st); }
{ const _ui=escUI; escUI=function(){ _ui(); escCss(); const el=document.getElementById('escM'); if(!el.classList.contains('v2')){ el.classList.add('v2'); el.setAttribute('role','dialog'); el.setAttribute('aria-label','Paused'); el.addEventListener('click',e=>{ const b=e.target.closest('button'); if(!b) return; if(b.dataset.p!=null){ e.stopImmediatePropagation(); escAct(b.dataset.p,b.dataset.g); } },true); } }; }
escOpen=function(){ if(GL_||escShown()) return; escUI(); save(); ESC.pg='main'; ESC.ed=0; ESC.ask=null; ckeys_off(); escDraw(); document.getElementById('escM').style.display='flex'; };
function ckeys_off(){ try{ keys.left=keys.right=0; for(const k in ckeys) ckeys[k]=0; }catch(e){} }
function escFree(){ for(let i=1;i<=SLOTS;i++) if(!slotMeta(i)) return i; return 0; }
function escAct(a,g){ const el=document.getElementById('escM'), val=()=>{ const q=el.querySelector('input'); return q?q.value.trim():''; };
  if(a==='res') return escClose(); if(a==='pg'){ ESC.pg=g; ESC.ed=0; ESC.ask=null; return escDraw(); }
  if(a==='new'){ const i=escFree(); if(!i) return; slotSave(i,val()); return escDraw(); }
  if(a==='over'){ if(ESC.ask!=='o'+g){ ESC.ask='o'+g; ESC.ed=0; return escDraw(); } ESC.ask=null; slotSave(+g); return escDraw(); }
  if(a==='ren'){ ESC.ed=+g; ESC.ask=null; return escDraw(); } if(a==='rok'){ slotName(+g,el.querySelector('.sv input').value); ESC.ed=0; return escDraw(); } if(a==='rno'){ ESC.ed=0; return escDraw(); }
  if(a==='del'){ if(ESC.ask!=='d'+g){ ESC.ask='d'+g; return escDraw(); } ESC.ask=null; slotDel(+g); return escDraw(); }
  if(a==='load'){ if(ESC.ask!=='l'+g){ ESC.ask='l'+g; ESC.ed=0; return escDraw(); } ESC.ask=null; escClose(); return slotLoad(+g); }
  if(a==='back'){ if(ESC.ask!=='b'+g){ ESC.ask='b'+g; return escDraw(); } ESC.ask=null; save(); escClose(); return mmGoBack(+g); }
  if(a==='no'){ ESC.ask=null; return escDraw(); }
  if(a==='set'){ const [k,v]=g.split(':'); if(k==='fx') fxSet('on',+v); else { loptSet({[k]:+v}); if(k==='snd') try{ localStorage.setItem('slowwater-sound',v==='1'?'1':'0'); }catch(e){} if(k==='voice'&&v==='0') voxStop(); if(k==='music') try{ if(+v) gmStart(); else gmStop(); }catch(e){} } return escDraw(); }
  if(a==='ch'){ escClose(); return vchPlay(+g); }
  if(a==='title'){ escClose(); save(); lifeAct('title'); } }
escDraw=function(){ const el=document.getElementById('escM'); if(!el) return; const B=(a,g,t,c,x)=>`<button data-p="${a}" data-g="${g==null?'':g}" class="${c||''}" ${x||''}>${t}</button>`, sm=(a,g,t,c)=>B(a,g,t,'sm '+(c||'')), pg=ESC.pg, back='<div style="height:10px"></div>'+B('pg','main','Back'); let T='Paused', h='';
  const L=[]; for(let i=1;i<=SLOTS;i++){ const m=slotMeta(i); if(m) L.push({i,m}); } L.sort((a,b)=>(b.m.saved||0)-(a.m.saved||0)); const pl=S&&placeNear(S.x,800), here='Day '+(S?day():1)+', '+(pl?pl.name:'the canal'), line=m=>`<i>Day ${m.day}, ${escE(m.where)} · saved ${escWhen(m.saved)}</i>`;
  if(pg==='main') h=B('res','','Resume','pri')+B('pg','save','Save game')+B('pg','load','Load game')+B('pg','opt','Options')+(LT?B('pg','ch','Story chapters'):'')+B('title','','Exit to main menu');
  else if(pg==='save'){ T='Save game'; const f=escFree(); h=(f?`<h4><label for="escN">Name this save</label></h4><input id="escN" maxlength="40" autocomplete="off" spellcheck="false" value="${escE(here)}">`+sm('new','','Save','go'):`<p>All ${SLOTS} places are full. Save over one below, or delete one.</p>`);
    if(L.length) h+='<h4>Your saves</h4>'+L.map(({i,m})=>'<div class="sv">'+(ESC.ed===i?`<input maxlength="40" autocomplete="off" spellcheck="false" aria-label="New name" value="${escE(escName(m))}">`+sm('rok',i,'Keep this name','go')+sm('rno',i,'Cancel'):escE(escName(m))+line(m)+(ESC.ask==='o'+i?'<p>Replace this save with where you are now?</p>'+sm('over',i,'Replace it','go')+sm('no','','Cancel'):ESC.ask==='d'+i?'<p>Delete this save for good?</p>'+sm('del',i,'Delete it','go')+sm('no','','Cancel'):sm('ren',i,'Rename')+sm('over',i,'Save over')+sm('del',i,'Delete')))+'</div>').join(''); h+=back; }
  else if(pg==='load'){ T='Load game'; const E_=typeof mmEarlier==='function'?mmEarlier():[]; const w='<p>You will leave the journey you are on. Save it first if you want to come back to this moment.</p>';
    h=L.length?L.map(({i,m})=>'<div class="sv">'+escE(escName(m))+line(m)+(ESC.ask==='l'+i?w+sm('load',i,'Load it','go')+sm('pg','save','Save first')+sm('no','','Cancel'):sm('load',i,'Load'))+'</div>').join(''):'<p>You have no saved games on this map yet. The game also keeps your place by itself as you play.</p>';
    if(E_.length) h+='<h4>Earlier journeys</h4>'+E_.map((q,i)=>'<div class="sv">'+escE(q.where)+', day '+q.day+`<i>Kept when you began a new journey, ${escWhen(q.at)}</i>`+(ESC.ask==='b'+i?'<p>The journey you are on is kept here in its place.</p>'+sm('back',i,'Load it','go')+sm('no','','Cancel'):sm('back',i,'Load'))+'</div>').join(''); h+=back; }
  else if(pg==='opt'){ T='Options'; const o=lopt(), R=(n,k,on,a,z)=>`<div class="row"><span>${n}</span><span>${sm('set',k+':1',a||'On',on?'on':'')}${sm('set',k+':0',z||'Off',on?'':'on')}</span></div>`;
    h=R('Voices','voice',o.voice!==0)+R('Music','music',o.music!==0)+R('Sound effects','snd',!!o.snd)+R('Picture','fx',FXO.on,'New','Original')+`<div class="row"><span>Detail</span><span>${['Low','High','Ultra','Cinema'].map((n,i)=>sm('set','gq:'+i,n,o.gq===i?'on':'')).join('')}</span></div><p>More picture settings are in Options on the main menu.</p>`+back; }
  else if(pg==='ch'){ T='Story chapters'; const st=vchSt(); h=VOX_CH.map(C=>B('ch',C.n,`Chapter ${C.n}: ${C.title}<span class="s" style="display:block">${C.place}, ${st.seen[C.n]?'heard':C.n===4?'plays as you go out onto the tide':'plays when you moor there'}</span>`)).join('')+back; }
  el.innerHTML=`<div class="eb"><h3>${T}</h3><div class="s0">${escE(here)}</div><div class="ec">${h}</div></div>`; const q=el.querySelector('.sv input')||(pg==='save'&&!ESC.ask&&el.querySelector('input'))||null, f=q||el.querySelector('.ec button'); setTimeout(()=>{ if(f&&f.isConnected&&escShown()){ f.focus({preventScroll:!q}); if(q) q.select(); } },0); };
// keys while the panel is up belong to the panel alone (registered before every other listener, see ESCK at the top of the script)
window.__escKey=function(e){ if(!escShown()) return; e.stopImmediatePropagation(); if(e.type!=='keydown') return; const t=e.target, inp=t&&t.tagName==='INPUT'; if(e.key==='Escape'){ e.preventDefault(); if(ESC.ed||ESC.ask){ ESC.ed=0; ESC.ask=null; escDraw(); } else if(ESC.pg!=='main'){ ESC.pg='main'; escDraw(); } else escClose(); return; }
  if(inp){ if(e.key==='Enter'){ e.preventDefault(); if(ESC.ed) escAct('rok',ESC.ed); else escAct('new'); } return; }
  if(e.key==='ArrowDown'||e.key==='ArrowUp'){ e.preventDefault(); const L=[...document.querySelectorAll('#escM button:not(:disabled)')], i=L.indexOf(document.activeElement); if(L.length) L[(i+(e.key==='ArrowDown'?1:-1)+L.length)%L.length].focus(); } };
// "'The day the crate came' sequence should not be in the game for now": the film is set aside, not thrown away. To bring it back, empty this list.
const MEMOFF=['figaro'], MEMAWAY={}; for(const k of MEMOFF){ MEMAWAY[k]=MEMS[k]; delete MEMS[k]; }
{ const _ms=memSoon; memSoon=function(id){ return MEMS[id]?_ms.apply(this,arguments):undefined; }; const _mp=memPump; memPump=function(){ const W=S&&S.life&&S.life.war; if(W&&W.memQ&&W.memQ.some(id=>!MEMS[id])) W.memQ=W.memQ.filter(id=>MEMS[id]); return _mp.apply(this,arguments); }; }
//</PLAY1230>
