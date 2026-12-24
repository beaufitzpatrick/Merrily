#!/usr/bin/env python3
# Figaro's boat lessons and the Boat Book (2026-12-18). Apply after remember, people, wild, fix1218.
# Usage: python3 lessons_apply.py index.html   (needs lessons.js beside it; art/lessons/*.webp and audio/lessons/*.mp3 published with the page)
import sys, os
here=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
if '//<LESSONS>' in s: sys.exit('already applied')
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit('count %d != %d for: %s'%(c,n,a[:90]))
    s=s.replace(a,b)
js=open(os.path.join(here,'lessons.js'),encoding='utf-8').read().rstrip()
A="const _voxDuoFrame=duoFrame; duoFrame=function(dt){ _voxDuoFrame(dt); try{ vchFrame(dt); }catch(e){} };"
rep(A, A+"\n"+js)
rep("function act(a,arg){\n", "function act(a,arg){\n  if(a==='lessbook'){ if(typeof lbOpen==='function') lbOpen(); return; }\n")
rep("+btn('Read on the sofa (1h)','bdo','read')", "+btn('Read on the sofa (1h)','bdo','read')+btn('Open the Boat Book (lessons)','lessbook')")
rep("+fixNearBtns()+belowBtns()+lightBtns()+", "+fixNearBtns()+btn('Open the Boat Book (lessons)','lessbook',undefined,false,'primary')+belowBtns()+lightBtns()+")
rep("+btn('<kbd>N</kbd>Fit-out and designs','fitout')+", "+btn('<kbd>N</kbd>Fit-out and designs','fitout')+btn('Open the Boat Book (lessons)','lessbook')+")
rep("if(a==='lock') lockAct(arg); else if(a==='obs')", "if(a==='lessbook'){ if(typeof lbOpen==='function') lbOpen(); return; } if(a==='lock') lockAct(arg); else if(a==='obs')")
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
