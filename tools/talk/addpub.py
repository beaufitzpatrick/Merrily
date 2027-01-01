import json,re
from k36 import key
from pubs import AT
M={}
for f in('p1.txt','p2.txt'):
    for l in open(f):
        if l.startswith('[["l'): M.update(dict(json.loads(l)))
V={p:v for v,ps in AT.items() for p in ps.split()}; assert set(V)==set(M),set(V)^set(M)
ST=["Arthur! Back again, are you?","Well now. Arthur, isn't it? Off Merrily.","Look what the cut's washed in. Hello, Arthur.","Your chair by the fire's free, if you want it. Nobody else is allowed it.","Still writing in that little book of yours? I keep meaning to ask what goes in it.","Is Figaro minding the boat? Tell him the regulars were asking.","Three times now. We'll have to put your name on a stool.","How's that robot of yours? Still bossing you about?","You'll be Arthur, off Merrily. With the robot. Word gets along the cut faster than the boats do. First one's on the house, if you're eating.","On the house. For Merrily.","Mind how you go, Arthur. Give Figaro our best.","Ta-ra, Arthur. Don't leave it so long next time.","See you next time through, love.","They rang through. Said a gentleman with a brass robot might be along."]
ST+=[w[0].upper()+w[1:]+'. Same again?' for w in ['earlier today','yesterday',*(f'{i} days back' for i in range(2,7)),'a couple of weeks back','a good while back']]
s=open('c.html',encoding='utf-8').read()
for t in ST[:13]: assert t.replace("'","\\'") in s,t
L=json.load(open('lines.json')); H={l['k'] for l in L}; n=0
for v in AT:
    for t in ST+sorted({d+' last time.' for p,x in V.items() if x==v for d in M[p]}):
        k=key(v,t)
        if k not in H: H.add(k); L.append({'w':v,'v':v,'t':t,'src':'pub.'+v,'k':k}); n+=len(t)
json.dump(L,open('lines.json','w')); json.dump(V,open('pubmap.json','w')); print(n,len(L))
