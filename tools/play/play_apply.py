#!/usr/bin/env python3
# Small fixes Beau finds while playing (from 2026-12-24).
# Apply LAST, after way_apply.py, on both stamped pages. Safe to run again: a fix already in the page is skipped.
# usage: python3 play_apply.py index.html
import sys
fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
def rep(a,b):
    global s
    if s.count(b)==1: return
    c=s.count(a)
    if c!=1: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
MUS="h+=btn('Music '+(gmWanted()?'on':'off'),'gmus');"
# music on and off sits on The boat page of the Actions panel, cruising and moored (it was on View and sound, and only while cruising)
rep("'clk'); h+='<!--pg:Settings-->'; h+=btn(`<kbd>U</kbd>Sound ${SND.on?'on':'off'}`,'snd'); "+MUS,
    "'clk'); "+MUS+" h+='<!--pg:Settings-->'; h+=btn(`<kbd>U</kbd>Sound ${SND.on?'on':'off'}`,'snd');")
rep("  h+=btn('Forage (1h)','forage');\n","  h+=btn('Forage (1h)','forage');\n  "+MUS+"\n")
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
