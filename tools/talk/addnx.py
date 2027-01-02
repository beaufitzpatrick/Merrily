import json; from k36 import key
D=json.load(open('inv.json'))['RM_NB']; L=json.load(open('lines.json')); H={l['k'] for l in L}
for n,x in D.items():
    v='H' if n=='hattie' else n; w=x['word'].split('. ',1)[1]
    for t in (x['long'],w):
        k=key(v,t)
        if k not in H: L.append({'w':v,'v':v,'t':t,'src':'neigh.rest','k':k}); print(v,t)
json.dump(L,open('lines.json','w'))
