// harness: page opened with manual clock
const {chromium}=require('playwright');
exports.open=async(pg='c.html',opt={})=>{
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:opt.w||1280,height:opt.h||720}}); const errs=[]; p.errs=errs;
  p.on('console',m=>{ if(m.type()==='error'||m.type()==='warning') errs.push(m.text().slice(0,400)); }); p.on('pageerror',e=>errs.push('PE '+e.message+(e.stack||'').slice(0,300)));
  await p.addInitScript(({ls})=>{ let sd_=12345; const r_=()=>{ sd_=(sd_*1664525+1013904223)>>>0; return sd_/4294967296; }; if(window.name!=='x'&&'1'==='1'){ Math.random=()=>r_(); window.__seed=n=>{ sd_=n; }; } let q=[],id=0; window.__now=1000; window.requestAnimationFrame=f=>{ q.push(f); return ++id; }; window.cancelAnimationFrame=()=>{}; window.__step=(n=1,dt=33)=>{ for(let i=0;i<n;i++){ window.__now+=dt; const a=q; q=[]; for(const f of a) f(window.__now); } };
    localStorage.setItem('slowwater-prologue-seen','1'); localStorage.setItem('merrily-lsnask','0'); for(const k in ls) if(localStorage.getItem(k)===null) localStorage.setItem(k,ls[k]); window.__shot=()=>{ const g=document.getElementById('g'),c=document.getElementById('c'),o=document.createElement('canvas'); o.width=innerWidth;o.height=innerHeight; const x=o.getContext('2d'); x.drawImage(g,0,0,o.width,o.height); x.drawImage(c,0,0,o.width,o.height); return o.toDataURL('image/jpeg',0.88); }; },{ls:opt.ls||{}});
  await p.goto('http://127.0.0.1:8123/'+pg,{waitUntil:'load',timeout:120000}); return {b,p,errs}; };
exports.shot=async(p,fn,f,arg)=>{ const d=await p.evaluate(new Function('arg','return (async()=>{'+f+';draw();return __shot();})()'),arg); require('fs').writeFileSync(fn,Buffer.from(d.split(',')[1],'base64')); };
exports.start=async p=>{ await p.waitForTimeout(4000); await p.evaluate(()=>{ __step(1); landAct('home'); }); for(let i=0;i<4;i++){ await p.waitForTimeout(1200); await p.evaluate(()=>{ if(!S.x) return; __step(1); }); } };
