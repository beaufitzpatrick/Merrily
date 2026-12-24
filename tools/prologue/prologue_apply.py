#!/usr/bin/env python3
# Prologue, bridge at Skipton (Beau, 2026-12-24): Hattie says "All of the sudden, Arthur notices singing from the canal.", then the
# "Merrily, Merrily" chorus comes in on the picture of Figaro waving from the boat.
# Apply LAST, after look_apply.py, on both stamped pages. Safe to run again. Both pages need audio/hattie-singing.mp3.
# usage: python3 prologue_apply.py index.html
import sys
fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
def rep(a,b):
    global s
    if s.count(b)==1: return
    if s.count(a)!=1: sys.exit('count %d for: %s'%(s.count(a),a[:100]))
    s=s.replace(a,b)
LINE='All of the sudden, Arthur notices singing from the canal.'
A="worn out and alone.']},\n"
rep(A+"  {img:'art/skipton-figaro.jpg'",A+"  {fast:1,img:'art/skipton-alone.jpg',cont:1,say:[['','%s']]},\n  {img:'art/skipton-figaro.jpg'"%LINE)
rep("\nfunction voxKey(w,t){","""
// Hattie's line on the bridge has its own small file, beside the packs
VOX_DUR[voxKey('N','%s')]=[3.66,'h',0,29257]; VOX_PK.h=29257; VX.pk.h={buf:null}; fetch('audio/hattie-singing.mp3').then(r=>r.ok?r.arrayBuffer():null).then(b=>{ VX.pk.h.buf=b; }).catch(()=>{});
function voxKey(w,t){"""%LINE)
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
