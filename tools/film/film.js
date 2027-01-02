// ---------- Beau's film of Figaro's upgrade, at the Tewitfield mooring (Beau, 2027-01-02: "put this video transition at the end of tewitfield before level 3 in the fells") ----------
// It plays once after tying up at Tewitfield, with its own voices and song. Then come the quay and the way to the fells. Figaro has his monocle from the end of the film on, not before.
const TWF={v:null,mus:0};
const tewOn=()=>!!document.getElementById('tewf');
function tewPre(){ if(TWF.v||!TEW_FILM) return TWF.v; const v=TWF.v=document.createElement('video'); v.preload='auto'; v.playsInline=true; v.src=TEW_FILM; try{ v.load(); }catch(e){} return v; } // fetched on the last stretch, so it starts at once
setInterval(()=>{ try{ if(PG!=='f'&&S&&LT&&typeof END1!=='undefined'&&S.x>END1-900&&!S.mon2) tewPre(); }catch(e){} },3000);
function tewGot(){ if(!S.mon2){ S.mon2=1; S.monocle=1; log('Figaro adjusts his new monocle. He intends to wear it every day.','good'); try{ diary('Tewitfield. Figaro has new arms, new legs and a monocle.'); }catch(e){} try{ save(); }catch(e){} } }
function tewPlay(el,bs,end){ let over=0; const keys=e=>{ if(!tewOn()) return fin(); e.stopImmediatePropagation(); if(e.key==='Escape'){ e.preventDefault(); fin(); } else if(e.key===' '){ e.preventDefault(); if(v.paused) v.play().catch(()=>{}); else v.pause(); } };
  const v=tewPre(), fin=()=>{ if(over) return; over=1; window.removeEventListener('keydown',keys,true); try{ v.pause(); }catch(e){} v.onended=v.onerror=null; v.remove(); TWF.v=null; tewGot(); if(TWF.mus){ TWF.mus=0; gmStart(); } end(); };
  try{ if(VX.ch) vchEnd(true); voxStop(); }catch(e){} if(GM.on){ TWF.mus=1; gmStop(); }
  v.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#000'; v.onended=fin; v.onerror=fin; el.appendChild(v); window.addEventListener('keydown',keys,true);
  const sk=document.createElement('button'); sk.id='tewsk'; sk.textContent='Skip'; sk.style.cssText=bs+';position:absolute;right:18px;bottom:18px;opacity:.55'; sk.onclick=fin; el.appendChild(sk);
  if(v.error) return fin(); try{ v.currentTime=0; }catch(e){} v.volume=1;
  const p=v.play(); if(p) p.catch(()=>{ if(over||v.error||el.querySelector('#tewpl')) return; const b=document.createElement('button'); b.id='tewpl'; b.textContent='Play the film'; b.style.cssText=bs+';position:relative;font-size:19px;padding:13px 26px'; b.onclick=()=>{ b.remove(); v.play().catch(fin); }; el.appendChild(b); }); } // a browser that wants a click before sound gets a button
