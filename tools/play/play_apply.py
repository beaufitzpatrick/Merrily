#!/usr/bin/env python3
# Small fixes Beau finds while playing (from 2026-12-24).
# Apply LAST, after way_apply.py, on both stamped pages. Safe to run again: a fix already in the page is skipped.
# usage: python3 play_apply.py index.html
import sys,re
fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
def rep(a,b,done=None):
    global s
    if s.count(done or b)==1: return
    c=s.count(a)
    if c!=1: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
MUS="h+=btn('Music '+(gmWanted()?'on':'off'),'gmus');"
# music on and off sits on The boat page of the Actions panel, cruising and moored (it was on View and sound, and only while cruising)
rep("'clk'); h+='<!--pg:Settings-->'; h+=btn(`<kbd>U</kbd>Sound ${SND.on?'on':'off'}`,'snd'); "+MUS,
    "'clk'); "+MUS+" h+='<!--pg:Settings-->'; h+=btn(`<kbd>U</kbd>Sound ${SND.on?'on':'off'}`,'snd');", "'clk'); "+MUS)
rep("  h+=btn('Forage (1h)','forage');\n","  h+=btn('Forage (1h)','forage');\n  "+MUS+"\n")
# the letter from the Trust finds them at Lancaster, not before (Beau, 2026-12-24: "That ups the stakes but lets you enjoy the start")
# It used to come at once on a summer, autumn or winter start: the season skipped the calendar on, but not the 14 day mooring count.
rep("S.T+=k*SEASON_LEN*1440; S.lastLicence=day(); }","S.T+=k*SEASON_LEN*1440; S.lastLicence=day(); S.cc.since=S.T; }")
rep("  else { const days=(S.T-S.cc.since)/1440;","  else if(trustKnows()){ const days=(S.T-S.cc.since)/1440;")
JS=r"""//<TRUST>
function trustKnows(){ if(S.trust) return true; if(typeof LT==='undefined'||!LT) return false; const p=PLACES.find(q=>q.id==='lan'); return !!p&&S.x>p.x+260; }
const TRUSTQ={t:0};
{ const _zz=zzTick; zzTick=function(){ _zz(); try{ trustTick(); }catch(e){} }; }
function trustTick(){ if(!S||S.trust||typeof LT==='undefined'||!LT||S.zz) return; const p=placeNear(S.x,260); if(!p||p.id!=='lan') return;
  const now=performance.now(); if((typeof DUO!=='undefined'&&(DUO.q.length||DUO.cur))||SCENE||(typeof LSN!=='undefined'&&LSN.on)){ TRUSTQ.t=now; return; } // wait for a quiet moment
  if(!TRUSTQ.t) TRUSTQ.t=now; if(now-TRUSTQ.t<4000) return;
  S.trust=day(); S.cc={x:S.x,since:S.T,warned:0,lastFine:0};
  lifeSt().letters.unshift('Day '+day()+': reminder letter from the Canal & River Trust. Your boat is recorded as having no home mooring, and has now been seen at Lancaster. Please remember that you may stay up to 14 days in any one place, or less where signs say so, and must then continue your journey.');
  log('A letter from the Canal & River Trust has caught up with Merrily at Lancaster. It is in your document cabinet.','warn'); toast('Letter from the Canal & River Trust');
  if(!SKIPDUO()&&duoLevel()){ const e=(DUO_LINES.letter||[]).find(q=>/They found us/.test(q.x[0][1])); if(e) for(const [w,t] of e.x) DUO.q.push({w,t}); }
  try{ save(); }catch(e){} }
//</TRUST>"""
if '//<TRUST>' in s: s=re.sub(r'//<TRUST>.*?//</TRUST>',lambda m:JS,s,count=1,flags=re.S)
else: rep('//</WAY>','//</WAY>\n'+JS)
# the licence renewal email from the Trust waits for Lancaster too, and comes a few days after the letter
rep("const D=L.doc[k]; if(D.exp==null) continue; const left=D.exp-d; const key=","const D=L.doc[k]; if(D.exp==null) continue; if(k==='lic'&&!trustKnows()){ D.exp=Math.max(D.exp,d+34); continue; } const left=D.exp-d; const key=")
# the papers are dated from the day the journey starts, so a summer, autumn or winter start does not begin with them expired
rep("note:'Kept with the boat'}}; }\n  return S.life; }","note:'Kept with the boat'}}; for(const k in L.doc) if(L.doc[k].exp!=null) L.doc[k].exp+=day()-1; }\n  return S.life; }")
# nature sounds have their own switch beside the music (Beau, 2026-12-24): birds, sheep, water, wind, leaves and rain. The engine, locks, stove and church bells stay with Sound.
NAT=" h+=btn('Nature sounds '+(SND.on&&natOn()?'on':'off'),'nats');"
if NAT not in s:
    if s.count(MUS)!=2: sys.exit('music buttons %d'%s.count(MUS))
    rep("'clk'); "+MUS,"'clk'); "+MUS+NAT)
    rep("  "+MUS+"\n","  "+MUS+"\n "+NAT+"\n")
rep("else if(a==='gmus'){","else if(a==='nats'){ natToggle(); lastPanel=''; } else if(a==='gmus'){")
rep("function sndToggle(){","""function natOn(){ return SND.nat!==0; }
function natToggle(){ const on=!(SND.on&&natOn()); SND.nat=on?1:0; try{ localStorage.setItem('merrily-nature',on?'1':'0'); }catch(e){} if(on&&!SND.on) sndToggle(); log(on?'Nature sounds on.':'Nature sounds off.'); }
function sndToggle(){""","function natToggle(){")
rep("const SND={on:localStorage.getItem('slowwater-sound')!=='0',","const SND={on:localStorage.getItem('slowwater-sound')!=='0',nat:localStorage.getItem('merrily-nature')==='0'?0:1,")
rep("set=(L,v)=>L.g.gain.setTargetAtTime(Math.max(0,v),now,0.25);","set=(L,v)=>L.g.gain.setTargetAtTime(natOn()||L===SND.wash||L===SND.lock?Math.max(0,v):0,now,0.25);")
rep("if(SND.t.lap<=0&&!iced){","if(SND.t.lap<=0&&!iced&&natOn()){")
rep("if(SND.t.bird<=0){","if(SND.t.bird<=0&&natOn()){")
rep("if(SND.t.baa<=0){","if(SND.t.baa<=0&&natOn()){")
rep("if(skein){ const d=Math.abs(skein.x-S.x); if(d<170){ SND.t.wing","if(skein&&natOn()){ const d=Math.abs(skein.x-S.x); if(d<170){ SND.t.wing")
rep("function sndTsip(b){ if(!SND.ctx||!SND.on)","function sndTsip(b){ if(!SND.ctx||!SND.on||!natOn())")
if 'function sndHeron(' in s: # only in pages that have the wildlife patch
  rep("function sndHeron(h){ if(!SND.ctx||!SND.on)","function sndHeron(h){ if(!SND.ctx||!SND.on||!natOn())")
  rep("spotWild('kingfisher'); if(SND.ctx&&SND.on){","spotWild('kingfisher'); if(SND.ctx&&SND.on&&natOn()){")
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
