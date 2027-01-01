// the tidal crossing on Level 2, by state
const H=require(process.env.H||'../../fx/tests/h.js');
(async()=>{ const {b,p,errs}=await H.open(process.argv[2]||'index.html',{w:400,h:250,ls:{'slowwater-world':'lt'}}); await p.waitForTimeout(3000);
await p.evaluate(()=>{ __step(1); landAct('new'); }); for(let i=0;i<4;i++){ await p.waitForTimeout(1000); await p.evaluate(()=>{ if(S&&S.x!=null) __step(1); }); }
const go=async(n,m,f)=>{ await p.evaluate(({m,f})=>{ if(m===20) VX.ch=null; S.foot=null; S.moored=f==='moor'; S.T=Math.floor(S.T/1440)*1440+(f==='night'||f==='moor'?1380:720); S.x=XM(m); },{m,f}); await p.waitForTimeout(3500); console.log(n,'->',await p.evaluate(()=>[WORLD,document.body.classList.contains('playing'),musNow(),GM.a&&GM.a.getAttribute('src'),VX.ch?'chapter':'',GM.a&&+GM.a.volume.toFixed(2)].join(' '))); };
await go('before Tarleton Lock',7.1); await go('on the Douglas',8.5); await go('on the Ribble',13); await go('off the tide',15.5); await go('back on it at night, within eight minutes',14,'night'); await go('moored at night past the crossing',20,'moor');
console.log(errs.filter(x=>!/GL Driver/.test(x)).slice(0,5)); await b.close(); })().catch(e=>{ console.log('ERR',e); process.exit(1); });
