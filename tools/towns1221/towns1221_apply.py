#!/usr/bin/env python3
# Town leftovers of 2026-12-21: new street maps (TM_WALK) for model towns whose meshes were edited
# (Skipton gatehouse turned to face the High Street, ...). Apply after remember, people, wild, fix1218, lessons.
# Usage: python3 towns1221_apply.py index.html   (needs towns1221_walk.json beside it; art/town-*.png published with the page)
import sys, os, json
here=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
NEW=json.load(open(os.path.join(here,'towns1221_walk.json')))
i=s.index('TM_WALK=')+8; d,e=json.JSONDecoder().raw_decode(s[i:])

d.update(NEW); s=s[:i]+json.dumps(d,separators=(',',':'))+s[i+e:]
# market stalls: life-size produce. The goods were 14 big five-sided lumps (26 cm) that read as giant gems; now three shallow wooden
# trays on the cloth, each heaped with eighteen fruit or loaves about 9 cm across in its own colour, slightly varied
A="if(near) for(let q=0;q<14;q++){ const a=-1.1+(q%7)*0.36, b=-0.5+Math.floor(q/7)*0.38; ball(F,a,b,0.92,0.13,0.11,0.07,11,HL(G_[2][(q+k)%5]),5); }"
B="if(near) for(let t=0;t<3;t++){ const ta=-0.82+t*0.82, cT=HL(G_[2][(t*2+k)%5]); box2(F,ta-0.36,ta+0.36,-0.55,0.05,0.85,0.93,5,tm); for(let q=0;q<18;q++){ const a=ta-0.28+(q%6)*0.112+(Math.floor(q/6)%2)*0.05, b=-0.46+Math.floor(q/6)*0.18, h=hash(k*31+t*7+q), r=0.046+h*0.012; ball(F,a,b,0.93+r*0.8+((q%6)>1&&(q%6)<4?0.035:0),r,r*(0.9+h*0.2),r*0.85,11,[cT[0]*(0.88+h*0.2),cT[1]*(0.88+h*0.2),cT[2]*(0.88+h*0.2)],6); } }"
if A in s: s=s.replace(A,B)
elif B not in s: print('note: no market stalls in this file (people patch not applied), stall goods left alone' if 'function tlStall' not in s else 'WARNING: stall goods line not found')
# Beau 2026-12-21 "there's a character that looks very similar to arthur. get rid of him": while the people picture (art/people.webp) had not
# loaded yet, or for a figure without a picture, townsfolk fell back to Arthur's own body recoloured (cap, scarf, waistcoat). They now always
# take one of the pictures, and until the picture is ready they are drawn as the plain built-in figure in their own colours, never as Arthur
A2="if(w.pp==null||window.__OLDPPL) return pplMesh0(F0,a,b,c,w,o); ppTexLoad(); const M=ppMesh(w.pp); if(!M) return pplMesh0(F0,a,b,c,w,o);"
B2="if(window.__OLDPPL) return pplMesh0(F0,a,b,c,w,o); if(w.pp==null) ppDress(w); ppTexLoad(); const M=ppMesh(w.pp); if(!M) return false;"
if A2 in s: s=s.replace(A2,B2)
elif B2 not in s: print('note: no picture people in this file (people patch not applied)' if 'function ppDress' not in s else 'WARNING: pplMesh fallback line not found')
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s),list(NEW))
