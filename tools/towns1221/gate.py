import sys,numpy as np,math; sys.path.insert(0,'/home/user/work'); import mesh
P,UV,I,N=mesh.read('/home/user/merrily/art/town-ski.png')
T=P[I]; c=T.mean(1)
nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(nn,axis=1)/2; nz=nn[:,2]/(2*A+1e-12)
t1=np.array([-58.1,102.1]); t2=np.array([-54.7,95.2]); C=(t1+t2)/2; ax=(t2-t1)/np.linalg.norm(t2-t1); half=np.linalg.norm(t2-t1)/2
q=c[:,:2]-C; al=q@ax; ac=q@np.array([-ax[1],ax[0]])
inreg=(np.abs(al)<half+3.5)&(np.abs(ac)<3.6)
flatlow=(np.abs(nz)>0.85)&(c[:,2]<0.9)
print('ground z in region', np.percentile(c[inreg&flatlow][:,2],[0,50,100]) if (inreg&flatlow).any() else None, (inreg&flatlow).sum())
sel=inreg&~flatlow
print('sel',sel.sum(), 'z',c[sel][:,2].min())
# ground near new spot
NC=C+np.array([-2.5,-1.0])
g=(np.abs(nz)>0.85)&(c[:,2]<0.9)&(np.linalg.norm(c[:,:2]-NC,axis=1)<9)
print('ground new', np.percentile(c[g][:,2],[0,50,100]))
g2=(np.abs(nz)>0.85)&(c[:,2]<0.9)&(np.linalg.norm(c[:,:2]-C,axis=1)<9)
print('ground old', np.percentile(c[g2][:,2],[0,50,100]), g2.sum())
print(C, math.degrees(math.atan2(ax[1],ax[0])))
d1=np.linalg.norm(c[:,:2]-t1,axis=1); d2=np.linalg.norm(c[:,:2]-t2,axis=1)
sel=((d1<3.5)|(d2<3.5)|((np.abs(al)<half)&(np.abs(ac)<3.3)))&~flatlow
print('sel2',sel.sum())
from PIL import Image, ImageDraw
S=30; img=Image.new('RGB',(15*S,20*S)); d=ImageDraw.Draw(img)
for k in np.nonzero(inreg|((c[:,0]<-50)&(c[:,1]>88)&(c[:,1]<110)&(c[:,0]>-68)))[0]:
    if flatlow[k]: continue
    col=(255,120,0) if sel[k] else (60,160,255)
    d.polygon([((p[0]+68)*S,(110-p[1])*S) for p in T[k]],outline=col)
img.save('sel2.png')
np.save('gsel.npy',sel)
