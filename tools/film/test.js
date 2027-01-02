const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const pg=process.argv[2],vid=process.argv[3],mode=process.argv[4];
const roots=['/home/user/pub/out/film','/home/user/merrily','/mnt/project-files/game'];
const mt={'.html':'text/html','.mp3':'audio/mpeg','.json':'application/json','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.mp4':'video/mp4'};const miss=new Set();
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);let f=u==='/'?`/tmp/bd/t/${pg}.html`:null,t;if(u.includes('figaro-upgrade')){if(vid==='none'){r.writeHead(404);return r.end()}if(vid==='webm'){f='/tmp/fm/test.webm';t='video/webm'}}if(!f)for(const x of roots)if(fs.existsSync(x+u)){f=x+u;break}if(!f){miss.add(u);r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':t||mt[path.extname(f)]||'application/octet-stream','content-length':fs.statSync(f).size});fs.createReadStream(f).pipe(r)}).listen(0);
(async()=>{const b=await chromium.launch({args:[...(mode==='block'?[]:['--autoplay-policy=no-user-gesture-required']),'--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--mute-audio']});const p=await b.newPage({viewport:{width:960,height:540}});
const err=[];p.on('pageerror',e=>err.push(e.message.slice(0,200)));
await p.addInitScript(()=>{try{localStorage.setItem('slowwater-world','lt')}catch(e){}});
await p.goto('http://127.0.0.1:'+srv.address().port+'/',{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(2500);
const ev=(f,a)=>p.evaluate(f,a),W=ms=>p.waitForTimeout(ms),J=x=>console.log(JSON.stringify(x));
J(await ev(()=>({PG,LT:!!LT,h264:document.createElement('video').canPlayType('video/mp4; codecs="avc1.64001f,mp4a.40.2"')})));
if(mode==='chor'){J(await ev(async()=>{const W=ms=>new Promise(r=>setTimeout(r,ms));LJOUR=new Audio('audio/fell-journey-1.mp3');LJOUR.volume=.7;await LJOUR.play();landChoPre();await W(2500);landChorus();await W(4000);return{same:LJOUR===LCHO,t:LCHO.currentTime,d:LCHO.duration,v:LCHO.volume,paused:LCHO.paused}}))}
else{
await ev(()=>{voxLoadAll();landClose();S=newState('Merrily',0);seasStart();startGame(true);S.monocle=1;for(const k of [1,2,3,4,5])vchSt().seen[k]=1});await W(2500);
if(pg==='f'){J(await ev(()=>Object.entries(VX.pk).map(([k,v])=>[k,v.buf&&v.buf.byteLength,VOX_PK[k]])))}
else if(mode==='lan'){J(await ev(()=>({mono:S.monocle,miss:VOX_CH[5].x.filter(x=>x.t&&!voxHas(x.w,x.t)).map(x=>x.t)})));
 await ev(()=>{window.LOG=[];const s=voxSay;voxSay=function(w,t,d){const r=s(w,t,d);LOG.push([w,t.slice(0,40),r]);return r};vchPlay(6)});await W(6000);
 await ev(()=>{window.requestAnimationFrame=()=>0});await W(1000);J(await ev(()=>LOG));J(await ev(async()=>{const c=new OfflineAudioContext(1,24000,24000),o=[];let n=0;for(const k in VOX_DUR){const e=VOX_DUR[k];if(e[1]!=='c3')continue;const a=await c.decodeAudioData(VX.pk.c3.buf.slice(e[2],e[2]+e[3]));n++;if(Math.abs(a.duration-e[0])>.25)o.push([k,e[0],a.duration])}return[n,o,S.monocle]}))}
else{await ev(()=>{if(VX.ch)vchEnd(true);vchSt().seen[6]=1;const Wr=S.life&&S.life.war;if(Wr&&Wr.mem)Wr.mem.push('justus');S.x=END1-30;S.moored=true;S._tewFilm=1;});
 await ev(MODE=>{const r=S.T;window.T0=r;if(MODE==='block'){const o=HTMLMediaElement.prototype.play;let n=0;HTMLMediaElement.prototype.play=function(){if(this.tagName==='VIDEO'&&!n++)return Promise.reject(new DOMException('x','NotAllowedError'));return o.call(this)}}tewFilm();window.requestAnimationFrame=()=>0},mode);await W(3500);const q=()=>ev(()=>{const v=document.querySelector('#tewf video');return{t:v&&v.currentTime,d:v&&v.duration,vol:v&&v.volume,muted:v&&v.muted,pl:!!document.getElementById('tewpl'),sk:!!document.getElementById('tewsk'),gmOn:GM.on,gmv:GM.a&&[GM.a.volume,GM.a.paused],mono:S.monocle||0,mon2:S.mon2||0,txt:(document.getElementById('tewf')||{}).innerText,dT:S.T-T0,busy:tlkBusy()}});
 J(await q());
 if(mode==='block'){await p.click('#tewpl').catch(e=>J('noplaybtn'));await W(1500);J(await q());await b.close();return srv.close()}
 if(mode==='skip')await p.keyboard.press('Escape');else if(mode==='play'){await ev(()=>{document.querySelector('#tewf video').currentTime=50});await W(2500);J(await q());await p.screenshot({path:'mid.png'});await ev(()=>{document.querySelector('#tewf video').currentTime=83.5});await W(3500)}
 await W(2500);J(await q());
 for(let i=0;i<12&&!await ev(()=>!!document.getElementById('tewgo'));i++){await ev(()=>{const b=[...document.querySelectorAll('#tewf button')].pop();b&&b.click()});await W(800)}
 J(await q());await p.screenshot({path:`quay-${vid}-${mode}.png`});
 if(await ev(()=>!!document.getElementById('tewag'))){await p.click('#tewag');await W(1500);J(['again',await q()]);if(mode==='skip')await p.click('#tewsk').catch(()=>0);await W(1000)}
 await ev(()=>{const b=document.getElementById('tewno');b&&b.click()});await W(1500);J(await ev(()=>[!!document.getElementById('tewf'),!!document.getElementById('tewb'),GM.on,DRIVER.mono]));await p.click('#tewb',{timeout:3000}).catch(e=>J('no tewb'));await W(800);J(await ev(()=>!!document.getElementById('tewgo')));await ev(()=>document.getElementById('tewgo').click());await W(1200);J(await ev(()=>document.body.innerText.slice(-300)))}
}
J({err,miss:[...miss].slice(0,8)});await b.close();srv.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1)});
