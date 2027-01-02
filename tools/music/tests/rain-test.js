// Rain on the Roof; serve the game on 127.0.0.1:8123 first. H is tools/fx/tests/h.js with autoplay allowed
const H=require(process.env.H||'../../fx/tests/h.js');
(async()=>{ const {b,p}=await H.open(process.argv[2]||'index.html',{w:400,h:250}); await H.start(p); let bad=0;
const w=ms=>p.waitForTimeout(ms), ev=(f,a)=>p.evaluate(f,a), src=()=>ev(()=>(GM.a&&GM.a.getAttribute('src')||'').replace('audio/','')+(GM.a.paused?' (stopped)':''));
const end=async()=>{ await ev(()=>{ GM.a.pause(); GM.a.dispatchEvent(new Event('ended')); }); await w(2300); }, sky=t=>ev(t=>{ S.weather={type:t,until:1e12}; },t);
const ck=async(n,want)=>{ const s=await src(), ok=typeof want==='string'?s===want:want(s); if(!ok) bad++; console.log(ok?'ok  ':'BAD ',n,'->',s); };
const R='rain-on-the-roof.mp3', N='lamp-in-the-window.mp3', M='market-day.mp3', own=s=>![R,N,M].includes(s)&&!/stopped/.test(s);
await sky('clear'); await ev(()=>{ S.moored=true; S.T=Math.floor(S.T/1440)*1440+720; }); await w(2500); console.log('season',await ev(()=>seasonIdx())); await ck('dry day',own);
await sky('rain'); await w(4500); await ck('rain begins',R);
await sky('clear'); await w(2000); await ck('stops raining: finishes its tune',R); await end(); await ck('next',own);
await sky('rain'); await w(3000); await ck('a second shower soon after: not started again',own);
await sky('clear'); await ev(()=>{ S.T+=600; }); await w(4000); await ck('moored at night',N);
await sky('rain'); await w(3000); await ck('rain on a night moored up: the lamp stays',N);
await ev(()=>{ S.T+=840; goAshore('a'); }); await w(2500); await end(); await ck('ashore in town in the rain',M); await ev(()=>goAshore());
await sky('clear'); await ev(()=>{ const q=Math.floor(S.T/1440); let d=q; while(Math.floor(d/SEASON_LEN)%4!==3) d++; S.T=(d+2)*1440+720; S.moored=true; }); await w(2000); console.log('season',await ev(()=>seasonIdx()));
await end(); await ck('dry winter day: cuts in on nothing',own); await w(1300); await end(); await ck('next',own); await w(1300); await end(); await ck('takes its turn after two',R);
await w(1300); await end(); await sky('snow'); await w(3000); await ck('snow straight after: not again yet',own);
await ev(()=>{ MUS.at.rain-=600000; S.weather={type:'clear',until:1e12}; }); await w(1500); await sky('snow'); await w(4500); await ck('snow later on',R);
console.log(bad?bad+' BAD':'all ok'); await b.close(); process.exit(bad?1:0); })().catch(e=>{ console.log('ERR',e); process.exit(1); });
