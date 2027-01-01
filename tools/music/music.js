// ---------- music of its own for the towns, for nights aboard and for the tidal crossing (Beau, 2027-01-01: "Market day is great. Did you add that song to the score?", "I love lamp in the window", "i love the ribble link piece") ----------
// Market Day begins when Arthur or Figaro is on foot in a town; Lamp in the Window when Merrily is moored after dark with the player aboard; Crossing the
// Ribble on the tidal water between Tarleton and Savick Brook. Each comes back after every
// two of the other pieces while that lasts. They use the game's own music player, so the music switch, the drop under voices and the next piece following on all work as
// before. They never cut into Maiden Voyage or into each other.
const MUSP={town:'audio/market-day.mp3',night:'audio/lamp-in-the-window.mp3',tide:'audio/crossing-the-ribble.mp3'}, MUS={in:'',want:0,at:{},key:{},n:0,src:''};
function musNow(){ if(PG==='f'||!S||!document.body.classList.contains('playing')) return ''; // what is going on now, as piece|place: a town is wherever the town map shows
  if(S.foot){ const V=tmapNow(); return V?'town|'+(V.p.id||V.p.name):''; }
  if(ltTidal(S.x)) return 'tide|x';
  return S.moored&&sunlight()<=0?'night|'+Math.floor(S.T/1440-0.5):''; }
function musBusy(k){ if((typeof maidenOn==='function'&&maidenOn())||(typeof MEMPLAY!=='undefined'&&MEMPLAY)||SCENE) return true; if(k==='tide') return typeof lsnBusy==='function'&&!!lsnBusy(); return !!VX.ch||(typeof lsnQuiet==='function'&&!!lsnQuiet()); } // the crossing does not wait for the chapter told over it: it starts low under the voice
function musIs(){ const s=GM.a?GM.a.getAttribute('src')||'':''; for(const k in MUSP) if(s.endsWith(MUSP[k])) return k; return ''; }
function musClear(){ GM.q=GM.q.filter(q=>!Object.values(MUSP).includes(q)); }
function musPlay(k){ const a=GM.a, left=a&&a.duration?a.duration-a.currentTime:99; musClear(); GM.q.unshift(MUSP[k]); if(!a||a.paused||left<4||musIs()) return; // nothing sounding, nearly over, or another of these is playing: it simply comes next
  clearInterval(a._f); VX.duck.delete(a); GM.a=null; const v=a.volume; let n=25; a._f=setInterval(()=>{ n--; a.volume=Math.max(0,v*n/25); if(n<=0){ clearInterval(a._f); a.pause(); } },100); gmNext(); } // the old piece fades away under the new one
function musTick(){ if(!S||!GM.on){ MUS.in=''; return; } const now=performance.now(), t=musNow(), k=t.split('|')[0], is=musIs(), src=GM.a?GM.a.getAttribute('src')||'':'';
  if(src!==MUS.src){ MUS.src=src; if(is){ MUS.n=0; MUS.at[is]=now; if(k===is) MUS.key[is]=t; } else MUS.n++; }
  if(t!==MUS.in){ musClear(); MUS.in=t; MUS.want=t&&is!==k&&(t!==MUS.key[k]||now-MUS.at[k]>480000)?1:0; return; } // stepping on and off the boat in one town, or on one night, does not start it again
  if(!t) return;
  if(MUS.want){ if(!musBusy(k)){ MUS.want=0; musPlay(k); } return; }
  if(!is&&MUS.n>=2&&GM.q[0]!==MUSP[k]){ musClear(); GM.q.unshift(MUSP[k]); } }
setInterval(()=>{ try{ musTick(); }catch(e){} },1000);
