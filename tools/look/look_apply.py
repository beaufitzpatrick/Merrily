#!/usr/bin/env python3
# Arthur's look along the journey (Beau, 2026-12-24). Apply LAST, after tarn_apply.py, on both stamped pages. Safe to run again.
# usage: python3 look_apply.py index.html   (look.js beside it; canal page needs art/arthur-{suit,stub,vest,scarf,beret}-mesh.png and arthur-{suit,stub,vest,scarf}-tex.webp)
import sys,os,re
H=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    if s.count(b)==n and s.count(a)==n*b.count(a): return
    c=s.count(a)
    if c!=n: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
s=s.replace('ALK.t0<20000','ALK.t0<90000')   # the wait for his clothes to arrive, longer than in the first version
js=open(H+'/look.js',encoding='utf-8').read().rstrip('\n')
if '//<LOOK>' in s: s=re.sub(r'//<LOOK>.*?//</LOOK>',lambda m:js,s,flags=re.S)
else: rep("if(typeof window!=='undefined') setTimeout(()=>meshFetch('art',","%s\nif(typeof window!=='undefined') setTimeout(()=>meshFetch('art',"%js)
# a model may carry its own picture positions, apart from its shape
rep("return {nv,nt:L.nt,tc:L.tc,p,n,c,bw,t,wp:","return {nv,nt:L.nt,tc:L.tc,p,n,c,bw,t,tp:L.off[5]!=null?new Int16Array(buf.slice(b0+L.off[5],b0+L.off[5]+nv*6)):null,wp:")
s=s.replace("MESHMATS.asuit=MESHMATS.amid=MESHMATS.art;","MESHMATS.asuit=MESHMATS.astub=MESHMATS.avest=MESHMATS.ascarf=MESHMATS.aberet=MESHMATS.art;")
rep("MESHMATS.cfig=MESHMATS.fig;","MESHMATS.cfig=MESHMATS.fig; MESHMATS.asuit=MESHMATS.astub=MESHMATS.avest=MESHMATS.ascarf=MESHMATS.aberet=MESHMATS.art;")
# Lesson 25, the 14 day rule, is kept for the fourteen days at Burnley
rep("if(!st.seen[25]&&st.seen[6]){","if(!st.seen[25]&&st.seen[6]&&!alkStayAhead()){")
rep("ca_=(o.cane||window.__NOSEAT)?null:caneAlt(L)","ca_=(o.cane||L.tp||window.__NOSEAT)?null:caneAlt(L)")
rep("pc_=ca_?ca_.p:L.p,","pc_=ca_?ca_.p:L.tp||L.p,")
rep("if(cn&&ar) h[i]=1;","if(cn&&(ar||L.tp)) h[i]=1;")
# which Arthur is drawn, and with which picture
old="const Mh=Mh0?MESH[Mh0]:MESH.art; if(!Mh) return false; const f=o.face"   # a page without the townspeople patch
if old in s: s=s.replace(old,"const Mh=o.ppM||(Mh0?MESH[Mh0]:MESH.art); if(!Mh) return false; const f=o.face")
rep("const Mh=o.ppM||(Mh0?MESH[Mh0]:MESH.art); if(!Mh) return false;","const Mh=o.ppM||(Mh0?MESH[Mh0]:MESH[L3G.aNow=alkMesh(CX.x,CX.z)||'art']); if(!Mh) return false; if(!Mh0&&!o.ppM&&ALK.now<0&&ALK.t0&&Date.now()-ALK.t0<90000) return true;")
rep("if(T[nm]){ gl.activeTexture(gl.TEXTURE0+k); gl.bindTexture(gl.TEXTURE_2D,T[nm]); }","const tn_=un==='uMA'&&L3G.aNow&&T[L3G.aNow]?L3G.aNow:nm; if(T[tn_]){ gl.activeTexture(gl.TEXTURE0+k); gl.bindTexture(gl.TEXTURE_2D,T[tn_]); }")
open(fn,'w',encoding='utf-8').write(s); print('look applied')
