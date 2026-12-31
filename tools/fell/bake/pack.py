import numpy as np,os; from scipy import ndimage as nd; from PIL import Image
P=np.load('/tmp/w/crag/post.npz'); H,B,M,rk,T,dist,wd=[P[k] for k in ('H','B','M','rk','T','dist','wd')]; X0,Z0,C=4608,6656,2.; O='/tmp/w/srv/l3/'; ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
# 2 m: how far the ground is moved, and where
d=np.where(M>0.002,H-B,0); print('moved',d.min(),d.max()); q=np.round((d+60)*200).astype(int); assert q.min()>=0 and q.max()<65536
Image.fromarray(np.stack([q>>8,q&255,np.round(np.clip(M,0,1)*255)],-1).astype(np.uint8)).save(O+'cga.png',optimize=True)
# 1 m: the lie of the rock, with breaks finer than the shape itself
yy=(np.arange(2560)+.5)/2-.5; xx=(np.arange(1536)+.5)/2-.5; YY,XX=np.meshgrid(yy,xx,indexing='ij'); up=lambda A,o=1:nd.map_coordinates(A,[YY,XX],order=o,mode='nearest')
h=up(H,3); rk1=up(rk); T1=up(T); r=np.random.default_rng(9)
def noise(c,sd,ax=None): n=nd.gaussian_filter(np.random.default_rng(sd).standard_normal(h.shape).astype(np.float32),c*.42 if ax is None else ax,mode='wrap'); return n/n.std()
h+=rk1*((1-np.minimum(np.abs(noise(7,1))*1.3,1.5))*1.1+(1-np.minimum(np.abs(noise(3.6,2))*1.3,1.5))*.55); tk=ss(.15,.8,T1); h+=tk*(np.maximum(noise(5,3),0)*.5+np.maximum(noise(2.6,4),0)*.35)
gz,gx=np.gradient(h,1.); n=1/np.sqrt(1+gx*gx+gz*gz); Nx,Nz=-gx*n,-gz*n
ao=np.zeros_like(h); 
for s_,w in ((3,.35),(9,.35),(28,.3)): ao+=w*np.clip((nd.gaussian_filter(h,s_)-h)/(s_*.55),-.6,1)
ao=np.clip(.86-ao*.95,.12,1)
Image.fromarray(np.round(np.clip(np.stack([Nx*.5+.5,-Nz*.5+.5,ao],-1),0,1)*255).astype(np.uint8)).save(O+'cgb.webp',lossless=True,method=5)
sl=1-n; rock=np.clip(rk1*1.25,0,1)*ss(.16,.34,sl+noise(5,6)*.03)
W=float(np.mean(wd)); st=np.clip(1-up(dist)/24,0,1); st*=ss(0,.02,up(ss(0,.05,M)))
Image.fromarray(np.round(np.clip(np.stack([rock,tk,st],-1),0,1)*255).astype(np.uint8)).save(O+'cgc.webp',quality=92,method=5)
# 4 m: how high the hills stand round about, in the eight directions the old map uses
L='/home/user/merrily/l3/'; hd=np.asarray(Image.open(L+'h.png').convert('RGB')).astype(float); G8=((hd[...,0]*256+hd[...,1])*.1)[::-1]
Z4=(Z0+(np.arange(640)+.5)*4); X4=(X0+(np.arange(384)+.5)*4); zz,xg=np.meshgrid(Z4,X4,indexing='ij'); H4=H.reshape(640,2,384,2).mean((1,3))
ex=np.zeros((640+200,384+200)); gz_,gx_=np.meshgrid(Z0+(np.arange(-100,740)+.5)*4,X0+(np.arange(-100,484)+.5)*4,indexing='ij'); ex=nd.map_coordinates(G8,[gz_/8-.5,gx_/8-.5],order=1); ex[100:740,100:484]=H4
out=[]; ed=np.minimum.reduce([ss(0,90,xg-X0),ss(0,90,X0+1536-xg),ss(0,90,zz-Z0),ss(0,90,Z0+2560-zz)]); old=[]
for f in 'abc':
    im=np.asarray(Image.open(L+'z'+f+'.png').convert('RGB')).astype(float); k=im.shape[0]; 
    for c in range(3): old.append(nd.map_coordinates(im[::-1,:,c],[zz/16000*k-.5,xg/16000*k-.5],order=1)/255*64)
jj,ii=np.meshgrid(np.arange(100,740),np.arange(100,484),indexing='ij')
for k in range(8):
    a=k*np.pi/4; m=np.zeros_like(H4)
    for t in np.unique(np.round(np.geomspace(2,99,34),1)): v=nd.map_coordinates(ex,[jj+np.sin(a)*t,ii+np.cos(a)*t],order=1); m=np.maximum(m,np.degrees(np.arctan((v-H4-1)/(t*4))))
    out.append(np.where(ed>0,old[k]+(np.maximum(old[k],m)-old[k])*ed,old[k]))
out.append(np.zeros_like(H4)); A=np.round(np.clip(np.stack(out)/64,0,1)*255).astype(np.uint8)
Image.fromarray(np.concatenate([np.stack([A[i],A[i+1],A[i+2]],-1) for i in (0,3,6)],0)).save(O+'cgd.png',optimize=True)
for f in ('cga.png','cgb.webp','cgc.webp','cgd.png'): print(f,os.path.getsize(O+f))
Q=P['Q']; np.savetxt('/tmp/w/crag/beck.txt',np.c_[Q,P['lev']][::6],fmt='%.1f'); print(P['falls'][:, -1].round(1))
