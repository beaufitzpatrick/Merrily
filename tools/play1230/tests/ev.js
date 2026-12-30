// each lesson at its own event, and not at a stale one. node ev.js page world
const H=require('./hs.js');(async()=>{const [,,pg,wd]=process.argv;const {b,p,errs}=await H.open(pg,{w:320,h:180,ls:wd==='ll'?{'slowwater-world':'ll','merrily-cruise':'1','merrily-home':'1','slowwater-llstart':'ski'}:{'slowwater-world':'lt','merrily-cruise':'0'}});await p.waitForTimeout(2500);
console.log(wd,await p.evaluate((wd)=>{ __step(1); if(wd==='ll')landAct('home'); if(typeof glEnd==='function')glEnd(); if(!S||!S.life)S=newState('Merrily',0); draw=()=>{}; sndUpdate=()=>{}; lsnBreath=()=>false; lsnTeaFirst=()=>false; let clk=performance.now()+1e6; performance.now=()=>clk;
 const out=[]; let got=0; const TR=TRAFFIC; const real=lsnAsk; lsnAsk=function(n){ got=got||n; const st=lsnSt(); st.seen[n]={d:day()}; st.last=st.trv||0; LSP.t=clk; return true; };
 const setup=(only,o={})=>{ S=newState('Merrily',0); S.T=((o.se==null?1:o.se)*SEASON_LEN+3)*1440+(o.h||12)*60; startGame(false); if(S.cruise&&S.cruise.way){S.cruise.way.off=1;S.cruise.way.br=2;} S.weather={type:'clear',until:1e12}; S.wind={from:1,sp:3}; S.water=280;S.cassette=5;S.battery=90;S.diesel=80;S.cabin=19; S.moored=false; S.speed=1; S.dir=wd==='ll'?-1:1; TR.length=0; SCENE=null; S.x=o.x!=null?o.x:26000; if(wd==='lt'&&o.x==null) S.x=4000; const st=lsnSt(); st.seen={}; for(const l of LSN_DATA) if(!only.includes(l.n)) st.seen[l.n]={d:1}; st.last=null; for(const k in LSN) if(/^(h|m|mw|d1|x1|w1|in|u|l2)\\d*$/.test(k)) delete LSN[k]; LSN.wait=0; LSP.t=0; got=0; if(!o.gap){ LSP.s=S; LSP.lx=S.x; LSP.p={}; } else { st.last=st.trv||0; LSP.t=clk; } run(3); };
 const run=(n=6)=>{ for(let i=0;i<n&&!got;i++){ clk+=1500; lsnFrame(1.5); } };
 const T=(name,want,only,o,f)=>{ try{ setup(only,o); const pre=got; f(); run(); out.push((got===want?'ok   ':'FAIL ')+name+' got '+got+(pre?' (before the event!)':'')); }catch(e){ out.push('ERR  '+name+' '+e.message.slice(0,90)); } };
 const mid=(()=>{ for(let x=wd==='ll'?26000:4000;;x+=wd==='ll'?-37:37){ if(x<100||x>60000) return 26000; if(lockDist(x)>150&&!inTunnel(x)&&!canWind.call(null,(S.x=x))&&!MOORED.some(b=>Math.abs(b.x-x)<200)) return x; } })(); const M={x:mid};
 T('2 scrape, then stopped',2,[2],M,()=>{ S.hull-=2; run(1); S.speed=0; });
 T('2 scrape left 400 m behind',0,[2],M,()=>{ S.hull-=2; run(1); for(let i=0;i<10;i++){S.x+=S.dir*40; run(1);} S.speed=0; });
 T('2 scrape during the gap, gap over later',0,[2],{...M,gap:1},()=>{ S.hull-=2; run(2); lsnSt().trv+=5000; clk+=4e6; S.speed=0; });
 T('3 cassette full, inside the long gap',3,[3],{...M,gap:1},()=>{ S.cassette=85; S.speed=0; clk+=200000; });
 T('7 water low, inside the long gap',7,[7],{...M,gap:1},()=>{ S.water=60; S.speed=0; clk+=200000; });
 T('4 weed, straight after another lesson',4,[4],{...M,gap:1},()=>{ S.weed=true; S.speed=0; });
 T('12 battery',12,[12],M,()=>{ S.battery=40; S.speed=0; });
 T('14 diesel',14,[14],M,()=>{ S.diesel=20; S.speed=0; });
 T('11 oncoming boat',11,[11],M,()=>{ TR.push({x:S.x+S.dir*60,v:-S.dir*1.3,v0:1,lat:0,name:'Test'}); });
 T('17 moored boat ahead',17,[17],M,()=>{ S.speed=1.6; MOORED.push({x:S.x+S.dir*80,name:'T'}); run(); MOORED.pop(); });
 T('17 nothing about',0,[17],M,()=>{});
 T('19 rain',19,[19],M,()=>{ S.weather={type:'rain',until:1e12}; });
 T('32 reverse',32,[32],M,()=>{ S.speed=-0.6; S.throttle=-2; });
 T('33 wind',33,[33],M,()=>{ S.wind={from:1,sp:14}; });
 T('6 first mooring',6,[6],M,()=>{ S.speed=0; S.moored=true; });
 T('34 casting off',34,[34],M,()=>{ S.speed=0; S.moored=true; run(2); S.moored=false; });
 T('34 cast off long ago, gap over now',0,[34],{...M,gap:1},()=>{ S.moored=true; run(2); S.moored=false; run(3); lsnSt().trv+=5000; clk+=4e6; });
 T('31 aground on the bank',31,[31],M,()=>{ S.hull-=2; run(1); S.speed=0; });
 T('10 cold evening',10,[10],{...M,h:19},()=>{ S.speed=0; S.moored=true; S.cabin=9; S.stove=0; });
 T('29 ice',29,[29],{...M,se:3,h:8},()=>{ S.speed=0; S.moored=true; S.iceUntil=S.T+300; });
 T('29 cold but no ice',0,[29],{...M,se:3,h:8},()=>{ S.speed=0; S.moored=true; S.iceUntil=0; });
 T('28 streaming windows',28,[28],{...M,se:3,h:7},()=>{ S.speed=0; S.moored=true; S.cabin=18; });
 T('28 mild morning',0,[28],{...M,se:1,h:9},()=>{ S.speed=0; S.moored=true; S.cabin=19; });
 if(wd==='ll'){ const P=PLACES.find(q=>q.id==='gar'); T('16 where she can turn',16,[16],M,()=>{ S.x=P.x!=null?P.x:P.x0; run(1); S.x+=0; let g=0; while(lockDist(S.x)<=0&&g++<50) S.x+=3; }); T('16 open country',0,[16],M,()=>{}); T('9 Foulridge, straight after another',9,[9],{x:TUNNELS.find(t=>/^F/.test(t.name)).x1+60,gap:1},()=>{}); }
 else { const K=LOCKS.find(k=>/Tarleton Lock/.test(k.name)); T('20 Tarleton',20,[20],{x:K.x0-60,gap:1},()=>{}); T('past Lancaster, low water',0,[7],{x:LSP_LAN+500},()=>{ S.water=50; S.speed=0; }); }
 return '\n'+out.join('\n'); },wd).catch(e=>'ERR '+e.message.slice(0,400))); console.log([...new Set(errs)].filter(e=>!/GPU|404/.test(e)).slice(0,4)); await b.close();})()
