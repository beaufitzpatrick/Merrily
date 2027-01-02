import sys; sys.path.insert(0,'/tmp/w/s'); from build import *; import cv2; from PIL import Image
from scipy.interpolate import RBFInterpolator
Wd,Ht=3566,2154; SC=1120.
rng=np.random.default_rng(5)
G4,B4,L4,R4,T4,D4=3,4,5,6,7,8
VM={3:((1,0,0),.314077,.111248),4:((-1,0,0),.314077,.333784),5:((0,0,-1),.314077,.526947),6:((0,0,1),.314077,.695249)}
def px(view,P):
    if view<7: a,k,o=VM[view]; return np.stack([(P@np.array(a,float)*k+o)*Wd,(.499703-.519963*P[:,1])*Ht],1)
    if view==7: return np.stack([(P[:,0]*.314077+.888589)*Wd,(P[:,2]*.519963+.138932)*Ht],1)
    return np.stack([(P[:,0]*.314077+.888589)*Wd,(-P[:,2]*.519963+.409978)*Ht],1)
def srgb(c): return c
def fbm(h,w,sigs,seed): return sum(noise((h,w),s,seed+i)*a for i,(s,a) in enumerate(sigs))
def wool(h,w,seed,base=(62,61,62.5)):
    # charcoal flannel: fine twill with pale and dark flecks
    y,x=np.mgrid[0:h,0:w]; tw=np.sin((x+y)*2*np.pi/5.)*3.2; f=rng.standard_normal((h,w)); fl=gaussian_filter(f,(.5,1.1)); fl/=fl.std(); a=noise((h,w),.6,seed)*4.2+tw+fl*3.5+noise((h,w),14,seed+1)*2.2
    sp=(rng.random((h,w))<.012)*gaussian_filter(rng.random((h,w)),.4)*46; return np.array(base,float)+(a+gaussian_filter(sp,.6)*1.5)[...,None]*np.array([1,1,1.02])
def occl(P,T,nd=72):   # share of the sky each point sees
    N=normals(P,T); acc=np.zeros(len(P)); tot=np.zeros(len(P)); ga=np.pi*(3-5**.5)
    for i in range(nd):
        y=1-(i+.5)/nd*1.75; r=np.sqrt(1-y*y); d=np.array([np.cos(ga*i)*r,y,np.sin(ga*i)*r]); yaw=np.arctan2(d[0],d[2]); c,s=np.cos(yaw),np.sin(yaw); x=P[:,0]*c-P[:,2]*s; z=P[:,0]*s+P[:,2]*c; pt=np.arcsin(np.clip(d[1],-1,1)); cp,sp=np.cos(pt),np.sin(pt); yy=P[:,1]*cp-z*sp; zz=P[:,1]*sp+z*cp
        S=420; H=900; W=560; Q=np.stack([x*S+W/2,H/2-yy*S,zz],1); zb,_,_=rast(Q,T.astype(np.int64),H,W)
        v=N@d; ix=np.clip(Q[:,0].astype(int),0,W-1); iy=np.clip(Q[:,1].astype(int),0,H-1); vis=zz>zb[iy,ix]-.012; w=np.maximum(v,0); acc+=w*vis; tot+=w
    return acc/(tot+1e-6)
# ---- photographs ----
A='/home/user/merrily/art/'; RF='/mnt/project-files/reference/'
rd=lambda p:np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def warp(img,src,dst,x0,y0,w,h,sm_=0.):   # dst (2x atlas px) -> src
    f=RBFInterpolator(np.array(dst,float)*2,np.array(src,float),kernel='thin_plate_spline',smoothing=sm_); gy,gx=np.mgrid[y0:y0+h:4,x0:x0+w:4]; q=f(np.stack([gx.ravel(),gy.ravel()],1)).reshape(gx.shape+(2,)).astype(np.float32); q=cv2.resize(q,(w,h),interpolation=cv2.INTER_LINEAR); return cv2.remap(img,q[...,0],q[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
def tone(im,m,mean,sd=None):
    x=im.reshape(-1,3)[m.ravel()]; mu=x.mean(0); g=np.array(mean)/mu; return (im*g).clip(0,255)
def photos():
    F=rd(RF+'arthur/arthur-earlier.png'); S=rd(A+'skipton-merrily.jpg'); V=rd(A+'vest.jpg')
    F=255*(F/255)**.80
    fs=[(798,270),(876,264),(838,312),(838,326),(812,312),(866,308),(840,355),(802,362),(884,360),(842,418),(775,385),(918,385),(790,250),(882,248),(838,180),(752,260),(925,262),(838,255),(800,292),(880,288),(840,130),(705,250),(985,250),(780,150),(905,150),(730,340),(950,340)]
    fd=[(169,92),(218,90),(194,112),(194,118),(177,111),(210,110),(196,135.3),(172,139),(220,138.5),(197,163),(154,150),(240,150),(165,81),(222,79),(196,53),(146,88),(245,88),(194,82),(169,104),(219,102),(197,10),(118,88),(276,88),(160,20),(234,20),(132,138),(262,138)]
    front=warp(F,fs,fd,150*0+180,0,460,412)      # x 180..640
    ss_=[(385,145),(362,125),(380,108),(299,125),(298,104),(301,147),(362,150),(352,166),(359,170),(353,186),(300,185),(384,78),(345,92),(320,20),(247,60),(262,137),(382,95)]
    sd=[(1328,112),(1292,92),(1307,80),(1226,118),(1225,104),(1234,137),(1302,116),(1296,137),(1315,135.5),(1311,150),(1246,162),(1304,55),(1262,82),(1225,8),(1142,66),(1166,146),(1307,68)]
    right=warp(S,ss_,sd,2160,0,540,412,2.)
    # the back of his head, from the picture with the vest
    bs=[(10,20),(560,20),(290,20),(20,430),(520,300),(290,430),(290,220)]; bd=[(130,8),(270,8),(200,4),(132,142),(272,140),(200,146),(200,75)]
    return front,right,V
def build(l,atlas=None):
    K,parts=assemble(l); P=[K['P']];T=[K['T']];B=[K['BW']];off=[0];o=len(K['P'])
    for p in parts: off.append(o); P.append(p['P']);T.append(p['T']+o);B.append(p['bw']);o+=len(p['P'])
    P=np.vstack(P);T=np.vstack(T);B=np.vstack(B); return K,parts,off,P,T,B
CH={ # chart x,y,w,h and the view whose map reaches it
 'jacket':(2,414,1056,606,3),'sleeve0':(1064,414,436,606,3),'sleeve1':(1508,414,436,606,4),'leg0':(1952,414,406,606,5),'leg1':(2364,414,410,606,5),
 'shirt':(2800,1196,240,300,6),'tie':(3050,1196,110,420,6),'lapel':(3170,1196,180,420,6),'lapel2':(3360,1196,180,420,6),'collar':(2800,1506,110,500,6),'scollar':(2920,1506,90,420,6),'flap':(3020,1630,200,70,6),'flap2':(3240,1630,200,70,6),'welt':(3020,1710,200,40,6),
 'head':(2,2,1400,408,3),
 'neck':(3020,1760,520,230,6),'cuff':(2800,2020,200,40,6),'button':(3010,2020,30,30,6),'plain':(3050,2000,480,140,6)}

def fillout(img,poly,feather=6):   # beyond the head, mirror the hair and skin outwards so no background shows
    h,w=img.shape[:2]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(poly,np.int32)],1); from scipy.ndimage import distance_transform_edt as edt
    _,ix=edt(m==0,return_indices=True); y,x=np.mgrid[0:h,0:w]; yy=np.clip(2*ix[0]-y,0,h-1); xx=np.clip(2*ix[1]-x,0,w-1)
    for _ in range(3): bad=m[yy,xx]==0; yy=np.where(bad,(yy+ix[0]*1)//2,yy); xx=np.where(bad,(xx+ix[1])//2,xx)
    bad=m[yy,xx]==0; yy=np.where(bad,ix[0],yy); xx=np.where(bad,ix[1],xx); return np.where(m[...,None]>0,img,img[yy,xx])
def silver(img,skin,hair=(196,192,186)):   # even up the two photographs: same skin, same silver hair
    b=cv2.GaussianBlur(img,(0,0),4); sat=(b.max(2)-b.min(2))/(b.max(2)+1); k=ss(.36,.24,sat); sk=(sat>.36)&(b.max(2)>110); hr=(sat<.22)&(b.max(2)>120)
    gs=np.array(skin)/img[sk].mean(0); gh=np.array(hair)/img[hr].mean(0); a=img*gs; g=img.mean(2,keepdims=True); c=(img*.35+g*.65); c=c*(np.array(hair)/c[hr].mean(0)); return (a*(1-k[...,None])+c*k[...,None]).clip(0,255)
def sharp(i,s=1.2,a=.6): return (i+(i-cv2.GaussianBlur(i,(0,0),s))*a).clip(0,255)
def dupseam(P,T,uv,wrapu):   # split the triangles that cross from one side of a cloth picture to the other
    u=uv[0].copy(); v=uv[1]; src=np.arange(len(u)); 
    if not wrapu: return T,u,v,src
    T=T.copy(); f=(u[T].max(1)-u[T].min(1))>.5; ids={}; U=list(u);Vv=list(v);S_=list(src)
    for i in np.where(f)[0]:
        for k in range(3):
            q=T[i,k]
            if u[q]<.5:
                if q not in ids: ids[q]=len(U); U.append(u[q]+1); Vv.append(v[q]); S_.append(q)
                T[i,k]=ids[q]
    return T,np.array(U),np.array(Vv),np.array(S_)
SKIN=(206,152,126); WOOL=(63,62,63)
lin=lambda c:np.clip(c/255.,0,1)**2.2*.92
def charts(parts,off,ao,At):
    """paint each cloth part into its own rectangle; returns per part (T,uvpx,src,view)"""
    out=[]; seen={}
    for p,o in zip(parts,off[1:]):
        nm=p['name']; seen[nm]=seen.get(nm,0)+1; key=nm+('2' if seen[nm]==2 and nm+'2' in CH else ''); n=len(p['P']); a=ao[o:o+n]
        if nm=='neck': nc=48 if n==26*48 else 14; nr=n//nc; p['uv']=(np.tile(np.arange(nc)/nc,nr),np.repeat(np.arange(nr)/(nr-1),nc))
        if key not in CH or p['uv'] is None: out.append(None); continue
        x,y,w,h,vw=CH[key]; wrapu=nm in('jacket','sleeve0','sleeve1','leg0','leg1','neck'); T,u,v,src=dupseam(p['P'],p['T'],p['uv'],wrapu); m=3; U=np.stack([x+m+u*(w-2*m),y+m+np.clip(v,0,1)*(h-2*m)],1); out.append((T,U,src,vw))
        if At is None: continue
        Q=np.stack([U[:,0]-x,U[:,1]-y,np.zeros(len(U))],1); zb,t,bc=rast(Q,T.astype(np.int64),h,w); A_=np.where(t>=0,(a[src][T[t]]*bc).sum(2),np.nan); ok=t>=0
        from scipy.ndimage import distance_transform_edt as edt; ix=edt(~ok,return_distances=False,return_indices=True); A_=A_[ix[0],ix[1]]; A_=gaussian_filter(A_,1.); X,Y=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h)); fl=.30; ln=lambda d,s:np.exp(-(d/s)**2)
        if VEST and nm in('jacket','lapel'):
            Pq=p['P'][src] if len(src)!=n else p['P']; pos=(Pq[T[t]]*bc[...,None]).sum(2); pos=pos[ix[0],ix[1]]; F_,B_=tartan()
            if nm=='jacket':
                d=np.hypot(*(np.diff(pos[...,k],axis=1,prepend=pos[:,:1,k]) for k in (0,2))); d=np.minimum(d,.01); s=np.cumsum(d,1); L=s[:,-1:]; jf=np.argmin(np.abs(pos[...,0])+(pos[...,2]<0)*9,1); s0=np.take_along_axis(s,jf[:,None],1); a_=s-s0; a_=(a_+L/2)%L-L/2; fr=abs(a_)<L*.25; sb=np.sign(a_)*(L/2-abs(a_)); u=np.where(fr,a_*.314077+.111248,-sb*-.314077*1.+0); u=np.where(fr,u,-sb*.314077+.333784)
            else: u=pos[...,0]*.314077+.111248; fr=np.ones(u.shape,bool)
            ys=((.499703-.519963*pos[...,1])*Ht).clip(0,1118); ys=np.where(ys>1008,2016-ys,ys); smp_=lambda im:cv2.remap(im.astype(np.float32),(u*Wd).astype(np.float32)-.5,ys.astype(np.float32)-.5,cv2.INTER_LINEAR); c=np.where(fr[...,None],smp_(F_),smp_(B_)); fl=.62
            if nm=='lapel': c=c*.80*(1-.25*ln(np.minimum(np.minimum(X,1-X)*w,np.minimum(Y,1-Y)*h)-7,1.6))[...,None]
        elif MID and nm[:-1]=='sleeve': c=np.array([206,196,178.])+(noise((h,w),.7,31)*3+noise((h,w),(12,3),32)*3-9*(np.sin(np.arange(w)*2*np.pi/9)[None]>.8))[...,None]; c*=(1-.35*ln(Y-.86,.006))[...,None]; fl=.5
        elif nm in('jacket','sleeve0','sleeve1','leg0','leg1','lapel','collar','flap','welt'):
            c=wool(h,w,len(out)*7+3); fl=.42
            if nm=='jacket': c*=(1-.35*ln(X-.0,.0016)-.35*ln(X-1,.0016)-.22*ln(X-.235,.0014)-.22*ln(X-.765,.0014))[...,None]; c*=(1-.12*ln(Y-.985,.0035))[...,None]
            if nm[:-1]=='sleeve': c*=(1-.25*ln(X-.62,.003)-.14*ln(Y-.978,.003))[...,None]
            if nm[:-1]=='leg': c*=(1+.16*ln(X-0,.006)+.16*ln(X-1,.006)+.12*ln(X-.5,.006)-.25*ln(X-.27,.003)-.2*ln(X-.74,.003)-.2*ln(Y-.945,.0025))[...,None]
            if nm in('lapel','flap'): c*=(1-.14*ln(np.minimum(np.minimum(X,1-X)*w,np.minimum(Y,1-Y)*h)-6,1.))[...,None]
        elif nm in('shirt','scollar'):
            c=np.array([208,198,181.] if VEST else [214,209,200.])+(noise((h,w),.7,31)*2.2+noise((h,w),(12,3),32)*3)[...,None]
            if nm=='shirt': c*=(1-.10*ln(abs(X-.5)-.10,.006))[...,None]
        elif nm=='tie':
            yy,xx=np.mgrid[0:h,0:w]; d=np.sin((xx+yy)*2*np.pi/4); st=(np.sin((xx*1.-yy)*2*np.pi/34)>.86); c=np.array([80,21,30.])*(1+.10*d+.08*noise((h,w),.6,33))[...,None]; c=np.where(st[...,None],c*np.array([1.35,1.5,1.35]),c)
        else:   # the throat
            c=np.array(SKIN)*(.90+.028*noise((h,w),1.0,34)+.03*noise((h,w),(16,5),35)+.02*noise((h,w),(3,1.2),36))[...,None]; cord=ln(abs(np.minimum(X,1-X)-.085)-.0,.012)*.12-ln(X,.02)*.10-ln(X-1,.02)*.10; c*=(1+cord)[...,None]; c*=(1-ss(.62,.95,Y)[...,None]*np.array([.12,.17,.18])); fl=.45
        At[y:y+h,x:x+w]=c*(fl+(1-fl)*np.clip(A_*1.08,0,1))[...,None]
    return out
PER=None
def tartan():   # Beau's waistcoat, unrolled: front and back sheets with the scarf, straps and folds filled from the same check
    global PER
    if PER is not None: return PER
    from scipy.ndimage import distance_transform_edt as edt
    src=cv2.resize(np.asarray(Image.open(A+'arthur-tex.webp').convert('RGB')).astype(np.float32),(Wd,Ht),interpolation=cv2.INTER_CUBIC).clip(0,255); H_=1120
    def poly(p,sh=0): m=np.zeros((H_,Wd),np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)*2],1); return cv2.erode(m,np.ones((9,9),np.uint8))>0 if sh else m>0
    fv=poly([(100,224),(125,224),(160,254),(180,266),(203,302),(224,266),(254,248),(292,216),(300,228),(304,320),(299,420),(314,512),(250,509),(205,538),(165,509),(92,512),(104,420),(100,320)],1); bv=poly([(568,252),(600,243),(650,236),(690,220),(698,230),(697,330),(688,420),(701,512),(474,512),(490,425),(495,385),(499,330),(522,288)],1)
    fc=fv&~poly([(232,270),(294,270),(294,306),(232,306)])&~poly([(188,240),(220,240),(220,545),(188,545)])&~poly([(90,430),(160,430),(160,470),(90,470)])&~poly([(246,430),(318,430),(318,470),(246,470)]); bc_=bv&~poly([(496,262),(692,262),(692,366),(496,366)])&~poly([(514,444),(672,444),(672,488),(514,488)])
    g=src[:H_].mean(2)-cv2.GaussianBlur(src[:H_].mean(2),(0,0),60); best=None
    def score(m,dx,dy):
        if dy<0: dx,dy=-dx,-dy
        a=g[:H_-dy,max(0,-dx):Wd-max(0,dx)]; b=g[dy:,max(0,dx):Wd-max(0,-dx)]; ma=m[:H_-dy,max(0,-dx):Wd-max(0,dx)]&m[dy:,max(0,dx):Wd-max(0,-dx)]; return -9 if ma.sum()<6000 else np.corrcoef(a[ma],b[ma])[0,1]
    out=[]
    for v,c in ((fv,fc),(bv,bc_)):
        sc=sorted(((score(c,dx,dy),dx,dy) for dy in range(0,260,6) for dx in range(-150,151,6) if dx*dx+dy*dy>70*70),reverse=True); B_=[]
        for q in sc:
            if q[0]<.12 or len(B_)>=6: break
            if all(np.hypot(q[1]-r[1],q[2]-r[2])>30 for r in B_): B_.append(q)
        print('check',[(round(q[0],2),q[1],q[2]) for q in B_])
        L=[(B_[0][1],B_[0][2])]; q=max(((score(c,dx,dy),dx,dy) for dy in range(-120,121,6) for dx in range(48,130,6)),default=None); L.append((q[1],q[2])); print('lattice',L,q[0]); sh=sorted({(a*L[0][0]+b*L[min(1,len(L)-1)][0],a*L[0][1]+b*L[min(1,len(L)-1)][1]) for a in range(-9,10) for b in range(-6,7)},key=lambda t:t[0]**2+t[1]**2)
        im=src[:H_].copy(); ok=v.copy(); yy,xx=np.mgrid[0:H_,0:Wd]
        lo_=cv2.GaussianBlur(np.where(c[...,None],src[:H_],0),(0,0),50)/(cv2.GaussianBlur(c.astype(np.float32),(0,0),50)[...,None]+1e-4); mean=src[:H_][c].mean(0)
        for dx,dy in sh:
            y=yy+dy; x=xx+dx; k=~ok&(y>=0)&(y<H_)&(x>=0)&(x<Wd); k[k]=c[y[k],x[k]]
            if k.any(): im[k]=(src[:H_][y[k],x[k]]*(mean/(lo_[y[k],x[k]]+1))).clip(0,255) ; ok|=k
        out.append(im)
    PER=out; return out
def headgroups(P,N,T):
    n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; n=n*.35+N[T].mean(1)*.65
    s=np.stack([n[:,2]*1.12,-n[:,2]*1.02,n[:,0],-n[:,0],n[:,1]*.86],1); return 3+np.argmax(s,1)
HC=np.array([0,.785,-.015])
def sph(P): d=P-HC; r=np.linalg.norm(d,axis=1); return np.arctan2(d[:,0],d[:,2])/(2*np.pi)+.5,np.arccos(np.clip(d[:,1]/(r+1e-9),-1,1))/np.pi,r
def headuv(P,T):   # one picture wrapped round the head, so that front, sides and back run into each other
    u,v,r_=sph(P); T2,U,V_,src=dupseam(P,T,(u,v),True); return T2,np.minimum(U,1.045),V_,src,r_
def headpaint(At,tiles,P,T,hf,bf=None):
    x,y,w,h,_=CH['head']; T2,U,V_,src,r_=headuv(P,T); Q=np.stack([U*w,V_*h,r_[src]],1); zb,t,bc=rast(Q,T2.astype(np.int64),h,w); ok=t>=0; pos=(P[src][T2[t]]*bc[...,None]).sum(2)
    from scipy.ndimage import distance_transform_edt as edt; ix=edt(~ok,return_distances=False,return_indices=True); pos=pos[ix[0],ix[1]]
    F=np.concatenate([tiles],0); smp=lambda q:cv2.remap(tiles.astype(np.float32),q[...,0].astype(np.float32)-.5,q[...,1].astype(np.float32)-.5,cv2.INTER_LINEAR)
    f=pos.reshape(-1,3); im={k:smp(px(k,f).reshape(h,w,2)) for k in (3,4,5,6,7)}
    th=((np.arange(w)+.5)/w-.5)*360; ph=(np.arange(h)+.5)/h*180; TH,PH=np.meshgrid(th,ph); a=abs(TH); fe=54.+0*a; lo=ss(96,120,PH); wf=1-ss(44-6*lo,66-6*lo,a); wb=ss(126,150,a); wt=ss(44,24,PH)*(1-ss(70,40,a)*.65); ws=1-wf-wb
    c=im[3]*wf[...,None]+im[4]*wb[...,None]+np.where((TH>0)[...,None],im[5],im[6])*ws[...,None]; c=c*(1-wt[...,None])+im[7]*wt[...,None]; fl=(hf[src][T2[t]]*bc).sum(2)[ix[0],ix[1]]; fl=gaussian_filter(ss(.35,.65,fl),1.2)[...,None]
    if bf is not None: b2=(bf[src][T2[t]]*bc).sum(2)[ix[0],ix[1]]; b2=gaussian_filter(ss(.25,.75,b2),2.2)*((.34+.16*noise((h,w),.8,91)) if LOOK=='stub' else (.80+.10*noise((h,w),1.2,91))).clip(0,1); g3=c.mean(2,keepdims=True); hrs=noise((h,w),(2.2,.6),92)[...,None]*13+noise((h,w),(.6,1.6),93)[...,None]*8; c=c*(1-b2[...,None])+((176+(g3-g3.mean())*.35+hrs)*np.array([1.02,1,.965]))*b2[...,None]
    b_=cv2.GaussianBlur(c,(0,0),3); sa=ss(.20,.40,(b_.max(2)-b_.min(2))/(b_.max(2)+1))[...,None]; g_=c.mean(2,keepdims=True); g_=g_*(1-sa)+(95+g_*.62)*sa; c=c*(1-fl)+g_*np.array([1.015,1.,.968])*fl; At[y:y+h,x:x+w]=c; ex=min(70,Wd-x-w); At[y:y+h,x+w:x+w+ex]=c[:,:ex]
def pack(l,At,V=None):
    K,parts,off,P,T,B=build(l)
    if BERET: return dict(P=P,N=normals(P,T),C=(K['C']/.92).clip(0,1)**(1/2.2)*255 ,B=B,X=K['P0'],T=T,tc=[int((K['g']==i).sum()) for i in range(10)])
    ao=occl(P,T); N=normals(P,T); ch=charts(parts,off,ao,At)
    oP=[];oN=[];oC=[];oB=[];oX=[];oT=[];oG=[]; tot=0
    def put(p,n,c,b,x,t,g):
        nonlocal tot; oP.append(p);oN.append(n);oC.append(c);oB.append(b);oX.append(x);oT.append(t+tot);oG.append(g);tot+=len(p)
    # kept parts
    nk=len(K['P']); kP,kB,kT=K['P'],K['BW'][:,0],K['T']; g=K['g'].copy(); a=ao[:nk]; c=(K['C']/.92).clip(0,1)**(1/2.2)*255; hd=(kB==1); w=K['w']
    if SCARF: rs=(c[:,0]>c[:,2]*1.45)&(c.max(1)<165)&(K['P0'][:,1]<.70); hd=hd&~rs&(K['P0'][:,1]>.60)
    c0=c.copy(); c=np.where((hd&(w>.25))[:,None],np.array(SKIN)*(.45+.55*a[:,None]),c); lum=c.mean(1,keepdims=True); hair=hd&(w<=.25)&((c.max(1)-c.min(1))/(c.max(1)+1)<.2)&(c.max(1)>120); c=np.where(hair[:,None],lum*.9,c)
    cloth=(kB==0)|((kB>=6)&(kB<=9))|((kB>=10)&(kB<=11)&(K['P0'][:,1]>-.76)); boot=(kB>=10)&(kB<=11)&~cloth; c=np.where(cloth[:,None],np.array(WOOL)*((.64+.34*a[:,None]) if MID else (.42+.58*a[:,None])),c); c=np.where(boot[:,None],lum*np.array([.50,.38,.33]),c)
    if VEST or SCARF: c=np.where(hd[:,None],c,c0); cloth=boot=np.zeros(len(hd),bool)
    ht=hd[kT].all(1); g=np.where(cloth[kT].any(1),0,g); g=g if VEST or SCARF else np.where((g==7)&(kP[kT][:,:,1].max(1)<-.5),0,g); g=np.where(hd[kT].any(1)&~ht,0,g)
    X=np.where(hd[:,None],kP,K['P0']); put(kP,N[:nk],c,K['BW'],X,kT[~ht],g[~ht]); hp=[p for p in parts if p['name']=='hair'][0]; ho=off[1+[p['name'] for p in parts].index('hair')]; HP=np.vstack([kP,hp['P']]); HT=np.vstack([kT[ht],hp['T']+nk]); HN=np.vstack([N[:nk],N[ho:ho+len(hp['P'])]])
    if At is not None: headpaint(At,PT if SCARF else At.copy(),HP,HT,np.r_[(hair&hd).astype(float),np.ones(len(hp['P']))],np.r_[(hd&(w>.12)&(((K['C']/.92).clip(0,1)**(1/2.2)).min(1)>.52)&(sat_((K['C']/.92).clip(0,1)**(1/2.2))<.27)).astype(float),np.zeros(len(hp['P']))] if LOOK!='suit' else None)
    t,U,Vv,src,_=headuv(HP,HT); x0,y0,w0,h0,vw=CH['head']; u=(x0+U*w0)/Wd; v=(y0+Vv*h0)/Ht; x=np.zeros((len(u),3)); ax_=2 if SCARF else 0; x[:,ax_]=(u-(.695249 if SCARF else .111248))/.314077; x[:,1]=(.499703-v)/.519963; u_=x[:,ax_]; assert u_.max()<1.022,u_.max(); put(HP[src],HN[src],np.tile(np.array(SKIN,float),(len(src),1)),np.tile([1.,1,255],(len(src),1)),x,t,np.full(len(t),6 if SCARF else 3))
    for p,o,q in zip(parts,off[1:],ch):
        n=len(p['P']); nn=N[o:o+n]; a=ao[o:o+n]; nm=p['name']
        if q is None:
            if nm=='hair': continue
            else: put(p['P'],nn,np.tile({'cuff':[214,209,200.],'button':[38,30,27.]}[nm],(n,1))*(.5+.5*a[:,None]),p['bw'],p['P'],p['T'],np.zeros(len(p['T']),int))
        else:
            t,U,src,vw=q; u=U[:,0]/Wd; v=U[:,1]/Ht; ax,k,b=VM[vw]; r=(u-b)/k; x=np.zeros((len(u),3)); i=int(np.argmax(np.abs(ax))); x[:,i]=r*ax[i]; x[:,1]=(.499703-v)/.519963; assert abs(x).max()<1.023,(nm,abs(x).max()); put(p['P'][src],nn[src],np.tile(np.array(WOOL,float),(len(src),1)),p['bw'][src],x,t,np.full(len(t),vw))
    P,N,C,B,X,T,G=[np.concatenate(z) for z in (oP,oN,oC,oB,oX,oT,oG)]; o=np.argsort(G,kind='stable'); T=T[o]; G=G[o]
    # drop the points nothing uses
    us=np.zeros(len(P),bool); us[T]=True; re=np.cumsum(us)-1; return dict(P=P[us],N=N[us],C=C[us],B=B[us],X=X[us],T=re[T],tc=[int((G==i).sum()) for i in range(10)])
def atlas():
    At=np.asarray(Image.open(A+'arthur-tex.webp').convert('RGB')).astype(np.float32); At=cv2.GaussianBlur(At,(0,0),.7); At=cv2.resize(At,(Wd,Ht),interpolation=cv2.INTER_CUBIC).clip(0,255)
    by=int((.499703+.519963*.775)*Ht); b=At[by:,:2796]; g=b.mean(2,keepdims=True); cane=((b[...,0]-b[...,2])>70)&(b[...,0]>120)
    cx=np.zeros(b.shape[:2],bool)
    for x0,x1 in ((0,150),(1420,1560),(1590,1730),(2640,2796)): cx[:,x0:x1]=True
    if LOOK=='suit': At[by:,:2796]=np.where(cx[...,None],b,g*np.array([.62,.46,.40])*1.05)
    front,right,V=photos()
    fp=[(75,95),(112,52),(165,28),(230,22),(288,38),(326,75),(342,130),(350,190),(340,232),(325,272),(300,292),(272,318),(210,326),(150,320),(115,292),(85,266),(62,212),(60,150)]
    rp=[(180,48),(240,24),(320,20),(398,38),(442,68),(462,96),(468,165),(480,190),(496,235),(472,290),(462,314),(420,328),(380,334),(320,326),(240,306),(155,288),(118,262),(94,205),(110,142),(140,92)]
    F=silver(fillout(front,fp),SKIN); R=silver(fillout(right,rp),SKIN)
    At[0:412,180:640]=F; Lf=R[:,::-1]; At[0:412,1658:2198]=Lf[:,:540]; At[0:412,2200:2700]=R[:,40:540]
    # the back and the crown
    hv=silver(sharp(V[0:430,0:520],3.,1.6),SKIN)
    def hairpic(w,h,sx,sy,flip,seed):
        gy,gx=np.mgrid[0:h,0:w].astype(np.float32); u=20+gx/w*sx+noise((h,w),40,seed).astype(np.float32)*10; v=8+gy/h*sy+noise((h,w),40,seed+1).astype(np.float32)*10
        if flip: u=20+sx-(u-20)
        g=cv2.remap(hv,u.astype(np.float32),v.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); m=g.mean(2,keepdims=True); lo=cv2.GaussianBlur(m[...,0],(0,0),30)[...,None]; m=m-lo*.6+190*.6-6; m=(m-m.mean())*1.25+178; st=noise((h,w),(5,.7),seed+3)[...,None]*3; return (m+st)*np.array([1.012,1.,.972])
    At[0:412,980:1410]=hairpic(430,412,690,520,False,51); hp7=hairpic(420,480,640,640,True,57); gy,gx=np.mgrid[80:560,2960:3380]; k7=ss(1.12,1.0,np.hypot((gx-3168.6)/145,(gy-266)/170))[...,None] if LOOK!='suit' else 1; At[80:560,2960:3380]=At[80:560,2960:3380]*(1-k7)+hp7*k7
    return At.clip(0,255)
if MID:
    for k_,v_ in list(CH.items()):
        if v_[1]==414: CH[k_]=(v_[0],414,v_[2],452,v_[4])
if SCARF: CH['head']=(2796,1186,724,940,6)   # his scarf and shoulders keep their own picture, so the head goes in the empty corner
NM=LOOK
def main():
    global PT; PT=At=atlas()
    if SCARF or BERET: At=np.asarray(Image.open(A+'arthur-tex.webp').convert('RGB')).astype(np.float32); At=cv2.resize(At,(Wd,Ht),interpolation=cv2.INTER_CUBIC).clip(0,255)
    m0=pack(0,At); m1=pack(1,None); Image.fromarray(At.clip(0,255).astype(np.uint8)).save('/tmp/w/'+NM+'.png'); import pickle; pickle.dump((m0,m1),open('/tmp/w/'+NM+'.pkl','wb'))
    for m in (m0,m1): print(len(m['P']),len(m['T']),m['tc'])
def write():
    import pickle,struct; ms=pickle.load(open('/tmp/w/'+NM+'.pkl','rb')); j=json.load(open('/tmp/w/a/J.json')); blob=b''; meta=dict(J=j['J'],k=j['k'],dz=j['dz'],aAdd=j['aAdd'],lod=[])
    for m in ms:
        nv=len(m['P']); assert nv<65536; q=lambda a:np.round(a*32000).clip(-32767,32767).astype('<i2').tobytes()
        parts=[q(m['P']),np.round(m['N']*127).astype('i1').tobytes(),np.clip(m['C'],0,255).astype('u1').tobytes(),np.round(m['B']).astype('u1').tobytes(),m['T'].astype('<u2').tobytes(),q(m['X'])]; off=[]
        for x in parts:
            while len(blob)%2: blob+=b'\0'
            off.append(len(blob)); blob+=x
        meta['lod'].append(dict(nv=nv,nt=len(m['T']),tc=m['tc'],off=off))
    h=json.dumps(meta,separators=(',',':')).encode(); h+=b' '*((-len(h)-4)%4); body=struct.pack('<I',len(h))+h+blob; raw=struct.pack('<I',len(body))+body; w=1024; hh=int(np.ceil(len(raw)/3/w)); raw+=b'\0'*(w*hh*3-len(raw))
    Image.fromarray(np.frombuffer(raw,np.uint8).reshape(hh,w,3)).save('/tmp/w/arthur-'+NM+'-mesh.png',optimize=True); Image.open('/tmp/w/'+NM+'.png').save('/tmp/w/arthur-'+NM+'-tex.webp',quality=88 if LOOK=='suit' else 80,method=5)
    import os; print(os.path.getsize('/tmp/w/arthur-'+NM+'-mesh.png'),os.path.getsize('/tmp/w/arthur-'+NM+'-tex.webp'))
def uvw(X,g):
    d={3:X[:,0]*.314077+.111248,4:-X[:,0]*.314077+.333784,5:-X[:,2]*.314077+.526947,6:X[:,2]*.314077+.695249,7:X[:,0]*.314077+.888589,8:X[:,0]*.314077+.888589}[g]; v=X[:,1]*-.519963+.499703 if g<7 else X[:,2]*(.519963 if g==7 else -.519963)+(.138932 if g==7 else .409978); return np.stack([d*Wd,v*Ht],1)
def show(m,At,yaw,S,W,H,cy,cx=0,pitch=0,expo=1.0):
    P,T,N,C,X=m['P'],m['T'],m['N'],m['C'],m['X']; zb,t,bc=view(P,T,yaw,S,W,H,cy,cx,pitch); ok=t>=0; G=np.repeat(np.arange(10),m['tc']); tt=T[t]; col=(C[tt]*bc[...,None]).sum(2)
    for g in range(3,9):
        q=ok&(G[t]==g)
        if not q.any(): continue
        U=(uvw(X,g)[tt[q]]*bc[q][...,None]).sum(1).astype(np.float32); s=cv2.remap(At.astype(np.float32),U[None,:,0]-.5,U[None,:,1]-.5,cv2.INTER_LINEAR)[0] if len(U)<32000 else np.concatenate([cv2.remap(At.astype(np.float32),u[None,:,0]-.5,u[None,:,1]-.5,cv2.INTER_LINEAR)[0] for u in np.array_split(U,len(U)//30000+1)]); col[q]=s
    n=(N[tt]*bc[...,None]).sum(2); n/=np.linalg.norm(n,axis=2)[...,None]+1e-9; Vd=np.array([np.sin(yaw),0,np.cos(yaw)]); n=np.where((n@Vd)[...,None]<0,-n,n); L=np.array([np.sin(yaw+.7)*.62,.6,np.cos(yaw+.7)*.62]); L/=np.linalg.norm(L); l=np.clip(n@L,0,1)*.85+.38+.12*n[...,1]
    o=((col/255)**2.2*l[...,None]*expo*1.15); o[~ok]=[.18,.2,.19]; return ((o.clip(0,1)**(1/2.2))*255).astype(np.uint8)
def sheet():
    import pickle; m0,m1=pickle.load(open('/tmp/w/'+NM+'.pkl','rb')); At=np.asarray(Image.open('/tmp/w/'+NM+'.png').convert('RGB'))
    Image.fromarray(np.hstack([show(m0,At,a,1050,400,600,.70) for a in (0,.8,1.571,3.14,-.8)])).save('/tmp/w/'+NM+'0.png'); Image.fromarray(np.hstack([show(m0,At,a,520,400,1000,0) for a in (0,.8,1.571,3.14,-.8)])).save('/tmp/w/'+NM+'1.png'); Image.fromarray(np.hstack([show(m1,At,a,520,400,1000,0) for a in (0,.8,3.14)])).save('/tmp/w/'+NM+'2.png')
if __name__=='__main__': main(); write(); sheet()
