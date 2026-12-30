// ---------- the third set: when they belong and where they are seen from (2026-12-30) ----------
MMSC.push(
 {id:'nap',draw:'nap',tone:'peace',parts:'a',wx:['clear','cloudy'],cam:'near',dur:220,seasons:[0,1,2]},
 {id:'heron',draw:'heron',tone:'nature',parts:'dmag',wx:['clear','cloudy'],cam:'heron',dur:220},
 {id:'winter',draw:'winter',tone:'humour',parts:'dm',wx:['clear','cloudy'],cam:'rail',dur:180,seasons:[3]},
 {id:'snow',draw:'snow',tone:'nature',parts:'dmag',wx:['snow'],cam:'rail',dur:190,seasons:[3]},
 {id:'butterfly',draw:'butterfly',tone:'humour',parts:'ma',wx:['clear'],cam:'near2',dur:200,seasons:[0,1]},
 {id:'ducklings',draw:'ducklings',tone:'humour',parts:'mag',wx:['clear','cloudy'],cam:'ducks',dur:205,seasons:[0]},
 {id:'thunder',draw:'thunder',tone:'friend',parts:'agsn',wx:['rain'],cam:'cabin',dur:195,inside:1,seasons:[1,2]},
 {id:'breakfast',draw:'breakfast',tone:'humour',parts:'dm',wx:['clear','cloudy'],cam:'board',dur:190,seasons:[0,1,2]});
Object.assign(MMCAM,{
 heron:{a:[0.9,-2.3,3.45,-4.6,3.4,1.6,20],b:[-0.2,-1.9,3.35,-4.3,3.0,1.95,18],t:60},
 near:{a:[-9.6,3.9,2.5,-2.5,-0.1,2.25,18],b:[-6.3,2.45,2.85,-2.75,-0.42,2.42,17],t:50},
 board:{a:[-9.0,3.7,3.3,-2.6,0.0,2.3,17],b:[-5.7,2.1,3.55,-2.9,-0.12,2.36,16],t:46},
 near2:{a:[-8.4,3.6,2.6,-2.6,0.15,2.45,16],b:[-5.2,1.75,2.95,-2.80,-0.12,2.60,14.5],t:44},
 ducks:{a:[-9.0,5.4,2.6,-3.8,0.9,0.9,19],b:[-7.4,4.4,2.7,-3.9,0.80,0.9,19],t:50}});
{ const _ms=mmScene; mmScene=function(sc){ const r=_ms.apply(this,arguments); if(sc.cam==='ducks'&&MM.S&&MM.S.peri) MM.S.peri.ladder=0; return r; }; }
