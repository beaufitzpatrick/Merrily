import json,cast,re,urllib.request,urllib.error,acc
from concurrent.futures import ThreadPoolExecutor
S='very thick, broad '
D={'L.four':('young woman of 19 with a light, high, childlike voice, reading out a letter for a primary school class in Skipton',S+'Yorkshire accent','bright, excited, earnest'),
'L.walt':('man of 84, a recent widower from Keighley',S+'West Yorkshire accent','quiet, plain, hesitant, dignified, elderly'),
'L.joan':('woman of 88, born on a working boat at Burscough',S+'old-fashioned West Lancashire accent','small, warm, wistful, elderly'),
'L.pick':('man of 72 from Nelson, a stickler for correct English',S+'East Lancashire accent','stiff, peppery, precise')}
TAG={'L.four':'strong Yorkshire accent','L.walt':'strong Yorkshire accent','L.joan':'strong Lancashire accent','L.pick':'strong Lancashire accent, Burnley'}
NM={'L.four':'Class 4B','L.walt':'Walter Priestley','L.joan':'Joan, Room 12','L.pick':'Mr Pickup'}
if __name__=='__main__':
    P={'L.'+q['id']:q for q in json.load(open('inv.json'))['NJ_POST']}; V=json.load(open('voices.json')); cast.D.update(D)
    def go(k):
        import copy
        cast_tx=' '.join(P[k]['b'].split('\n\n')[1:])[:230]
        return k,cast_tx
    R={}
    for k in D:
        if k in V: continue
        cast.TX=go(k)[1]; _,r=cast.design(k); R[k]=r; p=min(r['p'],key=lambda x:x['us']); print(k,[x['us'] for x in r['p']],flush=True)
        try:
            q=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-voice',data=json.dumps({'voice_name':'Merrily game - '+NM[k],'voice_description':r['d'][:950],'generated_voice_id':p['id']}).encode(),headers={'xi-api-key':'x','Content-Type':'application/json'})
            V[k]=[json.load(urllib.request.urlopen(q,timeout=60))['voice_id'],'eleven_v3','['+TAG[k]+'] ',{'stability':1.0}]
        except urllib.error.HTTPError as e: print(k,e.code,e.read()[:300])
        json.dump(V,open('voices.json','w'))
    from k36 import key
    L=json.load(open('lines.json')); have={l['k'] for l in L}; n=0
    for k,q in P.items():
        for f,w,v in (('b',k,k),('re',k,k),('a','A','A'),('f','F','F')):
            for p in (q.get(f) or '').split('\n'):
                p=p.strip(); kk=key(w,p)
                if p and kk not in have: L.append({'w':w,'v':v,'t':p,'src':'post.'+k,'k':kk}); have.add(kk); n+=len(p)
    json.dump(L,open('lines.json','w')); print('added chars',n)
