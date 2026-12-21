import sys,numpy as np; sys.path.insert(0,'/home/user/work'); import mesh
from PIL import Image, ImageDraw
t=sys.argv[1]; xa,xb,ya,yb=map(float,sys.argv[2:6]); S=int(sys.argv[6]) if len(sys.argv)>6 else 12
P,UV,I,N=mesh.read('/home/user/merrily/art/town-%s.png'%t)
tex=np.asarray(Image.open('/home/user/merrily/art/town-%s.webp'%t).convert('RGB'))
T=P[I]; c=T.mean(1); uv=UV[I].mean(1); th,tw=tex.shape[:2]
col=tex[(uv[:,1].clip(0,.9999)*th).astype(int),(uv[:,0].clip(0,.9999)*tw).astype(int)]
m=(c[:,0]>xa)&(c[:,0]<xb)&(c[:,1]>ya)&(c[:,1]<yb)
W=int((xb-xa)*S); H=int((yb-ya)*S); img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
for k in np.nonzero(m)[0][np.argsort(T[m][:,:,2].max(1))]:
    sh=min(1,0.4+max(0,T[k,:,2].max())/15)
    d.polygon([((p[0]-xa)*S,H-(p[1]-ya)*S) for p in T[k]],fill=tuple(int(v*sh) for v in col[k]))
for gx in range(int(xa)//5*5,int(xb),5): d.line([((gx-xa)*S,0),((gx-xa)*S,6)],fill=(255,255,0)); d.text(((gx-xa)*S,8),str(gx),fill=(255,255,0))
for gy in range(int(ya)//5*5,int(yb),5): d.text((2,H-(gy-ya)*S),str(gy),fill=(255,255,0))
img.save('/home/user/work/crop_%s.png'%t)
print(m.sum(), T[m][:,:,2].max())
