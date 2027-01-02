// ---------- eight more moments: when they belong and where they are seen from (2026-12-30) ----------
MMSC.push(
 {id:'carrot',draw:'carrot',tone:'humour',parts:'mag',wx:['clear','cloudy'],cam:'bed',dur:210},
 {id:'breeze',draw:'breeze',tone:'humour',parts:'mag',wx:['clear','cloudy'],cam:'seat',dur:150,seasons:[2]},
 {id:'robin',draw:'robin',tone:'nature',parts:'dmag',wx:['clear','cloudy','snow'],cam:'rail',dur:190},
 {id:'mist',draw:'mist',tone:'nature',parts:'dm',wx:['fog'],cam:'mist',dur:220},
 {id:'stars',draw:'stars',tone:'nature',parts:'n',wx:['clear'],cam:'stars',dur:240},
 {id:'shoulder',draw:'shoulder',tone:'friend',parts:'mags',wx:['clear','cloudy'],cam:'seat',dur:200},
 {id:'map',draw:'map',tone:'humour',parts:'ma',wx:['clear','cloudy'],cam:'seat',dur:230},
 {id:'stove',draw:'stove',tone:'friend',parts:'dgsn',wx:['clear','cloudy','rain','fog','snow'],cam:'hearth',dur:190,inside:1});
Object.assign(MMCAM,{
 bed:{a:[1.4,5.0,3.6,-2.4,0.0,2.45,17],b:[-0.5,3.4,3.1,-2.68,-0.05,2.40,14.5],t:44},
 rail:{a:[-9.6,3.2,2.3,-3.8,0.1,1.65,16],b:[-6.3,1.75,2.05,-3.70,0.10,1.58,15],t:46},
 mist:{a:[3.4,4.4,3.0,-5.0,0.6,1.9,21],b:[1.7,3.7,2.95,-4.7,0.65,2.0,18.5],t:60},
 stars:{a:[0.9,2.2,2.55,-2.8,0.0,2.95,23],b:[-0.35,1.45,2.5,-2.8,0.0,2.92,22],t:70},
 hearth:{a:[-1.25,0.27,1.30,0.02,-0.36,0.42,32],b:[-1.13,0.25,1.24,0.02,-0.34,0.42,31],t:60}});
// a moment that belongs to one season is left out of the draw in the others
{ const _mp=mmPick; mmPick=function(o){ let s=2; try{ const sv=MM.S||loadSave(); s=sv?seasonOf(sv.T):mmLS('merrily-season')==null?2:seasPick(); }catch(e){} const all=MMSC.slice(), ok=all.filter(q=>!q.seasons||q.seasons.includes(s)); if(ok.length===all.length) return _mp(o); MMSC.length=0; MMSC.push(...ok); try{ return _mp(o); } finally{ MMSC.length=0; MMSC.push(...all); } }; }

// the boarding ladder is put away when the stern is what we are looking at
{ const _ms=mmScene; mmScene=function(sc){ const r=_ms.apply(this,arguments); if(sc.cam==='rail'&&MM.S&&MM.S.peri) MM.S.peri.ladder=0; return r; }; }
