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
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
