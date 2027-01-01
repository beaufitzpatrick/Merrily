import numpy as np,sys; from scipy import ndimage as nd
P=np.load('/tmp/w/crag/pre.npz'); o=np.fromfile('/tmp/w/crag/out.bin',np.float32).reshape(4,1280,768); X0,Z0,C=4608,6656,2.
H=(o[0]+o[1]).astype(float); T=o[1].astype(float); M=P['M']; rk=P['rk']; B=P['B']
r=np.random.default_rng(5); ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def noise(cell,seed): n=nd.gaussian_filter(np.random.default_rng(seed).standard_normal(H.shape),cell/C*0.42,mode='wrap'); return n/n.std()
# the comb of fine runnels is softened; the rock keeps its edges
sm=nd.gaussian_filter(H,1.6); H=H+(sm-H)*(1-ss(.15,.5,rk))*.85*(M>0)
# ---- the beck: a line down the left of the fell, wandering, falling in steps
K=np.array([(5500,8545),(5440,8538),(5385,8505),(5330,8492),(5290,8440),(5262,8388),(5222,8352),(5210,8296),(5176,8248),(5160,8190),(5122,8152),(5104,8096),(5064,8060),(5040,8006),(4996,7970),(4968,7918),(4920,7880),(4880,7826),(4850,7770)],float)
L=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(K,axis=0).T))]); s=np.arange(0,L[-1],1.); from scipy.interpolate import CubicSpline
Q=np.stack([CubicSpline(L,K[:,k])(s) for k in (0,1)],1); w1=nd.gaussian_filter1d(r.standard_normal(len(s)),9); w1/=w1.std(); t=np.gradient(Q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; Q+=np.stack([-t[:,1],t[:,0]],1)*(w1*3.2*np.clip(s/40,0,1))[:,None]
samp=lambda A,q:nd.map_coordinates(A,[(q[:,1]-Z0)/C-.5,(q[:,0]-X0)/C-.5],order=1)
h=samp(nd.gaussian_filter(H,2.5),Q)-3.2; h=np.minimum.accumulate(h); h=nd.gaussian_filter1d(h,6); h=np.minimum.accumulate(h)
# falls and pools: the drop is gathered into short steep pitches
u=0; lev=h.copy(); i=0; falls=[]
while i<len(s)-6:
    ln=int(r.uniform(11,30)); j=min(i+ln,len(s)-1); d=h[i]-h[j]; n=max(3,int(ln*.24)); k=j-n; lev[i:k]=h[i]-np.linspace(0,.18*d,k-i); lev[k:j+1]=np.linspace(h[i]-.18*d,h[j],j+1-k)
    if d>3: falls.append((Q[k:j+1].mean(0),d))
    i=j
wd=1.5+1.5*s/s[-1]+.5*np.abs(w1)
dist=np.full(H.shape,1e9); lv=np.zeros_like(H); ww=np.ones_like(H); sl_=np.zeros_like(H); al=np.zeros_like(H); g=-np.gradient(lev); zz,xx=np.mgrid[0:1280,0:768]; Xg,Zg=X0+(xx+.5)*C,Z0+(zz+.5)*C
for k in range(len(s)):
    a,b=int((Q[k,0]-X0)/C),int((Q[k,1]-Z0)/C); q=slice(max(0,b-22),b+23),slice(max(0,a-22),a+23); d=np.hypot(Xg[q]-Q[k,0],Zg[q]-Q[k,1]); m=d<dist[q]
    dist[q][m]=d[m]; lv[q][m]=lev[k]; ww[q][m]=wd[k]; sl_[q][m]=g[k]; al[q][m]=s[k]
rav=dist+noise(14,41)*2.2+noise(6,42)*1.0; bank=lv+np.maximum(rav-ww-1.,0)**1.12*(.95+.35*noise(30,43)); fade=ss(0,25,al)
Hc=np.minimum(H,bank); bed=ss(ww+2.5,ww+.4,dist); Hc=Hc*(1-bed)+(lv-.35)*bed; near=dist<42; H=np.where(near,H+(Hc-H)*fade*M**.5,H)
gorge=ss(19,5,dist)*fade*M**.5; H+=gorge*(1-bed)*np.maximum(noise(7,44),0)*1.5   # blocks and ribs along the water
rk2=np.maximum(rk,gorge*.95)
H=B+(H-B)*(M>0.002)
np.savez('/tmp/w/crag/post.npz',H=H,B=B,M=M,rk=rk2,T=T,Q=Q,lev=lev,wd=wd,g=g,dist=dist,falls=np.array([[*a,d] for a,d in falls])); H.astype(np.float32).tofile('/tmp/w/crag/H.bin'); print(len(falls),lev[0],lev[-1],B[tuple(((Q[-1][::-1]-[Z0,X0])/C).astype(int))],(H-B).min(),(H-B).max(),M[tuple(((Q[-1][::-1]-[Z0,X0])/C).astype(int))])
