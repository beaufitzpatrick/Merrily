# the eyes, brow, nose and cheeks of Beau's own Arthur model, laid at full sharpness on the looks that carried a softer picture. usage: face.py LOOK
import sys,struct,json,io,os,numpy as np; from PIL import Image, ImageFilter; from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter as gf
Image.MAX_IMAGE_PIXELS=None; ART=os.environ.get('ART','/home/user/merrily/art/'); C='/tmp/w/hd/face.npz'
if not os.path.exists(C):
    b=open('/mnt/project-files/arthur 3d meshy.glb','rb').read(); cl=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+cl]); b0=20+cl+8
    def acc(i,n,dt): a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]; return np.frombuffer(b,dt,a['count']*n,b0+bv.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
    pr=j['meshes'][0]['primitives'][0]; P=acc(pr['attributes']['POSITION'],3,np.float32).astype(float); UV=acc(pr['attributes']['TEXCOORD_0'],2,np.float32).astype(float); I=acc(pr['indices'],1,np.uint32).reshape(-1,3).astype(int)
    bv=j['bufferViews'][4]; T=np.asarray(Image.open(io.BytesIO(b[b0+bv.get('byteOffset',0):b0+bv.get('byteOffset',0)+bv['byteLength']])).convert('RGB')).astype(np.float32); print('texture',T.shape); H,W=T.shape[:2]
    c=P[I].mean(1); I=I[(c[:,1]>.70)&(c[:,2]>.0)&(c[:,1]<.90)]; print('tris',len(I)); S=[];K=[]; ws=[(a/6,b_/6,(6-a-b_)/6) for a in range(7) for b_ in range(7-a)] if len(I)<200000 else [(1,0,0),(.33,.33,.34),(.5,.5,0),(0,.5,.5),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6)]
    for w in ws:
        S.append(sum(P[I[:,k]]*w[k] for k in range(3))); u=sum(UV[I[:,k]]*w[k] for k in range(3)); K.append(T[np.clip((u[:,1]*H).astype(int),0,H-1),np.clip((u[:,0]*W).astype(int),0,W-1)])
    np.savez(C,S=np.vstack(S).astype(np.float32),K=np.vstack(K).astype(np.uint8))
z=np.load(C); S=z['S'];K=z['K'].astype(np.float32); _,iu=np.unique(np.round(S*4000).astype(np.int64)@np.array([1,1<<20,1<<40]),return_index=True); S=S[iu];K=K[iu]; print('points',len(S),flush=True); kd=cKDTree(S,balanced_tree=False,compact_nodes=False); print('tree',flush=True); ss=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
nm=sys.argv[1]; im=np.asarray(Image.open(ART+f'arthur-{nm}-mesh.png').convert('RGB')).reshape(-1).tobytes(); n=struct.unpack('<I',im[:4])[0]; b=im[4:4+n]; hl=struct.unpack('<I',b[:4])[0]; m=json.loads(b[4:4+hl]); b0=4+hl; L=m['lod'][0]; nv=L['nv']; g=lambda k,dt,c,n_:np.frombuffer(b,dt,n_*c,b0+L['off'][k]).reshape(-1,c)
P=g(0,'<i2',3,nv)/32000.; BW=g(3,'u1',3,nv); T=g(4,'<u2',3,L['nt']).astype(int); X=g(5,'<i2',3,nv)/32000.; G=np.repeat(np.arange(len(L['tc'])),L['tc'])
A=np.asarray(Image.open(ART+f'arthur-{nm}-tex.webp').convert('RGB')).astype(np.float32); Ht,Wd=A.shape[:2]
def uv(X,g): d={3:X[:,0]*.314077+.111248,4:-X[:,0]*.314077+.333784,5:-X[:,2]*.314077+.526947,6:X[:,2]*.314077+.695249,7:X[:,0]*.314077+.888589,8:X[:,0]*.314077+.888589}[g]; v=X[:,1]*-.519963+.499703 if g<7 else X[:,2]*(.519963 if g==7 else -.519963)+(.138932 if g==7 else .409978); return np.stack([d*Wd,v*Ht],1)
pos=np.full((Ht,Wd,3),np.nan,np.float32); rad=np.zeros((Ht,Wd)); q=(BW[T][:,:,0]==1).all(1)&(P[T][:,:,2]>.0).all(1)&(P[T][:,:,1]>.71).all(1)&(P[T][:,:,1]<.90).all(1)
for g_ in range(3,9):
    U=uv(X,g_)
    for t in T[q&(G==g_)]:
        a=U[t]; x0,y0=np.floor(a.min(0)).astype(int)-1; x1,y1=np.ceil(a.max(0)).astype(int)+1
        if x1-x0>40 or y1-y0>40 or x0<0 or y0<0 or x1>=Wd or y1>=Ht: continue
        yy,xx=np.mgrid[y0:y1+1,x0:x1+1]; d=(a[1,0]-a[0,0])*(a[2,1]-a[0,1])-(a[1,1]-a[0,1])*(a[2,0]-a[0,0])
        if abs(d)<1e-9: continue
        px=xx+.5;py=yy+.5; v=((px-a[0,0])*(a[2,1]-a[0,1])-(py-a[0,1])*(a[2,0]-a[0,0]))/d; w=((a[1,0]-a[0,0])*(py-a[0,1])-(a[1,1]-a[0,1])*(px-a[0,0]))/d; u=1-v-w; k=(u>-.02)&(v>-.02)&(w>-.02); np_=(u[k][:,None]*P[t[0]]+v[k][:,None]*P[t[1]]+w[k][:,None]*P[t[2]]); r_=np.linalg.norm(np_-[0,.785,-.015],axis=1); Y_,X_=yy[k],xx[k]; o=~(rad[Y_,X_]>=r_); pos[Y_[o],X_[o]]=np_[o]; rad[Y_[o],X_[o]]=r_[o]
ok=~np.isnan(pos[...,0]); p=pos[ok]; d,i=kd.query(p,k=14); print(nm,'texels',ok.sum(),'distance',np.percentile(d[:,0],[50,90,99])); w=np.exp(-(d/6e-4)**2)+1e-6; w/=w.sum(1)[:,None]; N=np.zeros_like(A); N[ok]=(K[i]*w[...,None]).sum(1)
x,y,zz=pos[...,0],pos[...,1],pos[...,2]; f=np.zeros((Ht,Wd)); near=np.zeros((Ht,Wd)); near[ok]=ss(.0045,.0015,d[:,0])
top=.862 if nm!='x' else .85; r=np.nan_to_num(ss(.752,.768,y)*ss(top,top-.022,y)*ss(.028,.05,zz)*ss(.098,.084,abs(x)),nan=0); f=r*near
nose=np.nan_to_num(ss(.739,.746,y)*ss(.028,.020,abs(x))*ss(.128,.136,zz),nan=0)*near; f=np.maximum(f,nose); 
# only skin and eyes: hair of the model at the temples stays out
mx=N.max(2);mn=N.min(2)
f=gf(f,1.2)*ok; mk=(f>.5).astype(np.float32); bl=lambda I,s:np.stack([gf(I[...,c]*mk,s)/(gf(mk,s)+1e-4) for c in range(3)],-1); lo=bl(A,26); ln=bl(N,26); M=(A[mk>0]).mean(0)/(N[mk>0]).mean(0); gain=np.clip(lo/(ln+1),.6,1.7)**.75*M**.25
F=N*gain; hp=F-np.stack([gf(F[...,c],2.) for c in range(3)],-1); F=(F+hp*.25).clip(0,255); O=A*(1-f[...,None])+F*f[...,None]
Image.fromarray(O.clip(0,255).astype(np.uint8)).save(f'/tmp/w/hd/arthur-{nm}-tex.webp',quality=86 if nm=='suit' else 79,method=6); print(os.path.getsize(f'/tmp/w/hd/arthur-{nm}-tex.webp'),os.path.getsize(ART+f'arthur-{nm}-tex.webp'))
yy,xx=np.where(mk>0); print(xx.min(),xx.max(),yy.min(),yy.max()); s=(slice(max(0,yy.min()-60),yy.max()+80),slice(max(0,xx.min()-60),xx.max()+60)); Image.fromarray(np.vstack([A[s],O[s]]).clip(0,255).astype(np.uint8)).save(f'/tmp/w/hd/p_{nm}.png')
x0=(xx.min()-8)//4*4; y0=(yy.min()-8)//4*4; x1=(xx.max()+12)//4*4; y1=(yy.max()+12)//4*4; np.savez(f'/tmp/w/hd/crop_{nm}.npz',c=O[y0:y1,x0:x1].clip(0,255).astype(np.uint8),at=[x0,y0,Wd,Ht])
