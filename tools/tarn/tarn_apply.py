#!/usr/bin/env python3
# Which tarn it is stays a mystery until the song names it (Beau, 2026-12-24): "you can have it on the map but it
# shouldnt be stated until the song mentions it when he is leaving the ashes."
# "Goodbye Merrily" sings the name about 9 seconds in, so it now begins as Arthur tips out the ashes.
# Apply LAST, after play_apply.py, on both stamped pages. Safe to run again: a change already in the page is skipped.
# usage: python3 tarn_apply.py index.html   (needs tarn_vo.json beside it; fells page needs the l3/vox files it names)
import sys,os,json
H=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(b)==n and s.count(a)==(n*b.count(a)): return
    c=s.count(a)
    if c!=n: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
# --- spoken lines
rep("over Grisedale Hause to Grisedale Tarn, and down to Patterdale.']","over the fells to a tarn whose name Arthur keeps to himself, and down to Patterdale.']")
rep("Up to Grisedale Tarn, that\\'s the plan.","Up to her tarn, that\\'s the plan.")
rep("'Grisedale Hause, 591 metres. Below, Grisedale Tarn, held","'The top of the pass, 591 metres. Below, a tarn, held")
rep("[['N','Grisedale Tarn, 538 metres.","[['N','The water\\'s edge, 538 metres.")
V=json.load(open(H+'/tarn_vo.json')); new=','.join('"%s":%s'%kv for kv in V.items())
if new not in s: rep("const L3VOX=/*VOX*/{","const L3VOX=/*VOX*/{"+new+",")
# --- written text
rep("Level 3 · Rydal to Grisedale Tarn, and down to Patterdale","Level 3 · Rydal, over the fells, and down to Patterdale")
rep("up Tongue Gill to Grisedale Hause and Grisedale Tarn, then down Grisedale to Patterdale.","up Tongue Gill to the tarn Merrily loved best, then down the valley to Patterdale.")
rep("'Grisedale Tarn. Press <b>E</b>","'Merrily\\'s tarn. Press <b>E</b>")
rep("L3.finNear?'Grisedale Tarn':","L3.finNear?'Merrily\\'s tarn':")
rep("'Carry Arthur to Grisedale Tarn'","'Carry Arthur to Merrily\\'s tarn'")
rep('<div class="cj">${L3_STONE_J}</div>','<div class="cj">${L3.done?L3_STONE_J:L3_STONE_J.replace(\'near Grisedale Tarn\',\'near this tarn\')}</div>')
rep("function l3NearName(){ let b=null,bd=1e9; for(const p of L3.pois){ ","function l3NearName(){ let b=null,bd=1e9; for(const p of L3.pois){ if(!L3.done&&/^Gris/.test(p.n)) continue; ")
# --- soundtrack page
rep("w:'The Fells: Grisedale Hause'","w:'The Fells: the top of the pass'",2)
rep("w:'The Fells: Grisedale Tarn'","w:'The Fells: high ground'")
rep("w:'The Fells: Grisedale'","w:'The Fells: on the way down'",3)
rep("n:'Goodbye Merrily',w:'The Fells: the ending'","n:'Goodbye Merrily',w:'The Fells: leaving the ashes, and the ending'")
rep("const ST={a:null,i:-1};","const ST={a:null,i:-1};\n// Goodbye Merrily sings the tarn's name: it can be played here once it has been heard at the water\nfunction stHeld(t){ if(!/goodbye-merrily/.test(t.f)) return false; try{ return localStorage.getItem('merrily-tarn')!=='1'; }catch(e){ return false; } }")
rep("function stPlay(i){ if(!ST.a)","function stPlay(i){ if(stHeld(ST_TRACKS[i])){ if(ST.a&&ST.a.ended) stStop(true); return; } if(!ST.a)")
rep("""data-l="st" data-g="${i}"><span""","""data-l="st" data-g="${i}"${stHeld(t)?' disabled style="opacity:.55;cursor:default"':''}><span""")
rep("<b>${t.n}</b><em>${t.w}</em>","<b>${t.n}</b><em>${stHeld(t)?'Plays here once you have reached the tarn':t.w}</em>")
# --- the song at the water
rep("if(!L3.ended&&L3.on) setTimeout(()=>l3Music(),400);","if(!L3.ended&&L3.on) setTimeout(()=>{ if(L3.smileNext&&!L3.alone&&!(L3.lk&&L3.lk.on)){ L3.smileNext=0; l3Music('smile'); } else l3Music(); },400);")
rep("function l3FinaleStep(dt){","""// the song: the name is sung at about 9 s, the first verse ends by 29 s, the second runs from 55 to 88 s
const L3_SUNG=11, L3_V1=31, L3_V2=[53,89];
function l3SongAt(){ const a=L3.mus; return a&&!L3.nomus&&!a.paused&&!a.ended&&L3.musK===L3SP.bye?a.currentTime:null; }   // null: the song is not playing
function l3Farewell(){ if(l3SongAt()==null) l3Music('bye'); L3.smileNext=1; try{ localStorage.setItem('merrily-tarn','1'); }catch(e){} }
// after the water: the card and the narrator wait for the name to be sung, and keep off the verses
function l3AfterAshes(){ if(!L3.aft) return; if(L3.alone||L3.ended||(L3.lk&&L3.lk.on)){ L3.aft=null; return; } const F=L3.aft, c=l3SongAt(), w=performance.now()-F.t0;
  if(F.card&&(c==null?w>2500:c>L3_SUNG||w>20000)){ F.card=0; l3Card('Merrily','At rest in Grisedale Tarn.',5); F.t1=performance.now(); }
  if(!F.card&&(c==null||(c>L3_V1&&c<L3_V2[0]-6)||c>L3_V2[1])&&performance.now()-(F.t1||0)>5500){ L3.aft=null; l3Say([['N','Down Grisedale to Patterdale. Take your time.']]); } }
function l3FinaleStep(dt){""")
rep("l3Say(L3_FIN.slice(3,5),()=>{ F.step=3; F.t=0; });","l3Say(L3_FIN.slice(3,5),()=>{ F.step=3; F.t=0; l3Farewell(); });")
rep("if(F.t>1.0&&F.t<7){ const n=Math.floor(F.t*40)-Math.floor((F.t-dt)*40);","if(F.t>1.0&&F.t<16){ const n=Math.floor(F.t*20)-Math.floor((F.t-dt)*20);")
rep("if(F.t>1.6&&!F.said3){ F.said3=1; L3.ring=[F.wx+Math.sin(F.an)*1.5,F.wz+Math.cos(F.an)*1.5,0,1]; l3Say(","if(F.t>1.6&&!F.rg){ F.rg=1; L3.ring=[F.wx+Math.sin(F.an)*1.5,F.wz+Math.cos(F.an)*1.5,0,1]; } const sa=l3SongAt(); if(!F.said3&&(sa==null?F.t>4:(sa>L3_V1||F.t>50))){ F.said3=1; l3Say(")
rep("l3Card('Merrily','At rest in Grisedale Tarn.',7); l3Music('smile'); }","l3Card('Merrily','At rest in Grisedale Tarn.',7); }")
rep("L3.fin=null; L3.done=true; l3Say([['N','Down Grisedale to Patterdale. Take your time.']]); } }","L3.fin=null; L3.done=true; L3.aft={card:0,t0:performance.now()}; } }")
rep("L3.camS=null; l3Card('Merrily','At rest in Grisedale Tarn.',5); l3Say([['N','Down Grisedale to Patterdale. Take your time.']]); }); return; }","L3.camS=null; l3Farewell(); L3.aft={card:1,t0:performance.now()}; }); return; }")
rep("function l3Beats(){ const ch=L3.best;","function l3Beats(){ l3AfterAshes(); const ch=L3.best;")
rep("L3.lk=null; L3.alone=false; L3.letter=null;","L3.lk=null; L3.aft=null; L3.smileNext=0; L3.alone=false; L3.letter=null;")
rep("""the ashes "Merrily's smile", the ending "Goodbye Merrily".""","""the ashes "Goodbye Merrily" (which names the tarn) and then "Merrily's smile", the ending "Goodbye Merrily" again.""")
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
