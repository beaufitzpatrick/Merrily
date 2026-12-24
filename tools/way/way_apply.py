#!/usr/bin/env python3
# The main page starts at Skipton; Figaro points out the way to the Lancaster Canal (Beau, 2026-12-24).
# Apply LAST, after craft_apply.py, on both stamped pages. Safe to run again: it replaces its own block.
# usage: python3 way_apply.py index.html   (needs way.js, way_lines.json, way_vo.json beside it; canal page needs audio/way.mp3)
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
L=json.load(open(H+'/way_lines.json')); V=json.load(open(H+'/way_vo.json'))
js=open(H+'/way.js',encoding='utf-8').read().strip()
js=js.replace('/*WAY_LINES*/',','.join(k+':'+json.dumps([w,t]) for k,w,t in [x[:3] for x in L])).replace('/*WAY_VO*/',json.dumps(V)[1:-1]).replace('/*WAY_LEN*/0',str(max(o+n for _,o,n in V.values())))
def rep(a,b):
    global s
    c=s.count(a)
    if c!=1: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
if '//<WAY>' in s:
    s=re.sub(r'//<WAY>.*?//</WAY>',lambda m:js,s,count=1,flags=re.S)
else:
    rep('//</CRAFT>','//</CRAFT>\n'+js)
    # a first visit opens at Skipton on the joined-up canal (someone with an old Saltaire autosave and no stored map keeps it)
    rep("w=window.name.slice(3,5); return w===","w=window.name.slice(3,5); if(!w&&PG!=='f'){ let old=null; try{ old=localStorage.getItem('slowwater-sb-v1'); if(!old){ localStorage.setItem('slowwater-world','ll'); localStorage.setItem('slowwater-llstart','ski'); localStorage.setItem('merrily-cruise','1'); localStorage.setItem('merrily-home','1'); } }catch(e){} if(!old) w='ll'; } return w===")
    rep("getItem('merrily-cruise')==='1'; }catch(e){ return false; } })();","getItem('merrily-cruise')==='1'; }catch(e){ return false; } })(), HOMEF=CRUISE&&(()=>{ try{ return localStorage.getItem('merrily-home')==='1'; }catch(e){ return false; } })();")
    rep("getItem('slowwater-llstart')||''; }catch(e){ return ''; } })(), START=","getItem('slowwater-llstart')||''; }catch(e){ return PG==='f'?'':'ski'; } })(), START=")
    rep("(PLACES.find(p=>p.id===LLSTART)||PLACES[0]);","(PLACES.find(p=>p.id===LLSTART)||PLACES[0]), HOMEJ=HOMEF&&WORLD==='ll'&&START.id==='ski';")
    rep("x: START.x, dir:SB?-1:1,","x: START.x, dir:SB||HOMEJ?-1:1,")
    # the main page
    rep("""`<button class="pri" data-l="cont">Continue</button>`:'')+`<button class="${has?'':'pri'}" data-l="new">${has?'New journey (replaces the autosave)':'Begin the journey'}</button>""",
        """`<button class="pri" data-l="cont">Continue${PG==='f'?'':'<i style="display:block;font-size:11px;opacity:.7;font-style:normal">'+mapNow().name+'</i>'}</button>`:'')+(PG==='f'?`<button class="${has?'':'pri'}" data-l="new">${has?'New journey (replaces the autosave)':'Begin the journey'}</button>`:`<button class="${has?'':'pri'}" data-l="home">${has||wayHas()?'New journey from Skipton':'Begin the journey'}<i style="display:block;font-size:11px;opacity:.7;font-style:normal">${wayHas()?'Replaces the autosave of your joined-up journey':'Starting at Skipton'}</i></button>`)+`""")
    rep("""Choose a map${'<i style="display:block;font-size:11px;opacity:.7;font-style:normal">Now: '+mapNow().name+'</i>'}""","""Choose a map${'<i style="display:block;font-size:11px;opacity:.7;font-style:normal">'+(PG==='f'?'Now: '+mapNow().name:'Start somewhere else')+'</i>'}""")
    a=s.index('<h4>Route</h4><button class="sm ${SB&&!SK'); b=s.index('<h4>Boat</h4>',a); s=s[:a]+'<h4>Where to begin</h4><button class="sm" data-l="pg" data-g="maps">Choose a map</button>\n    '+s[b:]
    rep("name:'Skipton (whole canal)',m:97.85,tag:'Whole canal',d:'The gateway to the Dales, joined up with the rest of the canal in both directions.'","name:'Skipton, where the story starts',m:97.85,tag:'The journey',d:'The main journey. West towards Liverpool for the Lancaster Canal and the Lakes, or east to Leeds if you fancy it. The whole canal is joined up in both directions.'")
    # the journey itself: Skipton stays the compressed-map town he starts in, not the real-scale section
    rep("for(const r of CRZ.real){ if(m>r.a&&m<r.b)","for(const r of CRZ.real){ if(r.w==='sk'&&S.cruise.home) continue; if(m>r.a&&m<r.b)")
    rep("S.cruise={w:WORLD,locks:{},began:day(),branch:null,out:1}; }\n    _sg(fresh);","S.cruise={w:WORLD,locks:{},began:day(),branch:null,out:1}; if(HOMEJ) S.cruise.home=1; }\n    _sg(fresh);")
    rep("if(fresh&&crzOn()){ log('The Grand Cruise:","if(fresh&&crzOn()&&!S.cruise.home){ log('The Grand Cruise:")
    rep("for(const r of CRZ.real) g+=","for(const r of CRZ.real) if(!(r.w==='sk'&&HOMEF)) g+=")
    rep("out?'Cruising on':'The Grand Cruise'","out||HOMEF?'Cruising on':'The Grand Cruise'")
    rep("<div><b>Grand Cruise</b> · ","<div><b>${S.cruise.home?'The journey':'Grand Cruise'}</b> · ")
    rep("'. You are moored at '+START.name+', facing east. '+(START.id==='lee'?","'. You are moored at '+START.name+(HOMEJ?', facing west. The canal is open in both directions. ':', facing east. ')+(HOMEJ?'':START.id==='lee'?")
    rep("' at Eldonian Village, Liverpool. Here we go.'","' at '+START.name+'. Here we go.'")
# the song stays a little louder under the voices while they set off
if 'window.voxCap||0.16;' not in s: rep('const cap=0.16;','const cap=window.voxCap||0.16;')
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
