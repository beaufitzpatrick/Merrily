// ---------- the last sixteen: when they belong and where they are seen from (2027-01-01) ----------
// need: what the journey itself must already have shown. It is read from the saved game and nothing is ever written to it; with no save, or in any doubt, the moment stays out.
const s4Sv=f=>{ try{ const q=loadSave(); return !!(q&&typeof q==='object'&&f(q)); }catch(e){ return false; } }, s4Mem=(q,id)=>{ const m=q.life&&q.life.war&&q.life.war.mem; return Array.isArray(m)&&(id?m.includes(id):m.length>0); };
const S4NEED={ photo:()=>s4Sv(q=>!!(q.cruise&&q.cruise.way&&q.cruise.way.off)||s4Mem(q)), // after the talk about her ashes at the first cast-off, or one of his memories of her
 runner:()=>s4Sv(q=>s4Mem(q,'fells')) }; // after his memory of the two of them on the fells
MMSC.push(
 {id:'book',draw:'book',tone:'peace',parts:'mag',wx:['clear','cloudy'],cam:'seat',dur:210,seasons:[0,1,2]},
 {id:'firstdrop',draw:'firstdrop',tone:'humour',parts:'ma',wx:['cloudy'],cam:'rail',dur:82,seasons:[0,1,2]},
 {id:'swan',draw:'swan',tone:'humour',parts:'mag',wx:['clear','cloudy'],cam:'swan',dur:200},
 {id:'kingfisher',draw:'kingfisher',tone:'nature',parts:'dmag',wx:['clear','cloudy'],cam:'king',dur:200},
 {id:'crumbs',draw:'crumbs',tone:'nature',parts:'mag',wx:['clear','cloudy'],cam:'ducks',dur:200},
 {id:'rope',draw:'rope',tone:'humour',parts:'mag',wx:['clear','cloudy'],cam:'seat',dur:250,seasons:[0,1,2]},
 {id:'wateringcan',draw:'wateringcan',tone:'humour',parts:'ma',wx:['cloudy'],cam:'bed',dur:84,seasons:[0,1,2]},
 {id:'panels',draw:'panels',tone:'peace',parts:'ma',wx:['clear'],cam:'panels',dur:180,seasons:[2]},
 {id:'inspect',draw:'inspect',tone:'peace',parts:'mag',wx:['clear','cloudy'],cam:'paint',dur:138},
 {id:'stick',draw:'stick',tone:'friend',parts:'mag',wx:['clear','cloudy'],cam:'door',dur:180},
 {id:'reflection',draw:'reflection',tone:'friend',parts:'mag',wx:['clear'],cam:'water',dur:210},
 {id:'passing',draw:'passing',tone:'peace',parts:'mag',wx:['clear','cloudy'],cam:'passing',dur:125},
 {id:'washing',draw:'washing',tone:'humour',parts:'ma',wx:['cloudy'],cam:'line',dur:78,seasons:[0,1,2]},
 {id:'drawer',draw:'drawer',tone:'peace',parts:'dmagsn',wx:['clear','cloudy','rain','fog','snow'],cam:'drawer',dur:205,inside:1},
 {id:'photo',draw:'photo',tone:'reflect',parts:'gsn',wx:['clear','cloudy','rain','fog','snow'],cam:'cabin',dur:240,inside:1,need:'photo'},
 {id:'runner',draw:'runner',tone:'reflect',parts:'mag',wx:['clear','cloudy'],cam:'runner',dur:110,need:'runner'});
Object.assign(MMCAM,{
 swan:{a:[-7.9,7.4,2.3,-4.5,0.5,0.98,18],b:[-6.9,5.9,2.0,-4.45,0.45,1.02,17.5],t:50},
 king:{a:[1.9,6.4,3.1,-3.0,0.4,2.3,17],b:[0.3,5.1,2.9,-2.85,0.3,2.42,16],t:50},
 panels:{a:[1.4,5.0,3.9,-1.7,-0.1,2.3,18],b:[-0.3,3.5,3.55,-1.75,-0.15,2.40,17],t:50},
 paint:{a:[-5.0,-6.5,2.3,-2.5,-1.5,1.05,18],b:[-2.2,-6.3,2.1,-0.2,-1.5,1.10,18],t:150},
 door:{a:[-8.3,-2.4,2.5,-3.55,-0.12,1.38,17],b:[-6.5,-1.75,2.25,-3.55,-0.08,1.36,17],t:50},
 water:{a:[-11.4,7.0,1.9,-3.7,0.8,0.30,17],b:[-9.9,6.3,1.6,-3.7,0.85,0.28,16.5],t:60},
 passing:{a:[1.9,-1.9,3.75,-3.9,1.5,2.05,23],b:[0.5,-1.75,3.5,-3.6,1.4,2.1,21],t:60},
 line:{a:[-7.9,4.6,3.2,-2.7,0.0,2.55,16],b:[-5.9,3.3,3.25,-2.72,-0.02,2.60,16],t:46},
 drawer:{a:[-1.60,0.46,1.46,-0.15,-0.11,0.76,31],b:[-1.52,0.44,1.44,-0.13,-0.10,0.76,30],t:60},
 runner:{a:[1.9,-0.9,3.25,-3.3,0.1,2.30,20],b:[0.7,-1.0,3.15,-3.2,0.1,2.36,19],t:60}});
{ const _mp=mmPick; mmPick=function(o){ const all=MMSC.slice(), ok=all.filter(q=>!q.need||S4NEED[q.need]()); if(ok.length===all.length) return _mp(o); MMSC.length=0; MMSC.push(...ok); try{ return _mp(o); } finally{ MMSC.length=0; MMSC.push(...all); } }; }
{ const _ms=mmScene; mmScene=function(sc){ const r=_ms.apply(this,arguments); if((sc.cam==='swan'||sc.cam==='water'||sc.cam==='door')&&MM.S&&MM.S.peri) MM.S.peri.ladder=0; return r; }; }
