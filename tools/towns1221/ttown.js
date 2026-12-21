const {chromium}=require('playwright'); const fs=require('fs'), path=require('path'); const ROOT='/home/user/site';
(async()=>{ const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p=await b.newPage({viewport:{width:1100,height:680},deviceScaleFactor:+(process.env.DSF||1)});
 p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,400)));
 await p.route('http://game.local/**',r=>{ let u=new URL(r.request().url()).pathname; if(u==='/') u='/index.html'; const f=path.join(ROOT,decodeURIComponent(u)); if(fs.existsSync(f)) r.fulfill({body:fs.readFileSync(f),contentType:f.endsWith('.html')?'text/html':f.endsWith('.png')?'image/png':f.endsWith('.webp')?'image/webp':f.endsWith('.jpg')?'image/jpeg':'application/octet-stream'}); else r.fulfill({status:404,body:''}); });
 await p.addInitScript(w=>{ try{ localStorage.setItem('slowwater-world',w); }catch(e){} },process.env.WORLD||'ll');
 if(process.env.INIT) await p.addInitScript(process.env.INIT);
 await p.goto('http://game.local/'); await p.waitForTimeout(4000); await p.evaluate(()=>{ landClose(); S=newState('Merrily',0); seasStart(); startGame(true); });
 for(let i=0;i<30;i++){ await p.waitForTimeout(1000); if(await p.evaluate(()=>GLR.ok)) break; }
 if(process.env.PRE) console.log('PRE',await p.evaluate(e=>{ try{ return JSON.stringify(eval(e)); }catch(q){ return 'E '+q.message; } },process.env.PRE));
 await p.evaluate(sx=>{ const st=document.createElement("style"); st.textContent="body>*:not(canvas){display:none!important}"; document.head.appendChild(st); S.x=sx; S.speed=0; S.throttle=0; S.moored=true; S.T=Math.floor(S.T/1440)*1440+12*60; },+process.env.SX);
 for(let i=0;i<120;i++){ await p.waitForTimeout(1000); if(await p.evaluate(m=>GLR.townMOk(m),process.env.MESH)) { console.log('model ok',i); break; } } await p.waitForTimeout(3000);
 const V=JSON.parse(process.env.VIEWS); let k=0; for(const v of V){ await p.evaluate(v=>{ if(v.foot){ S.foot={s:v.foot[0],l:v.foot[1],a:v.foot[2],who:'a',fv:1}; S.cam=10; window.__PM=null; } else { S.foot=null; S.cam=0; window.__PM=v.pm; } if(v.ev) eval(v.ev); },v); await p.waitForTimeout(+(process.env.WT||5000)); await p.screenshot({path:`/home/user/work/shots/${process.env.TAG}_${k++}.png`}); if(v.post) console.log('POST',await p.evaluate(e=>JSON.stringify(eval(e)),v.post)); }
 await b.close(); })();
