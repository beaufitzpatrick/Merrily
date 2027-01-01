"""The last sixteen moments for the living main menu (2027-01-01).
   python3 scn4_apply.py index.html   (scn4.js and scn4ui.js beside it). After scn3_apply.py, before pie_apply.py; safe to run twice."""
import sys,os
f=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__)); s=open(f,encoding='utf-8').read(); rd=lambda n:open(os.path.join(here,n),encoding='utf-8').read().strip('\n')
def ins(tag,text,anchor,after=False):
    global s
    a,b='/*<%s>*/'%tag,'/*</%s>*/'%tag; text=a+text+b
    if a in s: i=s.index(a); j=s.index(b)+len(b); s=s[:i]+text+s[j:]; return
    n=s.count(anchor); assert n==1,(tag,n,anchor[:80]); s=s.replace(anchor,anchor+text if after else text+anchor)
ins('SC4JS','\n'+rd('scn4.js')+'\n',"let lastT=0, slowN=0;\nR_.draw=function(){")
ins('SC4UI','\n'+rd('scn4ui.js')+'\n',"// idle background behind the title\n")
# Figaro sits down and gets up by bending his knees: o.dn runs from 0, standing, to 1, seated. Without it every figure is exactly as before
def once(a,b):
    global s
    if b in s: return
    n=s.count(a); assert n==1,(n,a[:80]); s=s.replace(a,b)
a="LG.push([m,[0.3,m*0.08,hh+(o.floor?0.16:0.0)],[o.floor?0.55:0.33,m*0.085,o.floor?0.10:AN],0]); }"
once("if(o.sit){ hh=o.floor?0.1:0.45; lean=0.02; for(const m of [-1,1]) "+a,"if(o.sit&&o.dn!=null&&o.dn<1){ const q=o.dn; hh=0.762-0.312*q; lean=0.012+0.008*q+0.055*Math.sin(Math.PI*q); const fx_=0.33*q, zz=hh-0.004-AN, d_=Math.min(0.5995,Math.hypot(fx_,zz)), a1=Math.acos(clamp((TL*TL+d_*d_-SL*SL)/(2*TL*d_),-1,1)), th=Math.atan2(fx_,zz)+a1; for(const m of [-1,1]) LG.push([m,[Math.sin(th)*TL,m*0.078,hh-0.004-Math.cos(th)*TL],[fx_,m*0.083,AN],0]); }\n  else if(o.sit){ hh=o.floor?0.1:0.45; lean=0.02; for(const m of [-1,1]) "+a)
once("fw=o.sit?[0,0,1]:[1,0,0]; D('thigh'","fw=o.sit?(o.dn!=null&&o.dn<1?[1-o.dn,0,o.dn+0.001]:[0,0,1]):[1,0,0]; D('thigh'")
i=s.index("const s0=[sx,m*0.184,sz-0.02]"); j=s.index("grip=0",i); l=s[i:j]
if 'o.dn' not in l:
    for x,y in (("(o.sit?0.35:0)","(o.sit?(o.dn==null?0.35:0.35*o.dn):0)"),("(o.sit?0.9:0.16)","(o.sit?(o.dn==null?0.9:0.16+0.74*o.dn):0.16)"),("(o.sit?0.07:0)","(o.sit?(o.dn==null?0.07:0.07*o.dn):0)")): assert l.count(x)==1,x; l=l.replace(x,y)
    s=s[:i]+l+s[j:]
open(f,'w',encoding='utf-8').write(s); print('scenes ok',len(s))
