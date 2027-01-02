# New music (2027-01-01). Run LAST, after talk_apply.py, on both pages; safe to run twice, and a changed music.js replaces the old one.
# On the fells page it also puts Figaro, What a Unit (audio/l3/figaro-what-a-unit.mp3) over the last scene.
# Needs audio/market-day.mp3, audio/lamp-in-the-window.mp3, audio/crossing-the-ribble.mp3, audio/the-snug.mp3 and audio/rain-on-the-roof.mp3 on the page.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p,encoding='utf-8',newline='').read()
js='/*<MUS>*/\n'+open(os.path.join(D,'music.js'),encoding='utf-8').read()+'/*</MUS>*/\n'
if '/*<MUS>*/' in s: s=re.sub(r'/\*<MUS>\*/.*?/\*</MUS>\*/\n',lambda m:js,s,count=1,flags=re.S)
else:
    m=re.search(r'^function gmToggle\(\).*\n',s,re.M); assert m,'FAIL gmToggle'
    s=s[:m.end()]+js+s[m.end():]
a="n:'Along the Cut',w:'On the canal'}"
for f,n,w in [('market-day','Market Day','Walking round the towns'),('lamp-in-the-window','Lamp in the Window','Moored up at night'),('crossing-the-ribble','Crossing the Ribble','The tidal crossing to Savick Brook'),('the-snug','The Snug','Inside the pubs'),('rain-on-the-roof','Rain on the Roof','Rain, snow and winter')]:
    row=",{f:'%s.mp3',n:'%s',w:'%s'}"%(f,n,w)
    if row not in s: assert s.count(a)==1,'FAIL soundtrack'; s=s.replace(a,a+row)
    a=row
# Beau, 2027-01-02: "At the end of the game as he's answering the call of the widdower in patterdale, play this song out", "the whole song should play".
# It begins when the woman's last line is over, so it never sounds under a voice, and plays through the fade and the last card, in the place of a second Goodbye Merrily.
def once(a,b,mark):
    global s
    if mark in s: return
    assert s.count(a)==1,'FAIL '+mark; s=s.replace(a,b)
once("bye:'goodbye-merrily'};","bye:'goodbye-merrily',unit:'figaro-what-a-unit'};","unit:'figaro-what-a-unit'")
once("'goodbye-merrily':'Goodbye Merrily'};","'goodbye-merrily':'Goodbye Merrily','figaro-what-a-unit':'Figaro, What a Unit'};","'figaro-what-a-unit':'Figaro")
once("if(L3.smileNext&&!L3.alone&&!(L3.lk&&L3.lk.on)){ L3.smileNext=0; l3Music('smile'); } else l3Music(); },400);","if(L3.cou&&L3.cou.step===3) return; if(L3.smileNext&&!L3.alone&&!(L3.lk&&L3.lk.on)){ L3.smileNext=0; l3Music('smile'); } else l3Music(); if(L3.cou&&!L3.cou.song) L3.mus.volume=0.18; },400);","if(L3.cou&&L3.cou.step===3) return;")
once("const a=L3.mus; if(L3.nomus){ a.pause(); return; }\n","const a=L3.mus; if(L3.nomus){ a.pause(); return; }\n  if(L3.cou&&(L3.cou.song||L3.ended)){ if(L3.musK===L3SP.unit){ if(a.paused&&!a.ended) a.play().catch(()=>{}); return; } mode='unit'; } // the last song of the game is never changed for another\n","mode='unit'; }")
once("a.volume=0.5; a.loop=false;","a.volume=k===L3SP.unit?0.65:0.5; a.loop=false;","k===L3SP.unit?0.65")
once("L3.cou={t:0,step:-1}; L3.actT=-9;","L3.cou={t:0,step:-1}; L3.actT=-9; if(!L3.nomus){ L3.unitPre=new Audio('audio/l3/'+L3SP.unit+'.mp3'); L3.unitPre.preload='auto'; }","L3.unitPre")
once("else if(K.step===3){ if(L3.mus&&!L3.nomus) L3.mus.volume=","else if(K.step===3){ if(K.fin!=null&&!K.song&&(!L3.vox||L3.vox.paused||L3.vox.ended)){ K.song=1; l3Music('unit'); } if(L3.mus&&!L3.nomus&&!K.song) L3.mus.volume=","K.song=1;")
once("L3.ended=true; l3Music('bye');","L3.ended=true; l3Music(L3.cou?'unit':'bye'); if(L3.cou) try{ localStorage.setItem('merrily-unit','1'); }catch(e){}","L3.cou?'unit'")
once("w:'The Fells: leaving the ashes, and the ending'}];","w:'The Fells: leaving the ashes'},{f:'l3/figaro-what-a-unit.mp3',n:'Figaro, What a Unit',w:'The Fells: the end of the journey'}];","l3/figaro-what-a-unit.mp3")
once("function stHeld(t){ if","function stHeld(t){ if(/figaro-what-a-unit/.test(t.f)){ try{ return localStorage.getItem('merrily-unit')!=='1'; }catch(e){ return false; } } if","/figaro-what-a-unit/.test")
once("'Plays here once you have reached the tarn'","(/unit/.test(t.f)?'Plays here once you have finished the journey':'Plays here once you have reached the tarn')","finished the journey':")
open(p,'w',encoding='utf-8',newline='').write(s); print('music ok',len(s))
