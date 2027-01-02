// The Snug inside a pub; serve the game on 127.0.0.1:8123 first. H is tools/fx/tests/h.js with autoplay allowed
const H=require(process.env.H||'../../fx/tests/h.js');
(async()=>{ const {b,p,errs}=await H.open(process.argv[2]||'index.html',{w:400,h:250}); await H.start(p); let bad=0;
const w=ms=>p.waitForTimeout(ms), ev=(f,a)=>p.evaluate(f,a), src=()=>ev(()=>(GM.a&&GM.a.getAttribute('src')||'').replace('audio/','')+(GM.a.paused?' (stopped)':''));
const end=async()=>{ await ev(()=>{ GM.a.pause(); GM.a.dispatchEvent(new Event('ended')); }); await w(2300); };
const ck=async(n,want)=>{ const s=await src(), ok=typeof want==='string'?s===want:want(s); if(!ok) bad++; console.log(ok?'ok  ':'BAD ',n,'->',s); };
const P='the-snug.mp3', M='market-day.mp3', own=s=>s!==M&&s!==P&&!/stopped/.test(s);
const into=i=>ev(i=>{ const l=PLACES.filter(q=>servicePts(q).some(x=>x.k==='pub')); pubEnter(l[i]); return PUB.name+' at '+l[i].name; },i), _=0;
await ev(()=>{ S.weather={type:'clear',until:1e12}; S.moored=true; S.T=Math.floor(S.T/1440)*1440+720; }); await w(2500); await ck('moored by day',own);
await ev(()=>goAshore('a')); await w(4500); await ck('in town',M);
console.log('into',await into(0)); let t=0; while(t<40&&(await src())!==P){ await w(1000); t++; } await ck('in the pub, after '+t+' s',P); await w(1500);
await ev(()=>pubLeave()); await w(3500); await ck('back in the street: finishes its tune',P); await end(); await ck('then the next piece',s=>!/stopped/.test(s)&&s!==P);
await into(0); await w(3500); await ck('same pub at once: not started again',s=>s!==P); await ev(()=>pubLeave());
console.log('into',await into(1)); await w(5000); await ck('another pub',P);
await end(); await ck('next',own); await w(1300); await end(); await ck('next',own); await w(1300); await end(); await ck('returns after two',P);
await ev(()=>{ VX.speaking=true; voxDuck(true); }); await w(1500); const v=await ev(()=>GM.a.volume); if(v>0.17) bad++; console.log('under a voice, volume',v.toFixed(2)); await ev(()=>{ VX.speaking=false; voxDuck(false); });
console.log('soundtrack row',await ev(()=>ST_TRACKS.filter(x=>x.f==='the-snug.mp3').map(x=>x.n+', '+x.w).join()));
const e=errs.filter(x=>!/GL Driver/.test(x)); console.log(bad?bad+' BAD':'all ok','errors',e.slice(0,6)); await b.close(); process.exit(bad?1:0); })().catch(e=>{ console.log('ERR',e); process.exit(1); });
