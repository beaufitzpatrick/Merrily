#!/usr/bin/env python3
# Noticeboard jobs with named customers, the reviews website and the Courier's story (Beau, chosen 2026-12-21).
# Apply LAST, after remember, people, wild, fix1218, lessons and towns1221. Works on the built page, stamped or not. Safe to run again: it replaces its own blocks.
# usage: python3 jobs_apply.py path/to/index.html   (needs jobs_text.js, jobs_story.js, jobs.js, jobsgl.js beside it, and art/notice-faces.webp published with the canal page)
import sys, os, re
here=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
rd=lambda f: open(os.path.join(here,f),encoding='utf-8').read().rstrip('\n')
js='//<NJOBS>\n'+'\n'.join(rd(f) for f in ['jobs_text.js','jobs_story.js','jobs.js'])+'\n//</NJOBS>'; gl='//<NJGL>\n'+rd('jobsgl.js')+'\n//</NJGL>'
def rep(a,b):
    global s
    c=s.count(a)
    if c!=1: sys.exit('count %d for: %s'%(c,a[:100]))
    s=s.replace(a,b)
if '//<NJOBS>' in s:
    for t,b in (('NJOBS',js),('NJGL',gl)): s=re.sub(r'//<%s>.*?//</%s>'%(t,t),lambda m:b,s,count=1,flags=re.S)
else:
    rep('\nfunction figTalk(topic){','\n'+js+'\nfunction figTalk(topic){')
    rep('\nlet CUTFP=null;\n','\n'+gl+'\nlet CUTFP=null;\n')
    rep("try{ cutFloGL(dOf,nightOn); }catch(e){","try{ njCrowdGL(dOf,nightOn); }catch(e){ if(!window.__njG){ window.__njG=1; console.warn('jobs gl',e); } } try{ cutFloGL(dOf,nightOn); }catch(e){")
    rep("drawMap(); try{ revTick(); }catch(e){}","drawMap(); try{ revTick(); }catch(e){} try{ njTick(); }catch(e){ if(!window.__njE){ window.__njE=1; console.warn('jobs',e); } }")
    # the moored panel and the on-foot panel both open the board
    J="todaysJobs(p).forEach((j,i)=>{ h+=btn(`${j.n}: ${j.h}h, ${j.pay?fmtMoney(j.pay):'unpaid'}`,'shift',i,S.jobDay[p.id+day()+'_'+i]||S.energy<j.e); }); deliveryOffers(p).forEach((o,i)=>{ h+=btn(`Deliver ${o.what} to ${PL(o.to).name} by day ${o.due}: ${fmtMoney(o.pay)}`,'take',i,S.jobDay['dl'+p.id+day()+'_'+i]||S.deliveries.length>=3); }); h+=liftBtn(p);"
    rep("if(p.jobs){ h+='<div class=\"sect\">Jobs board: work for Figaro</div>'; "+J+" }","if(p.jobs) h+='<div class=\"sect\">Jobs board: work for Figaro</div>'+njBoardBtn(p);")
    rep("    h+=svcLines(p);\n    if(p.water||","    if(p.jobs) h+=njBoardBtn(p);\n    h+=svcLines(p);\n    if(p.water||")
    rep("else if(q.k==='jobs'){ "+J+" }","else if(q.k==='jobs') h+=njBoardBtn(p);")
    rep("say('Choose a job or a parcel from the panel.')","njBoardOpen()")
    rep("else if(a==='samap'){ saUI(); saOpen(); }","else if(a==='njboard'){ njBoardOpen(); } else if(a==='njcall'){ njCallGo(); } else if(a==='samap'){ saUI(); saOpen(); }")
    # nothing else starts while a scene is up
    rep("function memPump(){ const L=S&&S.life; if(","function memPump(){ const L=S&&S.life; if(njOn()||")
    rep("function lsnFrame(dt){ if(!S||","function lsnFrame(dt){ if(!S||njOn()||")
    rep("if(!S||SKIPDUO()) return;","if(!S||SKIPDUO()||njOn()) return;")
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
