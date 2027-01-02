#!/usr/bin/env python3
# Beau's film of Figaro's upgrade at Tewitfield, the new Lancaster chapter, and no monocle before the film (2027-01-02).
# Run LAST, after mont_apply.py, on both pages; safe to run twice. Needs film.js and film_vo.json beside it.
# Canal page: art/figaro-upgrade.mp4. Both pages: audio/vox-c3.mp3 in place of vox-c2.mp3. audio/lass-chorus.mp3 is no longer used: it is cut out of fell-journey-1.mp3 in the page.
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8',newline='').read(); F=json.load(open(H+'/film_vo.json',encoding='utf-8')); J=lambda x:json.dumps(x,separators=(',',':'),ensure_ascii=False)
def rep(a,b,n=1):
    global s
    if b in s and (a not in s or a in b): return
    if s.count(a)!=n: sys.exit('FAIL %d of %d: %s'%(s.count(a),n,a[:90]))
    s=s.replace(a,b)
js='/*<FILM>*/\n'+open(H+'/film.js',encoding='utf-8').read().rstrip('\n')+'\n/*</FILM>*/\n'
if '/*<FILM>*/' in s: s=re.sub(r'/\*<FILM>\*/.*?/\*</FILM>\*/\n',lambda m:js,s,count=1,flags=re.S)
else: i=s.rindex('</script>'); s=s[:i]+js+s[i:]
# the film
rep("const TEW_FILM='';","const TEW_FILM='art/figaro-upgrade.mp4';")
s=re.sub(r"if\(TEW_FILM\)\{ const v=document\.createElement\('video'\);.*?gmFade\(0\.0\); \}catch\(e\)\{\} \}\n",lambda m:"if(TEW_FILM){ if(S.mon2&&!S._tewAgain) end(); else { S._tewAgain=0; tewPlay(el,bs,end); } }\n",s,count=1,flags=re.S)
if 'tewPlay(el,bs,end)' not in s: sys.exit('FAIL film slot')
rep("color:#e9dcc0\">Stay aboard for now</button></div>';","color:#e9dcc0\">Stay aboard for now</button></div>'+(TEW_FILM?'<div><button id=\"tewag\" style=\"'+bs+';background:none;border-color:transparent;color:#b9ab8c\">Watch the film again</button></div>':'');\n     { const ag=el.querySelector('#tewag'); if(ag) ag.onclick=()=>{ el.remove(); S._tewAgain=1; tewFilm(); }; }")
rep("if(tewAt()&&!S._tewFilm) setTimeout","if(tewAt()&&(!S._tewFilm||!S.mon2)) setTimeout") # a save that only saw the holding card gets the film
# the world waits, and nobody else speaks, while it plays
rep("&& !MEMPLAY && !escShown()){","&& !MEMPLAY && !tewOn() && !escShown()){")
rep("const tlkBusy=()=>!!(TLK.on||MEMPLAY||NJ||nbShown());","const tlkBusy=()=>!!(TLK.on||MEMPLAY||NJ||nbShown()||tewOn());")
# the monocle comes with the film; a save that had it from the old Lancaster chapter gives it back until then
rep("if(!S.monocle&&S.vch&&S.vch.seen&&S.vch.seen[6]&&!(typeof VX!=='undefined'&&VX.ch&&VX.ch.C&&VX.ch.C.n===6)){ S.monocle=1; log('Figaro adjusts his new monocle. He intends to wear it every day.','good'); }","if(S.monocle&&!S.mon2) S.monocle=0;")
for a,b in [('small brass gentleman with a monocle','small brass gentleman with a moustache'),('small robot with a monocle','small robot with a moustache'),('The one about the monocle is my favourite','The one about the moustache is my favourite'),('companion with a monocle and opinions','companion with a moustache and opinions'),('barely five feet tall and wears a monocle','barely five feet tall and wears a moustache'),('then on his monocle, and bows','then on top of his head, and bows'),('vanishes up to the monocle.','vanishes up to the moustache.'),('I say: just? I have a monocle.','I say: just? I have a moustache.'),('Figaro adjusts his monocle, which means','Figaro adjusts his moustache, which means')]: rep(a,b)
rep('barely five feet tall, with a monocle and opinions','barely five feet tall, with a moustache and opinions',2)
rep('Shall I polish the monocle?<br><b>Arthur</b> You shall polish nothing.','Shall I wax the moustache?<br><b>Arthur</b> You shall wax nothing.',2)
# the Lancaster chapter: Arthur orders the present in secret
i=s.index('const VOX_CH=')+13; C,e=json.JSONDecoder().raw_decode(s,i)
for c in C:
    if c['n']==6: c['title']='A Newspaper'; c['x']=F['x']
s=s[:i]+J(C)+s[e:]
# chapter voices: pack c3 is c2 without the old chapter, with the new lines
m=re.search(r'^const VOX_DUR=(\{.*?\});',s,re.M); V=json.loads(m.group(1)); [V.pop(k,None) for k in F['dead']]; V.update(F['vo'])
if any(v[1]=='c2' for v in V.values()): sys.exit('FAIL a line in vox-c2 is not in vox-c3: run the packer again')
s=s[:m.start(1)]+J(V)+s[m.end(1):]
m=re.search(r'^const VOX_PK=(\{.*?\});',s,re.M); P=json.loads(m.group(1)); P['c3']=F['len']; s=s[:m.start(1)]+J(P)+s[m.end(1):]
rep("voxPack('c2')","voxPack('c3')")
# the prologue's chorus is the tail of a song the page already has: the same bytes, without a second copy (3 MiB)
rep("LCHO=new Audio('audio/lass-chorus.mp3'); LCHO.preload='auto'; LCHO.volume=0; try{ LCHO.load(); }catch(e){} } }","const c=LCHO=new Audio(); c.preload='auto'; c.volume=0; fetch('audio/fell-journey-1.mp3').then(r=>r.ok?r.arrayBuffer():null).then(b=>{ if(!b) return; c.src=URL.createObjectURL(new Blob([b.slice(1048878+Math.max(0,b.byteLength-4193603))],{type:'audio/mpeg'})); if(LJOUR===c&&!lmMute) c.play().catch(()=>{}); }).catch(()=>{}); } }")
open(fn,'w',encoding='utf-8',newline='').write(s); print('film ok',len(s))
