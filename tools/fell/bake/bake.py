import json,numpy as np,subprocess,sys,time
from scipy import ndimage as nd
from scipy.interpolate import RectBivariateSpline
t0=time.time(); rng=np.random.default_rng(7)
X0,Z0,NX,NZ,C=4608,6656,768,1280,2.0
d=json.load(open('/tmp/w/H8.json')); H=np.array(d['o'],float).reshape(d['N'],d['W']); x8=d['X0']+4+np.arange(d['W'])*8.; z8=d['Z0']+4+np.arange(d['N'])*8.
x=X0+(np.arange(NX)+.5)*C; z=Z0+(np.arange(NZ)+.5)*C; X,Z=np.meshgrid(x,z)
B=RectBivariateSpline(z8,x8,H)(z,x)
R=np.array(json.load(open('/tmp/w/terr.json'))['R'],float)
m=np.ones((NZ,NX),bool)
for a,b in zip(R[:-1],R[1:]):
    for t in (0,.5):
        q=a+(b-a)*t; i,j=int((q[0]-X0)/C),int((q[1]-Z0)/C)
        if 0<=i<NX and 0<=j<NZ: m[j,i]=False
dR=nd.distance_transform_edt(m)*C
ss=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
def noise(cell,seed):   # gradient-free smooth random field: filtered white noise, no lattice
    r=np.random.default_rng(seed); n=nd.gaussian_filter(r.standard_normal((NZ,NX)),cell/C*0.42,mode='wrap'); return n/n.std()
def ridged(cell,seed): return 1-np.minimum(np.abs(noise(cell,seed))*1.25,1.6)
# only the east side of the valley, away from the path, dying out at the edge of the square
side=ss(0,1,(X-4900-np.interp(Z,[6656,7168,7600,8000,8300,8700,9216],[-140,-60,40,60,150,240,520]))/170)
E_=np.minimum.reduce([ss(0,150,X0+NX*C-X-6),ss(0,220,Z-Z0-6),ss(0,240,Z0+NZ*C-Z-6)])
M=side*E_*ss(70,230,dR)
# ribs running down from the summits: x,z,height above the present ridge, then the line each buttress takes
wob=noise(150,1)*16; wob2=noise(60,2)*7; Xw,Zw=X+wob+wob2,Z+noise(150,3)*16+noise(60,4)*7
T=np.full_like(B,-1e9)
def seg(ax,az,ah,bx,bz,bh,w,p):
    global T
    ux,uz=bx-ax,bz-az; L2=ux*ux+uz*uz; t=np.clip(((Xw-ax)*ux+(Zw-az)*uz)/L2,0,1); dd=np.hypot(Xw-ax-ux*t,Zw-az-uz*t)
    T=np.maximum(T,ah+(bh-ah)*t-(dd/w)**p*w*1.15)
g=lambda x_,z_:float(B[int((z_-Z0)/C),int((x_-X0)/C)])
ridge=[(5440,6860,6),(5470,6970,58),(5490,7060,26),(5470,7170,104),(5480,7260,48),(5490,7380,142),(5510,7490,56),(5520,7600,96),(5535,7730,66),(5560,7860,44),(5590,8010,128),(5625,8130,62),(5650,8260,158),(5690,8370,86),(5720,8480,120),(5750,8590,48),(5800,8720,40),(5850,8860,8)]
pk=[(a,b,g(a,b)+h*1.0) for a,b,h in ridge]
for p,q in zip(pk[:-1],pk[1:]): seg(*p,*q,92,0.90)
butt=[(1,[(5350,6985,.6),(5210,6970,.28),(5110,6990,-.15)]),(3,[(5350,7185,.74),(5220,7165,.48),(5100,7180,.2),(5010,7160,-.15)]),(5,[(5370,7400,.80),(5250,7370,.58),(5130,7390,.34),(5020,7360,.05),(4950,7370,-.18)]),(7,[(5400,7615,.7),(5280,7590,.42),(5170,7610,.1),(5100,7600,-.18)]),(10,[(5470,8000,.78),(5340,7975,.52),(5210,7985,.26),(5110,7960,-.12)]),(12,[(5530,8240,.80),(5410,8215,.58),(5310,8220,.30),(5235,8200,-.1)]),(14,[(5600,8500,.74),(5500,8490,.42),(5420,8470,.05)]),(10,[(5700,8040,.7),(5820,8060,.35)]),(12,[(5760,8280,.75),(5900,8300,.4)]),(5,[(5610,7390,.6),(5700,7400,.25)]),(14,[(5830,8500,.6),(5950,8480,.3)])]
for k,pts in butt:
    a=pk[k]; prev=a
    for (bx,bz,f) in pts:
        gb=g(bx,bz); q=(bx,bz,gb+ (a[2]-g(ridge[k][0],ridge[k][1]))*0.75*f+34*f+6); seg(*prev,*q,56,0.93); prev=q
k_=9.; up=np.logaddexp(B/k_,T/k_)*k_-B; up=np.maximum(up-0.6,0)
G=B+up
rk=ss(2,26,up)*M                                                        # how much of it is crag
rk=np.maximum(rk,ss(0.35,1.05,noise(95,5)*.8+noise(38,6)*.5)*0.72*M*ss(395,470,B)*ss(.12,.3,np.hypot(*np.gradient(nd.gaussian_filter(B,6),2.))))   # broken crags and knolls between the great buttresses and the valley
rough=(ridged(130,11)*20+ridged(52,12)*10+ridged(24,13)*3.6+ridged(11,14)*1.2)
G=G+(rough-19+9*(1-ss(2,26,up)))*rk
# beds of rock: steps with a gentle dip, broken along their length
dip=X*0.10-Z*0.05+noise(120,21)*7+noise(35,22)*2.2
def steps(G,h,s,seed):
    u=(G+dip)/h; f=u-np.floor(u); return G+(ss(.5-s,.5+s,f)-f)*h
cl=rk*ss(-.2,1.1,noise(90,23)); cl2=rk*ss(-.3,.9,noise(45,24))
G=G+(steps(G,31,.2,1)-G)*cl*0.8; G=G+(steps(G,9.5,.24,2)-G)*cl2*0.6
# upright joints: slots and chimneys
G-=np.maximum(0,ridged(30,31)-0.80)*16*rk
G=B+(G-B)*np.clip(M*1.0,0,1)
np.array([NX,NZ],np.int32).tofile('/tmp/w/crag/in.bin'); open('/tmp/w/crag/in.bin','ab').write(G.astype(np.float32).tobytes()+rk.astype(np.float32).tobytes()+M.astype(np.float32).tobytes())
np.savez('/tmp/w/crag/pre.npz',B=B,G=G,rk=rk,M=M,dR=dR,x=x,z=z); print('pre',time.time()-t0,G.max(),np.unravel_index(G.argmax(),G.shape))
