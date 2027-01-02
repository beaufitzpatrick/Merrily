# quick look from the path: python3 persp.py out.png x z yawdeg pitch fov
import sys,json,numpy as np; sys.path.insert(0,'/tmp/w/crag'); from PIL import Image; from scipy.interpolate import RectBivariateSpline
from view import shade
d=json.load(open('/tmp/w/H8.json')); H8=np.array(d['o'],float).reshape(d['N'],d['W']); C=2.
xs=4404+np.arange(1190)*C; zs=6604+np.arange(1430)*C; W=RectBivariateSpline(4+6600+np.arange(d['N'])*8.,4+4400+np.arange(d['W'])*8.,H8)(zs,xs)
o=np.fromfile('/tmp/w/crag/out.bin',np.float32); o=o.reshape(-1,1280,768); P=np.load('/tmp/w/crag/pre.npz'); N=np.load('/tmp/w/crag/post.npz'); H=N['H']
i0=int((4609-4404)/C); j0=int((6657-6604)/C); base=W.copy(); W[j0:j0+1280,i0:i0+768]=H; rk=np.zeros_like(W); rk[j0:j0+1280,i0:i0+768]=N['rk']; tal=np.zeros_like(W); tal[j0:j0+1280,i0:i0+768]=np.clip(o[1]/.6,0,1)
sh=shade(W,2.,(-.35,.6,-.7)); gz,gx=np.gradient(W,2.); sl=np.hypot(gx,gz)
rock=np.clip((sl-.75)/.35,0,1)*np.clip(rk*3,0.15,1)
col=np.stack([.30+0*sl,.38+0*sl,.16+0*sl],-1); col=col*(1-rock[...,None])+np.array([.46,.45,.42])*rock[...,None]; col=col*(1-tal[...,None]*.8)+np.array([.5,.48,.45])*tal[...,None]*.8; st=np.zeros_like(W); st[j0:j0+1280,i0:i0+768]=np.clip((N['wd'].mean()+1.2-N['dist'])/1.,0,1); col=col*(1-st[...,None])+np.array([.95,.97,1.])*st[...,None]; col*= (0.25+0.95*sh)[...,None]
out,x,z,yaw,pit,fov=sys.argv[1],*map(float,sys.argv[2:7]); w,h=1200,675; F=w/2/np.tan(np.radians(fov/2)); yaw=np.radians(yaw)
f=lambda X,Z:(np.clip(((Z-6604)/C).astype(int),0,1429),np.clip(((X-4404)/C).astype(int),0,1189))
ey=W[f(np.array(x),np.array(z))]+4; img=np.zeros((h,w,3)); img[:]=[.72,.77,.82]; yb=np.full(w,h); a=yaw+np.arctan((np.arange(w)-w/2)/F); cs=np.cos(a-yaw); D=4.; hor=h/2+np.tan(np.radians(pit))*F
while D<2400:
    X=x+np.sin(a)*D/cs; Z=z+np.cos(a)*D/cs; ok=(X>4404)&(X<6780)&(Z>6604)&(Z<9460); q=f(X,Z); y=np.clip(hor-(W[q]-ey)/D*F,0,h).astype(int); c=col[q]*(1-min(D/6000,.4))+np.array([.72,.77,.82])*min(D/6000,.4)
    for i in np.nonzero((y<yb)&ok)[0]: img[y[i]:yb[i],i]=c[i]; yb[i]=y[i]
    D*=1.0022
    D+=.3
Image.fromarray((np.clip(img,0,1)**.8*255).astype(np.uint8)).save(out)
