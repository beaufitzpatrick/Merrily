const H=require('./hs.js');(async()=>{const [,,pg]=process.argv;const {b,p,errs}=await H.open(pg,{w:640,h:400,ls:{'slowwater-world':'ll','merrily-cruise':'1','merrily-home':'1','slowwater-llstart':'ski'}});await p.waitForTimeout(2500);
const ev=async(n,f)=>console.log(n,JSON.stringify(await p.evaluate(f).catch(e=>'ERR '+e.message.slice(0,260))));
await ev('start',()=>{__step(1);landAct('home');if(typeof glEnd==='function')glEnd();S.x-=500;S.money=S.money;draw=()=>{};return S.x});
await p.keyboard.press('Escape'); await p.waitForTimeout(300);
await ev('open',()=>[escShown(),[...document.querySelectorAll('#escM button')].map(b=>b.textContent)]); await p.screenshot({path:'up/esc_main.png',timeout:60000}).catch(e=>console.log('shot',e.message.slice(0,80)));
await p.click('#escM button:has-text("Save game")',{force:true}); await p.waitForTimeout(200); await p.keyboard.type('Before the locks Mw'); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
await ev('saved',()=>[S.x,slotMeta(1).label]);
await p.click('#escM button:has-text("Rename")',{force:true}); await p.waitForTimeout(200); await p.keyboard.type('Sunday morning'); await p.keyboard.press('Enter'); await ev('renamed',()=>slotMeta(1).label); await p.screenshot({path:'up/esc_save.png',timeout:60000}).catch(()=>{});
await ev('old save without a name',()=>{const v=JSON.parse(localStorage.getItem(slotKey(1)));delete v.meta.label;localStorage.setItem(slotKey(2),JSON.stringify(v));escDraw();return document.querySelectorAll('#escM .sv').length});
await p.keyboard.press('Escape'); await p.keyboard.press('Escape'); await ev('closed',()=>{const r=escShown();S.x-=3000;__step(1);return [r,S.x]});
await p.keyboard.press('Escape'); await p.click('#escM button:has-text("Load game")',{force:true}); await p.click('#escM button:text-is("Load") >> nth=0',{force:true}); await p.waitForTimeout(150); await p.click('#escM button:has-text("Load it")',{force:true}).catch(()=>{}); await p.waitForTimeout(4000);
await ev('loaded',()=>{ return [S&&S.x,escShown()]});
await p.evaluate(()=>{ if(document.getElementById('land')&&!escShown()) 0; }); await p.keyboard.press('Escape'); await p.click('#escM button:has-text("Exit to main menu")',{force:true}).catch(e=>console.log('exit',e.message.slice(0,80))); await p.waitForTimeout(1500); await ev('title',()=>[document.body.classList.contains('playing'),document.getElementById('land').className]);
console.log([...new Set(errs)].filter(e=>!/GPU|404/.test(e)).slice(0,5)); await b.close();})()
