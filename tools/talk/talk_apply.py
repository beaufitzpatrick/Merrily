#!/usr/bin/env python3
# Every line spoken (Beau, 2027-01-01). Runs LAST, after pie_apply.py, on both stamped pages. Safe to run again: it replaces its own block.
# usage: python3 talk_apply.py index.html   (needs talk.js, talk_old.json, talk_new.json beside it)
# canal page needs audio/vox-p2.mp3 vox-c2.mp3 vox-d2.mp3 and audio/vox-t2*.mp3; fells page needs vox-p2, c2 and d2. The old vox-p, c and d files can then go.
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__)); fn=sys.argv[1]; s=open(fn,encoding='utf-8').read()
O=json.load(open(H+'/talk_old.json')); N=json.load(open(H+'/talk_new.json')); J=lambda x:json.dumps(x,separators=(',',':'))
m=re.search(r'^const VOX_DUR=(\{.*?\});',s,re.M); V=json.loads(m.group(1)); left=0
for k,e in V.items():
    o=O['m'].get(k)
    if o and e[1]==o[0] and e[2]==o[1] and e[3]==o[2]: V[k]=[o[3],o[4],o[5],o[6]]
    elif e[1] in 'pcd' and len(e[1])==1: left+=1
if left: print('WARNING',left,'lines still point at the old vox-p/c/d files: keep those files on the page, or add the lines to talk_old.json')
s=s[:m.start(1)]+J(V)+s[m.end(1):]
m=re.search(r'^const VOX_PK=(\{.*?\});',s,re.M); P=json.loads(m.group(1)); P.update(O['pk']); s=s[:m.start(1)]+J(P)+s[m.end(1):]
s=s.replace('She has a Keighley accent','She has a Geordie accent')   # Beau 2027-01-01: Hattie is a Geordie
a="voxPack('p'); setTimeout(()=>voxPack('c'),1500); setTimeout(()=>voxPack('d'),4000);"; b=a.replace("'p'","'p2'").replace("'c'","'c2'").replace("'d'","'d2'")
if left==0 and a in s: s=s.replace(a,b)
elif left and a in s: s=s.replace(a,a+' '+b)
elif b not in s: sys.exit('FAIL voxLoadAll')
js=open(H+'/talk.js',encoding='utf-8').read().strip().replace('/*TLK_PK*/{}',J(N['pk'])).replace('/*TLK_DUR*/{}',J(N['d'])).replace('/*TLK_PLACES*/null',J(json.load(open(H+'/talk_places.json'))))
if '//<TALK>' in s: s=re.sub(r'//<TALK>.*?//</TALK>',lambda m:js,s,count=1,flags=re.S)
else:
    if s.count('//</PIE>')!=1: sys.exit('FAIL no //</PIE> marker')
    s=s.replace('//</PIE>','//</PIE>\n'+js)
q='<div style="white-space:pre-line;margin-top:4px">${m.body}</div>'
if q in s: s=s.replace(q,q.replace('${m.body}','${tlkLet(m)}'))
elif 'tlkLet(m)}</div>' not in s: print('FAIL letters')
# lesson voices: lessons/pNN.mp3 (64 kbps) -> lessons/qNN.mp3 (32 kbps, same pictures). A lesson that has changed since keeps its pNN file.
R=json.JSONDecoder().raw_decode; i=s.index('LSN_DATA=')+9; D,e=R(s,i); i2=s.index('LSN_PI=')+7; P,e2=R(s,i2); Q=json.load(open(H+'/talk_lsn.json')); kept=[]
for L in D:
    n=str(L['n']); q=Q.get(n)
    if L['pk'].get('q'): continue
    if q and L['pk']['v']==q['o'] and P[n]==q['po']: L['pk']={'v':q['v'],'q':1}; P[n]=q['p']
    else: kept.append(n)
if kept: print('lessons still on pNN files:',kept)
U=lambda x:json.dumps(x,separators=(',',':'),ensure_ascii=False); A,B=sorted([(i,e,U(D)),(i2,e2,U(P))]); s=s[:A[0]]+A[2]+s[A[1]:B[0]]+B[2]+s[B[1]:]
s=s.replace("const f='lessons/p'+String","const f='lessons/'+(L.pk.q?'q':'p')+String")
if "(L.pk.q?'q':'p')" not in s: sys.exit('FAIL lesson loader')
# letters on the reviews site get a Read aloud button
q='<i>${E(q.sub)}</i>\\n\\n${E(q.b)}'
if q in s: s=s.replace(q,'<i>${E(q.sub)}</i>${tlkPostB(q.id)}\\n\\n${E(q.b)}')
elif 'tlkPostB(q.id)}' not in s: print('FAIL post letters')
# older speech at 32 kbps: the pie (only while its recordings are the ones that were re-encoded), the Cream Teas, the Honesty Box. Canal page needs audio/pie2.mp3, tea2.json, hb2/
Z=json.load(open(H+'/talk_pie.json')); m=re.search(r'^const PIE_VO=(\{.*?\}), PIE_LEN=(\d+)',s,re.M)
if m and json.loads(m.group(1))==Z['old']: s=s[:m.start()]+'const PIE_VO='+J(Z['vo'])+', PIE_LEN='+str(Z['len'])+s[m.end():]; s=s.replace("'audio/pie1.mp3'","'audio/pie2.mp3'")
elif 'audio/pie2.mp3' not in s: print('WARNING the pie has new recordings: still on pie1.mp3')
s=s.replace("'audio/tea.json'","'audio/tea2.json'").replace("'audio/hb/'+k","'audio/hb2/'+k")
open(fn,'w',encoding='utf-8').write(s); print('ok',len(s))
