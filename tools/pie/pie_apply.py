#!/usr/bin/env python3
# "A pie at Burscough" spoken (Beau, 2026-12-30). Runs LAST, after fx_apply.py, on both stamped pages. Safe to run again: it replaces its own block.
# usage: python3 pie_apply.py index.html   (needs pie.js and pie_vo.json beside it; canal page needs audio/pie1.mp3)
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
V=json.load(open(H+'/pie_vo.json')); js=open(H+'/pie.js',encoding='utf-8').read().strip()
js=js.replace('/*PIE_VO*/',json.dumps(V)[1:-1]).replace('/*PIE_LEN*/0',str(max(o+n for _,o,n in V.values())))
if '//<PIE>' in s: s=re.sub(r'//<PIE>.*?//</PIE>',lambda m:js,s,count=1,flags=re.S)
else:
    if s.count('//</WAY>')!=1: sys.exit('no //</WAY> marker')
    s=s.replace('//</WAY>','//</WAY>\n'+js)
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
