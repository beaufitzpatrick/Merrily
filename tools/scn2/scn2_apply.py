"""Eight more moments for the living main menu (2026-12-30).
   python3 scn2_apply.py index.html   (scn2.js and scn2ui.js beside it). After fig2_apply.py, before pie_apply.py; safe to run twice."""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read(); rd=lambda n:open(os.path.join(here,n),encoding='utf-8').read().strip('\n')
def ins(tag,text,anchor,after=False):
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
ins('SC2JS','\n'+rd('scn2.js')+'\n',"let lastT=0, slowN=0;\nR_.draw=function(){")
ins('SC2UI','\n'+rd('scn2ui.js')+'\n',"// idle background behind the title\n")
ins('SC2FOG',' R_.fogK?R_.fogK:',"  const fogD=",after=True)
open(f,'w',encoding='utf-8').write(s); print('scenes ok',len(s))
