# the beck's line, level and width, one point a metre, plus its way on down the natural slope to the valley floor; written into fellbeck.js
import json,re,numpy as np; from scipy import ndimage as nd
z=np.load('/tmp/w/crag/post.npz'); Q=z['Q']; lev=z['lev']; wd=z['wd']
d=json.load(open('/tmp/w/H8.json')); H=nd.gaussian_filter(np.array(d['o'],float).reshape(d['N'],d['W']),1.2)
f=lambda A,x,y:nd.map_coordinates(A,[[(y-d['Z0']-4)/8],[(x-d['X0']-4)/8]],order=1)[0]
R=np.array(json.load(open('/tmp/w/terr.json'))['R'],float); r=np.random.default_rng(3); w=nd.gaussian_filter1d(r.standard_normal(900),8); w/=w.std()
# it joins the beck already on the map and runs on along that one's line, so there is one stream in the valley, not two
def dec(a): c=np.cumsum(np.array(a,float).reshape(-1,2),0); return np.stack([c[:,0]/10,16000-c[:,1]/10],1)
best=None
for o in json.load(open('/tmp/w/srv/l3/vec.json'))['streams']:
    P=dec(o[2]); l=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]); t=np.arange(0,l[-1],1.); P=np.stack([np.interp(t,l,P[:,k]) for k in (0,1)],1)
    if len(P)<60 or np.hypot(*(P-Q[-1]).T).min()>60: continue
    D=np.hypot(P[:,None,0]-Q[None,800:,0],P[:,None,1]-Q[None,800:,1]); a,b=np.unravel_index(D.argmin(),D.shape); print(o[:2],len(P),'nearest',D.min(),'at',a,800+b,P[0],P[-1],f(H,*P[0]),f(H,*P[-1]))
    if best is None or 800+b>best[2]: best=(P,a,800+b)
P,a,b=best
if f(H,*P[min(len(P)-1,a+60)])>f(H,*P[max(0,a-60)]): P=P[::-1]; a=len(P)-1-a
E=P[a+12:a+12+520]; n=min(10,len(E)); Q=Q[:b+1]; lev=lev[:b+1]; wd=wd[:b+1]; g=np.linspace(0,1,14)[1:-1,None]; E=np.vstack([Q[-1]*(1-g)+E[0]*g,E]); q0=E.copy(); E=nd.gaussian_filter1d(E,2.5,axis=0,mode='nearest'); p=E[-1]
print('extension',len(E),E[-1] if len(E) else '',np.hypot(*(R-p).T).min(),f(H,*p))
P=np.vstack([Q,E]); n0=len(Q); L=np.concatenate([lev,np.zeros(len(E))]); W=np.concatenate([wd,np.minimum(np.linspace(wd[-1],-2.5,len(E)),99).clip(0.6)+.25*w[:len(E)]])
o=[]; a=[0,0,0]
for i in range(0,len(P)):
    c=[round((P[i,0]-4608)*10),round((P[i,1]-6656)*10),round(L[i]*20)]; o+=[c[0]-a[0],c[1]-a[1],c[2]-a[2],round(W[i]*10)]; a=c
s=open('/tmp/w/fell/fellbeck.js').read(); s=re.sub(r'const CGW_Q=\[.*?\];const CGW_N=\d+;','const CGW_Q=['+','.join(map(str,o))+'];const CGW_N=%d;'%n0,s,flags=re.S); open('/tmp/w/fell/fellbeck.js','w').write(s); print(len(P),len(s))
