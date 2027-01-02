// plays the town and night rules through by state; serve the game on 127.0.0.1:8123 first. H is tools/fx/tests/h.js with autoplay allowed
const H=require(process.env.H||'../../fx/tests/h.js');
(async()=>{ const {b,p,errs}=await H.open(process.argv[2]||'index.html',{w:400,h:250}); await H.start(p); let bad=0;
const w=ms=>p.waitForTimeout(ms), src=()=>p.evaluate(()=>(GM.a&&GM.a.getAttribute('src')||'').replace('audio/','')+(GM.a.paused?' (stopped)':'')), ev=f=>p.evaluate(f);
const end=async()=>{ await ev(()=>{ GM.a.pause(); GM.a.dispatchEvent(new Event('ended')); }); await w(2300); };
const ck=async(n,want)=>{ const s=await src(), ok=typeof want==='string'?s===want:want(s); if(!ok) bad++; console.log(ok?'ok  ':'BAD ',n,'->',s); };
const M='market-day.mp3', N='lamp-in-the-window.mp3', own=s=>s!==M&&s!==N&&!/stopped/.test(s);
await ev(()=>{ S.weather={type:'clear',until:1e12}; S.moored=true; S.T=Math.floor(S.T/1440)*1440+720; }); await w(2500); await ck('moored by day',own);
await ev(()=>{ S.T+=600; }); await w(4000); await ck('moored, 10 PM',N);
await ev(()=>goAshore('a')); await w(3500); await ck('ashore at night: does not cut in',N); await end(); await ck('then the town piece',M);
await ev(()=>goAshore()); await w(2500); await ck('back aboard, same night: carries on',M); await end(); await ck('next',own); await w(1300); await end(); await ck('next',own); await w(1300); await end(); await ck('night piece returns after two',N);
await ev(()=>{ S.T+=180; }); await w(1500); await end(); await ck('1 AM, same night: others first',own);
await ev(()=>{ S.T+=660; }); await w(2500); await end(); await ck('noon',own);
await ev(()=>{ S.T+=600; S.moored=false; }); await w(3000); await ck('under way at night: nothing of its own',own);
await ev(()=>{ S.moored=true; MVS.st=1; }); await w(3000); await ck('Maiden Voyage has the floor',own); await ev(()=>{ MVS.st=0; }); await w(3000); await ck('new night, moored',N);
await ev(()=>{ VX.speaking=true; voxDuck(true); }); await w(1500); const v=await ev(()=>GM.a.volume); if(v>0.17) bad++; console.log('under a voice, volume',v.toFixed(2)); await ev(()=>{ VX.speaking=false; voxDuck(false); });
await ev(()=>gmToggle()); await w(4500); await ck('music off',s=>/stopped/.test(s));
const e=errs.filter(x=>!/GL Driver/.test(x)); console.log(bad?bad+' BAD':'all ok','errors',e.slice(0,5)); await b.close(); process.exit(bad||e.length?1:0); })().catch(e=>{ console.log('ERR',e); process.exit(1); });
