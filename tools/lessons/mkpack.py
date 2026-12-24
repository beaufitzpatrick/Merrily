# builds lessons/lNN.mp3 (voice lines concatenated, byte offsets in L.pk.v), lessons/lNN.json (pictures as base64) + art/lessons/lNN_t.webp, and rewrites LSN_DATA in pat/lessons.js
import json,re,os,sys,base64
from PIL import Image
N=int(sys.argv[1]); os.makedirs('packs',exist_ok=True); L=[]
for n in range(1,N+1):
    k=f'l{n:02d}'; d=json.load(open(f'{k}/lesson{n:02d}.json')); dur=json.load(open(f'{k}/vox/dur.json'))
    for i,x in enumerate(d['x']): x['s']=round(dur[i],2); x.pop('say',None)
    buf=b''; pv=[]
    for i in range(len(d['x'])):
        b=open(f'{k}/vox/{k}_{i:02d}.mp3','rb').read(); pv.append([len(buf),len(b)]); buf+=b
    open(f'packs/{k}.mp3','wb').write(buf)
    json.dump({'i':[base64.b64encode(open(f'{k}/img/{im}.webp','rb').read()).decode() for im in d['img']]},open(f'packs/{k}.json','w'),separators=(',',':'))
    t=Image.open(f"{k}/img/{d['img'][(d.get('tp') or d['x'][0]['p'])-1]}.webp").convert('RGB'); t.thumbnail((640,640)); t.save(f'packs/{k}_t.webp',quality=78)
    d['pk']={'v':pv}; L.append(d); print(k,len(buf),os.path.getsize(f'packs/{k}.json'))
s=open('pat/lessons.js').read()
s=re.sub(r'const LSN_DATA=\[.*?\];\n', lambda m:'const LSN_DATA='+json.dumps(L,ensure_ascii=False,separators=(',',':'))+';\n', s, count=1, flags=re.S)
open('pat/lessons.js','w').write(s)
