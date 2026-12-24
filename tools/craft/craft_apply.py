#!/usr/bin/env python3
# Boatcraft: the lessons Figaro has taught start to matter (Beau, 2026-12-24).
# Apply LAST, after remember, people, wild, fix1218, lessons, towns1221 and jobs, on both stamped pages. Safe to run again: it replaces its own block.
# usage: python3 craft_apply.py path/to/index.html   (needs craft.js beside it)
import sys, os, re
here=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
js=open(os.path.join(here,'craft.js'),encoding='utf-8').read().strip()
def rep(a,b):
    global s
    c=s.count(a)
    if c!=1: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
if '//<CRAFT>' in s:
    s=re.sub(r'//<CRAFT>.*?//</CRAFT>',lambda m:js,s,count=1,flags=re.S)
else:
    rep('//</LESSONS>','//</LESSONS>\n'+js)
    rep('if(onCill && s.c < k.hi-0.25){ s.pLo=0;','if(onCill && s.c < k.hi-0.25 && crfCill(i,dt,r)){} else if(onCill && s.c < k.hi-0.25){ s.pLo=0;')
    rep('function periGL(sc,lat,wl,o){ const D=o.dir||1, F=frame3(sc,lat,wl,o.yaw||0,D),','function periGL(sc,lat,wl,o){ const D=o.dir||1, F=crfTilt(frame3(sc,lat,wl,o.yaw||0,D),o),')
    rep("</div><ul>${L.learn.map(","</div>${crfBook(L.n)}<ul>${L.learn.map(")
    rep("  for(const L of got){ const r=st.seen[L.n]||{};","  h+=crfBookTop();\n  for(const L of got){ const r=st.seen[L.n]||{};")
# Beau 2026-12-24: the Boat Book is now called "Summat Figaro Learn'd Me" (curly apostrophe, so it is safe inside quoted strings)
BOOK='Summat Figaro Learn\u2019d Me'
s=s.replace('Open the Boat Book (lessons)',BOOK+' (lessons)').replace('<h2>The Boat Book</h2>','<h2>'+BOOK+'</h2>')
s=re.sub(r'(?<!// )\b[Tt]he Boat Book\b',BOOK,s)
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
