# lessons/lNN.json (pictures as base64 text) + lessons/lNN.mp3 -> lessons/pNN.mp3: the same voice bytes, then the same picture bytes. Nothing is re-encoded.
import json,base64,sys
src,dst,out=sys.argv[1:4]; T={}
for n in range(1,36):
    k=f'{n:02d}'; v=open(f'{src}/l{k}.mp3','rb').read(); o=len(v); b=v; t=[]
    for s in json.load(open(f'{src}/l{k}.json'))['i']:
        r=base64.b64decode(s); t.append([o,len(r)]); o+=len(r); b+=r
    open(f'{dst}/p{k}.mp3','wb').write(b); T[n]=t
json.dump(T,open(out,'w'),separators=(',',':')); print(sum(map(lambda t:sum(x[1] for x in t),T.values()))/2**20)
