import sys,numpy as np; sys.path.insert(0,'/home/user/work'); import mesh
from PIL import Image
t=sys.argv[1]; P,UV,I,N=mesh.read('/home/user/merrily/art/town-%s.png'%t)
tex=np.asarray(Image.open('/home/user/merrily/art/town-%s.webp'%t).convert('RGB'))
print(len(P),len(I),P.min(0),P.max(0),tex.shape)
T=P[I]; c=T.mean(1); uv=UV[I].mean(1); th,tw=tex.shape[:2]
col=tex[(uv[:,1].clip(0,.9999)*th).astype(int),(uv[:,0].clip(0,.9999)*tw).astype(int)]
S=4; x0,y0=P[:,0].min(),P[:,1].min(); W=int((P[:,0].max()-x0)*S)+1; H=int((P[:,1].max()-y0)*S)+1
im=np.zeros((H,W,3),np.uint8); zb=np.full((H,W),-1e9)
o=np.argsort(T[:,:,2].max(1))
from PIL import ImageDraw
img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
for k in o:
    sh=min(1,0.5+max(0,T[k,:,2].max())/20)
    d.polygon([((p[0]-x0)*S,H-(p[1]-y0)*S) for p in T[k]],fill=tuple(int(v*sh) for v in col[k]))
for gx in range(int(x0)//10*10,int(P[:,0].max()),10): d.text(((gx-x0)*S,2),str(gx),fill=(255,255,0))
for gy in range(int(y0)//10*10,int(P[:,1].max()),10): d.text((2,H-(gy-y0)*S),str(gy),fill=(255,255,0))
img.save('/home/user/work/plan_%s.png'%t)
