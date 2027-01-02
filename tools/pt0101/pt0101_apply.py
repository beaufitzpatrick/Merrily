# play-through fixes (1 January 2027). Run after cn2_apply.py, before pie_apply.py; safe to run twice.
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]; s=open(p).read(); n0=len(s)
def rep(old,new,opt=False):
    global s
    if new in s: return
    c=s.count(old)
    if opt and c==0: print('FAIL (left out)',old[:70]); return
    assert c==1,(c,old[:80]); s=s.replace(old,new)
rep("🍞 ${S.food} meals</span>","🍞 ${S.food} meal${S.food===1?'':'s'}</span>")
rep("log(pick([n+' on the roof in the '+(sunlight()>0?'sun':'dark')+'.'","log(pick([n+' on the roof'+(sunlight()<=0?' in the dark':S.weather&&S.weather.type==='clear'?' in the sun':S.weather&&/rain|snow/.test(S.weather.type)?', under the umbrella':'')+'.'")
rep("ctx={animal:an,Animal:(/^[aeiou]/.test(an)?'An ':'A ')+an}; }","ctx={animal:an,Animal:/[^s]s$/.test(an)?an[0].toUpperCase()+an.slice(1):(/^[aeiou]/.test(an)?'An ':'A ')+an}; }")
rep("That\\'s '+PUBR.price+' pounds, love.","That\\'s '+fmtMoney(PUBR.price)+', love.")
# the stall was announced again just after midnight to a boat still beside it
rep("if(h&&st.ann!==h.i+'_'+day()&&!S.foot){ st.ann=h.i+'_'+day();","if(h&&st.ann!==h.i+'_'+day()&&!S.foot&&!(st.annI===h.i&&S.T-(st.annT||-1e9)<900)){ st.annI=h.i; st.annT=S.T; st.ann=h.i+'_'+day();")
# the key of the small canal map was printed over the name of Liverpool
rep("let lx=6; mc.textAlign='left'; for(const k of lg)","let lx=w-6; mc.textAlign='left'; for(const k of lg) lx-=mc.measureText(SVCF[k].lc).width+17; for(const k of lg)")
# white flecks at the edge of a tarn joined into a dashed line like a road marking: now a thin, broken, paler lace
rep("float sf=(1.-smoothstep(0.01,0.05+0.09*lap*(0.4+gust),depth))*smoothstep(0.4,0.72,texture(uNoise,q*1.4+uTime*0.025).g)*smoothstep(0.,0.012,depth)*(1.-uIce);","float sf=(1.-smoothstep(0.005,0.035+0.05*lap*(0.4+gust),depth))*smoothstep(0.38,0.80,texture(uNoise,q*0.9+uTime*0.012).g*0.45+texture(uNoise,q*5.3-uTime*0.02).r*0.55)*smoothstep(0.,0.012,depth)*(1.-uIce)*0.22;",True)
# supplies: aboard, Figaro names the next place ahead, the same one his own button takes her to, unless one behind is much nearer
rep("function svcNear(k,s){ s=s==null?(S.foot?S.foot.s:S.x):s; let best=null, bd=1e12; for(const q of svcPts(k)){ const d=Math.abs(q.s-s); if(d<bd){ bd=d; best=q; } } return best?{q:best,p:best.p,d:bd,east:best.s>s}:null; }","function svcNear(k,s){ const ab=s==null&&!S.foot; s=s==null?(S.foot?S.foot.s:S.x):s; let best=null, bd=1e12, bc=1e12; for(const q of svcPts(k)){ const d=Math.abs(q.s-s), c=d+(ab&&(q.s-s)*(S.dir||1)<-150?400:0); if(c<bc){ bc=c; bd=d; best=q; } } return best?{q:best,p:best.p,d:bd,east:best.s>s}:null; }")
rep("(e?'The nearest '+F.n+' is '","(e?'The next '+F.n+' is '")
# a parcel for a town on the other canal stopped the whole game on entering Level 2 (the town is not on that map)
rep("const PL=id=>PLACES.find(p=>p.id===id);","const PL=id=>PLACES.find(p=>p.id===id); const plTo=d=>{ const p=PL(d.to); return p?p.name:d.toN||'a town on the other canal'; };")
rep("'Your parcel for '+PL(dl.to).name+'","'Your parcel for '+plTo(dl)+'")
rep("S.deliveries.push({...o});","S.deliveries.push({...o,toN:PL(o.to).name});")
rep("for(const d of S.deliveries){ const [x,y]=mapXY(PL(d.to).m);","for(const d of S.deliveries){ if(!PL(d.to)) continue; const [x,y]=mapXY(PL(d.to).m);")
rep("d.what+' → '+PL(d.to).name+'","d.what+' → '+plTo(d)+'")
rep("if(base.locks.length!==LOCKS.length)","if(!base.locks||base.locks.length!==LOCKS.length)") # closing the page just after the turn into Level 2 switched the living menu off
# turning into Level 2 left the throttle at a creep, so Merrily crept into the first lock and Figaro emptied it with her stern still over the cill, again and again
rep("th=Math.min(th,0.35); }","if(!sv.auto) th=Math.min(th,0.35); }")
# locks worked: Level 2 counted the locks of Level 1 as well (63 of 17)
rep("log('Through '+k.name+'. ('+S.stats.locks+(SB","log('Through '+k.name+'. ('+ptLocks()+(SB")
# on the small map of Level 2 the heading ran across Tewitfield
rep("(LT?'Burscough to Tewitfield · mile '+Math.round(clamp(mi(S.x),0,58))+' of 58 · '+S.stats.locks+'/17 locks':","(LT?(mc.fillText(ptLocks()+'/17 locks',6,24),'Mile '+Math.round(clamp(mi(S.x),0,58))+' of 58'):")
# what to do next at a lock stood under the buttons, out of sight on a smaller window; now above them
H="""    h+=`<div class="sub" style="margin-top:6px">${S.auto&&!S.moored&&!S.foot?"Figaro is working the lock. Press T to take the tiller and do it yourself.":lockHint(li)}</div>`; h+=cutLockBtns(li);"""
B="""    h+=`<div>${btn(`<kbd>1</kbd>${s.tLo?'Close':'Open'} bottom gates`"""
rep('    h+=`<div class="sub" style="margin-top:6px">${lockHint(li)}</div>`; h+=cutLockBtns(li);',"    h+=cutLockBtns(li);")
rep(B,H.replace(" h+=cutLockBtns(li);","").replace("margin-top:6px","margin:6px 0;color:#f0dfb4")+"\n"+B)
# what the page is, for searching the gallery
if 'name="claude:search"' not in s: s=re.sub(r'(<title>[^<]*</title>)',lambda m:m.group(1)+'\n<meta name="claude:search" content="A narrowboat simulation game in the browser. The player steers a small traditional boat along the canals of northern England, works locks, shops and moors in towns, and follows a story told in pictures and voices, ending with a walk over the Lake District fells. Lifelike 3D landscape with weather and seasons. Canal boat simulator, story game, walking game.">',s,count=1)
s=re.sub(r'/\*<PT1>\*/.*?/\*</PT1>\*/\n','',s,flags=re.S)
a="window.addEventListener('beforeunload',()=>{ if(S) save(); });"; assert s.count(a)==1
s=s.replace(a,'/*<PT1>*/\n'+open(D+'/pt0101.js').read()+'/*</PT1>*/\n'+a)
open(p,'w').write(s); print('pt0101 ok',len(s)-n0)
