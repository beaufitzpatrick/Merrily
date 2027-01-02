"""Figaro's canal look (Beau, 2026-12-30: "He looks very blocky in the game").
   python3 fig2_apply.py index.html   (fig2.js and fig2.glsl beside it). After face1230_apply.py, before pie_apply.py; safe to run twice."""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read(); rd=lambda n:open(os.path.join(here,n),encoding='utf-8').read().strip('\n')
def ins(tag,text,anchor,after=False):
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
ins('F2JS','\n'+rd('fig2.js')+'\n',"function figSlim(F0,a,b,c,w,o){")
ins('F2ON',' if(fgOn()) return figFine(F0,a,b,c,w,o); ',"function figSlim(F0,a,b,c,w,o){",after=True)
ins('F2U',' uniform vec4 uFgA; uniform vec4 uFgB; uniform float uFgS;',"uniform vec4 uFx; uniform mat4 uLVP; uniform sampler2DShadow uShadow;")
ins('F2SET','fgSet(u); if(u.uFgS!=null) gl.uniform1f(u.uFgS,FG2.uv?1:0);',"  gl.uniform1f(u.uHead,E.head); gl.uniform3fv(u.uHeadPos,E.headPos);")
ins('F2GL',rd('fig2.glsl'),"/*<HXP>*/")
open(f,'w',encoding='utf-8').write(s); print('figaro ok',len(s))
