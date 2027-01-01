const {chromium}=require('playwright'); const fs=require('fs'), path=require('path'); const ROOT='/tmp/claude-0/l3/site';
(async()=>{ const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p=await b.newPage({viewport:{width:800,height:450}});
 p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,400))); p.on('console',m=>{ if(m.type()==='error') console.log('ERR',m.text().slice(0,300)); });
 await p.route('http://game.local/**',r=>{ let u=new URL(r.request().url()).pathname; if(u==='/') u='/index.html'; const f=path.join(ROOT,decodeURIComponent(u)); if(fs.existsSync(f)) r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('.html')?'text/html':'application/octet-stream'}); else r.fulfill({status:404,body:''}); });
 await p.addInitScript(()=>{localStorage.setItem('slowwater-prologue-seen','1');window.__MMKEEP=1;}); await p.goto('http://127.0.0.1:8123/r1.html'); await p.waitForTimeout(3000); await p.evaluate(()=>l3Start());
 for(let i=0;i<60;i++){ await p.waitForTimeout(1000); if(await p.evaluate(()=>L3.ready&&L3.x!=null)) break; }
 await p.evaluate(()=>{ window.requestAnimationFrame=()=>0; }); await p.waitForTimeout(500);
 const ch=+(process.env.CH||2600);
 await p.evaluate((ch)=>{ const C=L3.R.C,P=L3.R.P; let i=C.findIndex(c=>c>=ch); L3.x=P[i][0]; L3.z=P[i][1]; L3.best=C[i]; L3.ri=i; L3.carry=true; L3.seen={start:1,litter:1}; L3.q.length=0; L3.cur=null; L3.clk=19.5; window.setTimeout=(f)=>{ try{ f(); }catch(e){} return 0; }; l3CampStart(); },ch);
 console.log('camp',await p.evaluate(()=>!!L3.camp), 'T',await p.evaluate(()=>L3_CHORES.T));
 for(const t of JSON.parse(process.env.TS||'[4,10,18]')){ await p.evaluate(async(t)=>{ L3.camp.t=t; L3.camp.step=0; L3.camp.fyaw=null; L3.camp.tentP=0.8; for(let i=0;i<4;i++){ l3FrameLoop(performance.now()); await new Promise(r=>{ const c=new MessageChannel(); c.port1.onmessage=r; c.port2.postMessage(0); }); } },t); await p.screenshot({path:'/tmp/w/up/camp_'+t+'.png'}); console.log(t, JSON.stringify(await p.evaluate(()=>({a:L3.camp.fg&&L3.camp.fg.act,step:L3.camp.step})))); }
 await b.close(); })();
