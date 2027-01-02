# Arthur in his office suit: reshapes Beau's Arthur model (head, hands, legs kept) and builds jacket, sleeves, shirt and tie round it.
import sys; sys.path.insert(0,'/tmp/w/s'); from rast import *
from scipy.interpolate import PchipInterpolator as PI, LinearNDInterpolator
from scipy.ndimage import gaussian_filter
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
import os; LOOK=os.environ.get('LOOK','suit'); VEST=LOOK in('stub','vest'); SCARF=LOOK=='scarf'; BERET=LOOK=='beret'; MID=VEST   # suit; stub: Merrily's vest and stubble; vest: the same with a 14 day beard; scarf: and his scarf; beret: and his beret
J=json.load(open('/tmp/w/a/J.json'))['J']; sm=lambda a,b,t:np.clip((t-a)/(b-a),0,1); ss=lambda a,b,t:(lambda q:q*q*(3-2*q))(sm(a,b,t))
def noise(shape,sig,seed,wrap=False):
    g=np.random.default_rng(seed).standard_normal(shape); g=gaussian_filter(g,sig,mode=('nearest','wrap') if wrap else 'nearest'); return g/g.std()
def grid(nr,nc,wrap=False):
    r,c=np.meshgrid(np.arange(nr-1),np.arange(nc-1 if not wrap else nc),indexing='ij'); c1=(c+1)%nc if wrap else c+1
    a=r*nc+c; b=r*nc+c1; d=(r+1)*nc+c; e=(r+1)*nc+c1
    return np.concatenate([np.stack([a,d,b],-1).reshape(-1,3),np.stack([b,d,e],-1).reshape(-1,3)])
def normals(P,T):
    f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); n=np.zeros_like(P)
    for k in range(3): np.add.at(n,T[:,k],f)
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
def lap(P,T,it,lam=.5,w=None):
    n=len(P); e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); e=np.concatenate([e,e[:,::-1]]); A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr(); A.data[:]=1; d=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None]
    for _ in range(it): P=P+lam*(A@P/d-P)*(1 if w is None else w[:,None])
    return P
# ---------- the kept parts ----------
def sat_(s): return (s.max(1)-s.min(1))/(s.max(1)+1e-6)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def ell(p,c,r): q=(p-c)/r; k=np.linalg.norm(q,axis=-1); g=np.linalg.norm(q/r,axis=-1)+1e-9; return k*(k-1)/g
def face(p):   # the shaved lower face
    q=p.copy(); q[...,0]=abs(q[...,0])
    A=np.array
    d=ell(p,A([0,.745,.045]),A([.077,.086,.083]))
    d=smin(d,ell(p,A([0,.690,.098]),A([.036,.024,.031])),.024)
    d=smin(d,ell(q,A([.048,.716,.020]),A([.030,.034,.046])),.030)
    d=smin(d,ell(q,A([.034,.700,.080]),A([.026,.026,.030])),.026)
    # throat
    ax=p-A([0,.62,-.012]); d=smin(d,np.maximum(np.hypot(ax[...,0]*.98,ax[...,2]-(ax[...,1])*.22)-.064,p[...,1]-.72),.035)
    # upper lip, lips
    d=smin(d,ell(p,A([0,.728,.118]),A([.030,.016,.016])),.016)
    d=smin(d,ell(p,A([0,.7255,.1285]),A([.024,.0052,.0085])),.005)
    d=smin(d,ell(p,A([0,.7135,.1262]),A([.021,.0058,.0085])),.005)
    return d
def headshape(P,N,C,BW,T):
    s=(C/.92).clip(0,1)**(1/2.2); h=BW[:,0]==1; x,y,z=P.T; mx=s.max(1); mn=s.min(1); sat=(mx-mn)/(mx+1e-6)
    ang=np.degrees(np.arctan2(abs(x),z-.0)); low=h&(z>.012)&(y<.768)&(ang<82)&~((abs(x)>.098)&(y>.70))
    nose=(y>.745)&(abs(x)<.03)&(z>.137)
    w=(low&~nose).astype(float)*(1-ss(.742,.768,y)*(1-ss(.35,.12,sat)))
    w=np.where(h&(y<.735)&(z>.03)&(abs(x)<.098),1,w); w=np.where(nose,0,w)
    n=len(P); e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); e=np.concatenate([e,e[:,::-1]]); A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)).tocsr(); A.data[:]=1; d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    w0=w.copy()
    for _ in range(4): w=.5*w+.5*(A@w)/d
    w=np.where(nose|~h,0,w)
    c=np.array([0,.735,.02]); D=P-c; D/=np.linalg.norm(D,axis=1)[:,None]+1e-9; t=np.zeros(n); ii=np.where(w>0)[0]; lo=np.full(len(ii),.0); hi=np.full(len(ii),.24)
    for _ in range(40):
        m=(lo+hi)/2; v=face(c+D[ii]*m[:,None]); lo=np.where(v<0,m,lo); hi=np.where(v<0,hi,m)
    Q=P.copy(); Q[ii]=P[ii]*(1-w[ii,None])+(c+D[ii]*lo[:,None])*w[ii,None]
    Q=lap(Q,T,3,.4,np.where(h,np.clip(w*(1-w)*4,0,1),0))
    return Q,w
def kept(l,cuts):
    P,N,C,BW,T,tc=loadlod(l); g=np.repeat(np.arange(len(tc)),tc); b=BW[:,0]; s=(C/.92).clip(0,1)**(1/2.2); x,y,z=P.T
    P2,w=headshape(P,N,C,BW,T)
    if LOOK in('vest','scarf','beret'): bd=(s.min(1)>.45)&(sat_(s)<.30)&(w>0); P2=np.where(((y<.60)&VEST)[:,None],P2,P2+(P-P2)*(.50*np.clip(w,0,1))[:,None])
    if BERET: P2=lap(P2,T,2,.4,(w>0)*.6); P2=lap(P2,T,16,.5,((b==1)&(y<.70)&(z>.03)&(abs(x)<.085)&(s.min(1)>.38)&(sat_(s)<.32)).astype(float)); return dict(P0=P,P=P2,C=C,BW=BW,T=T,g=g,w=w)
    brown=(b==1)&(s.max(1)<.42)&(y>.78); beret=np.zeros(len(P),bool); beret|=brown
    for _ in range(2): q=beret[T].sum(1)>=2; beret[T[q].ravel()]=True
    beret&=(y>.80)&(b==1)
    if SCARF: P2=lap(P2,T,16,.5,((b==1)&(y<.70)&(z>.03)&(abs(x)<.085)&(s.min(1)>.38)&(sat_(s)<.32)).astype(float)); keep=~beret; f=keep[T].all(1); return dict(P0=P,P=P2,C=C,BW=BW,T=T[f],g=g[f],w=w)
    legs=(b>=6)&(b<=11); hips=(b==0)&(y<(.055 if VEST else .075))
    drop=beret|((b==0)&~hips)
    # scarf ends and shirt neck that were given to the head
    drop|=(b==1)&(((s[:,0]>s[:,2]*1.75)&(s.max(1)<.6)&(y<.70)&(z<.09))|((y<.655)&(z<.02)))
    for sd in (0,1): 
        arm=np.isin(b,[2+sd,4+sd]); drop|=arm&(cuts[sd](P)<0)
    keep=~drop; cloth=legs|hips; Q=P2.copy() if VEST else lap(P2,T,6 if l==0 else 1,.5,(cloth&(y>-.76)).astype(float))
    m=hips|(legs&(y>-.08)); lim=.112-Q[:,0]**2*1.2; Q[:,2]=np.where(m&(Q[:,2]>lim),lim,Q[:,2])
    keep&=~((b==1)&(Q[:,1]<.667)&(z>-.02)); 
    if not VEST: keep&=~(np.isin(b,[6,7,8,9,10,11])&(Q[:,1]<-.17)&(y>-.848))
    f=keep[T].all(1)&(g!=9); T=T[f]; g=g[f]
    return dict(P0=P,P=Q,C=C,BW=BW,T=T,g=g,w=w)
# ---------- sleeves ----------
def centre(sd,l=0):
    P,N,C,BW,T,tc=loadlod(0); b=BW[:,0]; q=P[np.isin(b,[2+sd,4+sd])]; g=1 if sd else -1
    # centre line picked from the slices of the arm: shoulder, elbow, wrist
    if sd==0: K=np.array([[.196,.541,-.026],[.232,.475,-.034],[.248,.40,-.040],[.256,.32,-.046],[.262,.25,-.046],[.270,.195,-.028],[.274,.145,.010],[.274,.095,.055],[.271,.055,.098],[.270,.030,.125],[.269,.012,.143]])
    else: K=np.array([[.196,.541,-.026],[.230,.475,-.034],[.244,.40,-.042],[.252,.32,-.052],[.258,.25,-.056],[.264,.195,-.052],[.268,.145,-.046],[.270,.095,-.036],[.271,.055,-.028],[.272,.020,-.022],[.272,-.004,-.018]])
    K=K*np.array([g,1,1]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))]; f=PI(s,K); L=s[-1]
    if MID: q=np.linspace(0,L,400); L=q[np.argmax(f(q)[:,1]<.110)]
    return f,L
def armw(P,sd):
    sh=np.array(J['sh']); el=np.array(J['el']); Q=P.copy(); Q[:,0]=abs(Q[:,0]); ta=((Q-el)@(el-sh))/np.linalg.norm(el-sh); wf=ss(-.055,.055,ta)
    b0=np.where(wf>.5,4,2)+sd; b1=np.where(wf>.5,2,4)+sd; return np.stack([b0,b1,np.maximum(wf,1-wf)*255],1)
def tube(f,s,R,nc,disp=None,flat=1.):
    p=f(s); t=f(s,1); t/=np.linalg.norm(t,axis=1)[:,None]; u=np.cross(t,[0,0,1.]); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(t,u)
    a=np.arange(nc)/nc*2*np.pi; r=R[:,None]*np.ones(nc)+(0 if disp is None else disp)
    return (p[:,None]+u[:,None]*(np.cos(a)*r)[...,None]*flat+v[:,None]*(np.sin(a)*r)[...,None]).reshape(-1,3)
def sleeve(sd,nr,nc):
    f,L=centre(sd); capn=max(4,nr//10); s=np.linspace(0,L,nr); R=PI([0,.09,.20,.32,.40,.48,.60],[.064,.066,.064,.062,.063,.063,.062] if MID else [.066,.071,.069,.064,.058,.050,.044])(s)+(np.where(s>L-.05,.006,0)+np.where(abs(s-(L-.052))<.004,-.003,0) if MID else 0)
    A=np.linspace(0,1,nr)[:,None]; th=np.arange(nc)/nc*2*np.pi; k=nr/110
    el=np.exp(-((s-.375)/.075)**2)[:,None]; d=noise((nr,nc),(2.6*k,nc/9),11+sd,True)*.0030*(el*1.1+.22+(.8 if MID else 0))+noise((nr,nc),(7*k,nc/14),21+sd,True)*.0016
    P=tube(f,s,R,nc,d,1.); # rounded top, so that it can turn in the shoulder
    f0=f(np.array([0.]))[0]; t=f(np.array([0.]),1)[0]; t/=np.linalg.norm(t); r0=P[:nc]-f0
    caps=[f0-t*np.sin(q)*.066*.9+r0*np.cos(q) for q in np.linspace(np.pi/2*.97,0,capn+1)[:-1]]
    # the cuff edge turns in
    last=P[-nc:]; c=f(np.array([L]))[0]; tl=f(np.array([L]),1)[0]; tl/=np.linalg.norm(tl); e1=c+(last-c)*.96+tl*.002; e2=c+(last-c)*.86-tl*.004; e3=c+(last-c)*.80-tl*.03
    Q=np.vstack(caps+[P,e1,e2,e3]); rows=len(Q)//nc; T=grid(rows,nc,True); V=np.concatenate([np.full(capn,-1.),s/L,[1.01,1.02,1.04]]); V[:capn]=np.linspace(-.12,-.005,capn)
    return Q,T,np.repeat(V,nc),np.tile(np.arange(nc)/nc,rows),armw(Q,sd)
def shirtcuff(sd,nc):
    f,L=centre(sd); s=np.linspace(L-.03,L+.013,4); P=tube(f,s,np.array([.036,.0372,.038,.038]),nc); c=f(np.array([L]))[0]; tl=f(np.array([L]),1)[0]; tl/=np.linalg.norm(tl); last=P[-nc:]; Q=np.vstack([P,c+(last-c)*.93+tl*.0145,c+(last-c)*.86+tl*.004]); return Q,grid(6,nc,True),armw(Q,sd)
def cut(sd):
    f,L=centre(sd); c=f(np.array([L]))[0]; t=f(np.array([L]),1)[0]; t/=np.linalg.norm(t); return lambda P:(P-c)@t+(.006 if MID else .022)
# ---------- jacket body ----------
Y =np.array([-.12,-.05,.02,.08,.15,.22,.30,.38,.45,.50,.535,.560])
WX=np.array([.243,.240,.234,.226,.214,.206,.207,.213,.220,.230,.241,.247])
ZF=np.array([.150,.158,.170,.180,.186,.184,.176,.164,.148,.134,.118,.100])
ZB=np.array([.232,.240,.243,.236,.222,.216,.222,.234,.240,.236,.224,.206])
if MID: WX=WX-np.array([.012]*8+[.016,.026,.040,.052]); ZF=ZF-.012; ZB=ZB-.014
def hem(th):   # th from the front centre
    x=abs(np.sin(th))*.24*np.sign(np.cos(th)).clip(0,1)+(np.cos(th)<0)*.24; return (.012-.040*np.exp(-((x-.050)/.030)**2)*(np.cos(th)>0)+.014*np.exp(-(x/.012)**2)*(np.cos(th)>0)) if MID else -.098+.118*np.clip(1-x/.115,0,1)**1.7-.006*(np.cos(th)<0)
def ringpt(th,wx,zf,zb,n=2.45):
    c,s=np.cos(th),np.sin(th); r=(abs(s)**n+abs(c)**n)**(-1/n); return wx*r*s, np.where(c>0,zf,zb)*r*c
def torso(nr,nc):
    # columns from the front centre round and back; more of them in front
    th=np.linspace(-np.pi,np.pi,nc+1)[:-1]; nt=int(nr*.24); nb=nr-nt; rows=[]; V=[]
    top=[(0,.069,.054,.092,.632),(.25,.110,.076,.128,.622),(.5,.158,.094,.160,.607),(.72,.200,.104,.184,.597),(.88,.231,.106,.198,.584),(1,.247,.104,.206,.562)]
    if MID: top=[(0,.069,.054,.092,.632),(.25,.108,.072,.118,.622),(.5,.146,.086,.146,.609),(.72,.172,.090,.170,.596),(.88,.187,.090,.184,.582),(1,WX[-1],ZF[-1],ZB[-1],.560)]
    tp=np.array(top); F=PI(tp[:,0],tp[:,1:])
    for u in np.linspace(0,1,nt,endpoint=False):
        wx,zf,zb,y=F(u); X,Z=ringpt(th,wx,zf,zb,2.05+.4*u); k=(1-u)*np.cos(th); yy=y-np.where(k>0,.055*k,-.012*k)-(1-u)*.0; rows.append(np.stack([X,yy,Z-.018],1)); V.append(yy)
    fx,ff,fb=PI(Y,WX),PI(Y,ZF),PI(Y,ZB); H=hem(th)
    for u in np.linspace(0,1,nb):
        yy=.560+(H-.560)*u; X,Z=ringpt(th,fx(yy),ff(yy),fb(yy)); rows.append(np.stack([X,yy,Z-.018],1))
    P=np.array(rows); R=len(P); kk=R/130
    n=normals(P.reshape(-1,3),grid(R,nc,True)).reshape(P.shape); n=n if (n[R//2]*P[R//2]).sum()>0 else -n
    y=P[...,1]; x=P[...,0]; frontal=np.cos(th)[None]>0
    d=noise((R,nc),(9*kk,nc/26),3,True)*.0032+noise((R,nc),(3.2*kk,nc/12),5,True)*.0014*(ss(.35,.1,y)+.3)
    d+=np.where(frontal,.0055*np.exp(-((y-.19-abs(x)*.55)/.018)**2)*ss(.02,.05,abs(x))*ss(.17,.08,abs(x)),0)*np.sin(abs(x)*90)   # the pull from the button
    d+=np.where(frontal,.0032*ss(-.0,-.006,x-.010)*ss(.30,.22,y),0)      # left over right
    d-=np.where(~frontal,.0030*np.exp(-(x/.0035)**2)*ss(.55,.5,y),0)    # back seam
    d+=np.where(~frontal,.0040*ss(0,.006,x)*ss(.05,.03,y),0)            # vent
    d*=ss(0,.12,np.linspace(0,1,R))[:,None]
    P=P+n*d[...,None]; Q=P.reshape(-1,3); T=grid(R,nc,True)
    # hem turns under
    last=P[-1]; ctr=np.array([0,0,-.018]); e=last+(ctr-last)*np.array([.03,0,.03])+[0,.001,0]; e2=last+(ctr-last)*np.array([.06,0,.06])+[0,.03,0]
    Q=np.vstack([Q,e,e2]); T=grid(R+2,nc,True); u=np.tile(np.arange(nc)/nc,R+2); v=np.repeat(np.r_[np.arange(R)/(R-1),1.005,1.01],nc)
    return Q,T,v,u
VT,VB=.565,(.415 if VEST else .235)   # opening of the jacket: top and the button
def vx(y): t=sm(VB,VT,y); return .060*t**.86+.0
class Front:
    def __init__(s,P,off=0): m=(P[:,2]>-.03)&(P[:,1]>-.12); q=P[m]; s.k=cKDTree(q[:,:2]); s.q=q; s.f=LinearNDInterpolator(q[:,:2],q[:,2])
    def __call__(s,x,y): z=s.f(np.stack([x,y],-1)); d,i=s.k.query(np.stack([x,y],-1)); return np.where(np.isnan(z),s.q[i,2],z)
def patch(F,X,Yy,h):   # a piece of cloth laid on the front: grid of x,y and height
    e=.004; Z=F(X,Yy); zx=(F(X+e,Yy)-F(X-e,Yy))/(2*e); zy=(F(X,Yy+e)-F(X,Yy-e))/(2*e); n=np.stack([-zx,-zy,np.ones_like(Z)],-1); n/=np.linalg.norm(n,axis=-1)[...,None]
    return np.stack([X,Yy,Z],-1)+n*h[...,None]
def edged(P,inn=.006):  # close the edges of a patch down to the cloth
    c=P.copy(); n=np.zeros_like(P); n[...,2]=1; r=np.pad(P,((1,1),(1,1),(0,0)),'edge'); r[0,:,2]-=inn; r[-1,:,2]-=inn; r[1:-1,0,2]-=inn; r[1:-1,-1,2]-=inn; return r
def lapel(F,g,nr,nc):
    t=np.linspace(0,1,nr); y0=VB+.004+((.584 if MID else .498)-VB)*t; w=(.022+.004*t) if MID else .094*ss(-.12,1.02,t)**.9*(.35+.65*ss(0,.35,t))
    u=np.linspace(0,1,nc)[None]; X=(vx(y0)-.002)[:,None]+w[:,None]*u; Yy=y0[:,None]+u*(.024*t[:,None]**3)+0*X
    h=.0105*(1-.55*u)*(.35+.65*ss(0,.12,t)[:,None])+.002; P=patch(F,X*g,Yy,h); return edged(P,.009),X,Yy
def collar(TP,nr,nc,FF):
    # round the back of the neck and down to the notches
    a=np.linspace(-1,1,nr); th=a*(np.pi*.80); s=abs(a); Pi=[];Po=[]
    for q,t in zip(a,th):
        k=ss(.62,1,abs(q)); xb,zb=np.sin(t)*.073,-np.cos(t)*.084-.026; 
        yi=.650-.018*ss(.2,.75,abs(q)); inner=np.array([xb,yi,zb+.004]); outer=np.array([np.sin(t)*.108,yi-.050+.012*abs(np.sin(t)),-np.cos(t)*.122-.030])
        g=np.sign(q); fi=np.array([g*(vx(.560)+.0015),.560,0]); fo=np.array([g*.112,.536,0]); 
        Pi.append((inner,fi,k)); Po.append((outer,fo,k))
    u=np.linspace(0,1,nc); out=np.zeros((nr,nc,3))
    # the front ends: laid on the jacket down to the gorge line
    for i,q in enumerate(a):
        inn,fi,k=Pi[i]; o,fo,_=Po[i]; g=np.sign(q); kk=k
        e=ss(.70,1,abs(q)); yi=.655-.02*ss(.2,.7,abs(q))-(.150)*sm(.70,1,abs(q)); 
        if abs(q)<=.70: L=inn+(o-inn)*u[:,None]; L[:,1]+=.010*np.sin(u*np.pi*.9); out[i]=L
        else:
            i70=np.argmin(abs(a-g*.70)); A0=out[i70] if g<0 else None
            out[i]=np.nan
    return a,out,u
# the collar is swept: list of (inner,outer) pairs, then smoothed
def collar2(F,nr,nc):
    K=[]  # parameter, inner point, outer point (right half, x>0), from the back centre
    K+=[(0,[0,.660,-.112],[0,.607,-.168]),(.22,[.040,.658,-.098],[.066,.606,-.146]),(.42,[.066,.650,-.058],[.112,.606,-.088]),(.60,[.074,.634,-.014],[.128,.594,-.026]),(.76,[.071,.606,.034],[.131,.572,.030]),(.90,[.064,.562,None],[.125,.544,None]),(1.0,[.054,.512,None],[.108,.522,None])]
    ks=np.array([k[0] for k in K]); I=np.array([[p[0],p[1],p[2] if p[2] is not None else float(F(np.array([p[0]]),np.array([p[1]]))[0])+.008] for _,p,_ in K]); O=np.array([[p[0],p[1],p[2] if p[2] is not None else float(F(np.array([p[0]]),np.array([p[1]]))[0])+.0075] for _,_,p in K])
    fi,fo=PI(ks,I),PI(ks,O); a=np.linspace(-1,1,nr); u=np.linspace(0,1,nc)
    A=np.abs(a); G=np.where(a<0,-1,1)[:,None]*np.array([[1,0,0]])+np.array([[0,1,1]]); i=fi(A)*G; o=fo(A)*G; P=i[:,None]*(1-u)[None,:,None]+o[:,None]*u[None,:,None]
    k_=ss(.55,.75,A)[:,None]; zf=F(P[...,0],P[...,1])+.0075; P[...,2]=P[...,2]*(1-k_)+np.maximum(zf,P[...,2]*0-1)*k_
    P[...,2]=gaussian_filter(P[...,2],(nr/40,0),mode='nearest')
    roll=np.sin(np.clip(u*1.25,0,1)*np.pi)*.011; roll=roll[None]*(1-.75*ss(.7,.9,A))[:,None]; P[...,1]+=roll*.8; d=P-np.array([0,0,-.03]); d[...,1]=0; d/=np.linalg.norm(d,axis=-1)[...,None]+1e-9; P+=d*(roll[...,None]*.6)
    E=np.pad(P,((1,1),(1,1),(0,0)),'edge'); E[:,0]-=np.array([0,.034,0]); E[:,-1,1]-=.004; E[:,-1]-=np.pad(d,((1,1),(0,0),(0,0)),'edge')[:,-1]*.008; E[0,:,2]-=.008; E[-1,:,2]-=.008
    return E
def flap(F,g,nr,nc,x0,x1,y0,y1,h,tilt=0,rc=.012):
    u=np.linspace(0,1,nc)[None]; v=np.linspace(0,1,nr)[:,None]; X=x0+(x1-x0)*u+0*v; ed=np.minimum(u,1-u)*(x1-x0); dr=np.where(ed<rc,rc-np.sqrt(np.maximum(rc**2-(rc-ed)**2,0)),0); Yy=y0+(y1-y0)*v+tilt*(u-.5)-np.sign(y1-y0)*dr*v; return edged(patch(F,X*g,Yy,np.full(X.shape,h)),h+.003)
def dome(c,n,r,h,nc=12):
    n=n/np.linalg.norm(n); a=np.cross(n,[0,1,0.]); a/=np.linalg.norm(a); b=np.cross(n,a); th=np.arange(nc)/nc*2*np.pi; rows=[]
    for q,z in ((1,0),(1,.7),(.82,1),(.62,.72),(.02,.66)): rows.append(c+n*h*z+(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b)*r*q)
    return np.vstack(rows),grid(5,nc,True)
def shirt(nr,nc,F):   # what shows in the opening
    y=np.linspace(VB-.0,.572,nr)[:,None]; w=np.maximum((vx(y)+.012 if MID else np.minimum(vx(y)+.022,.074-(y-.47)*.42)),.02); X=w*np.linspace(-1,1,nc)[None]; Z=F(np.zeros(nr),y[:,0])
    zc=PI([.20,.30,.40,.50,.56,.60],[.144,.140,.130,.108,.086,.070])(y[:,0])-(.014*ss(.50,.44,y[:,0]) if VEST else 0); return np.stack([X,y+0*X,zc[:,None]-X**2*3.2+noise((nr,nc),(4,2),9)*.0010],-1)
def neck(nr,nc):   # the throat, on the same surface as the chin
    th=np.arange(nc)/nc*2*np.pi; rows=[]
    for q in np.linspace(0,1,nr):
        y=(.50 if MID else .535)+(.20 if MID else .165)*q; c=np.stack([0*th,np.full(nc,y),np.full(nc,-.012+(y-.62)*.22)],1); D=np.stack([np.sin(th),0*th,np.cos(th)],1); lo=np.zeros(nc); hi=np.full(nc,.2)
        for _ in range(30): m=(lo+hi)/2; v=face(c+D*m[:,None]); lo=np.where(v<0,m,lo); hi=np.where(v<0,hi,m)
        rad=np.where(np.cos(th)<0,np.minimum(lo,.068),lo); rows.append(c+D*(rad-.0012)[:,None])
    return np.vstack(rows)
def shirtcollar(nr,nc):
    # stand and fall, open at the throat
    K=[(0,[0,.668,-.098],[0,.628,-.104]),(.3,[.046,.664,-.080],[.052,.622,-.088]),(.55,[.063,.652,-.030],[.071,.606,-.034]),(.75,[.058,.632,.024],[.074,.582,.034]),(.90,[.034,.612,.054],[.060,.548,.080]),(1.0,[.008,.600,.068],[.040,.524,.103])]
    ks=np.array([k[0] for k in K]); fi=PI(ks,np.array([k[1] for k in K],float)); fo=PI(ks,np.array([k[2] for k in K],float)); a=np.linspace(-1,1,nr); A=abs(a); G=np.where(a<0,-1,1)[:,None]*np.array([[1,0,0]])+np.array([[0,1,1]]); u=np.linspace(0,1,nc)
    P=(fi(A)*G)[:,None]*(1-u)[None,:,None]+(fo(A)*G)[:,None]*u[None,:,None]; d=P-np.array([0,0,-.03]); d[...,1]=0; d/=np.linalg.norm(d,axis=-1)[...,None]; P+=d*(np.sin(u*np.pi)*.005)[None,:,None]
    E=np.pad(P,((1,1),(1,1),(0,0)),'edge'); dd=np.pad(d,((1,1),(1,1),(0,0)),'edge'); E[:,0]+=-dd[:,0]*.004-np.array([0,.03,0]); E[:,-1]-=dd[:,-1]*.006; E[0]-=np.array([0,0,.006]); E[-1]-=np.array([0,0,.006]); return E
def tie(nr,nc):
    t=np.linspace(0,1,nr)[:,None]; y=.603-(.603-.250)*t; kn=t<.115; w=np.where(kn,.0215-.0085*t/.115,.0125+.0175*ss(.115,1,t)); u=np.linspace(-1,1,nc)[None]; X=w*u
    z=PI([.20,.30,.40,.50,.555,.603],[.152,.149,.141,.122,.104,.078])(y[:,0])[:,None]; z=z+np.where(kn,.012*np.sqrt(1-(u*.98)**2)+.002,.0045*np.sqrt(1-(u*.98)**2)+.002)-np.where(~kn&(t<.2),.004*np.exp(-(u/.25)**2)*(1-(t-.115)/.085),0)
    return edged(np.stack([X+.0025*np.sin(t*5),y+0*X,z+0*X],-1),.012)
# ---------- hair ----------
def haircap(nr,nc):
    # a full head of combed-back wavy hair in place of the beret; it meets the forehead at the hairline and the old curls at the sides
    v=np.linspace(.0,1,nr); th=np.arange(nc)/nc*2*np.pi; t=th[None]; ph=v[:,None]*np.radians(112+16*ss(.2,-.6,np.cos(t)))
    c=np.array([0,.800,-.022]); front=np.cos(t); rx=.1165; rz=np.where(front>0,.1235,.1235+.031*np.sqrt(abs(front))); ry=.128
    d=np.stack([np.sin(ph)*np.sin(t),np.cos(ph)+0*t,np.sin(ph)*np.cos(t)],-1)
    # keep the forehead clear: the front edge stops at the hairline
    rx=.1165+.012*ss(1.05,1.5,ph); X=(1-.22*ss(.86,1,v))[:,None,None]*d*np.stack([rx+0*rz,np.full((nr,nc),ry),rz+0*rx],-1); P=c+X
    fr=ss(.30,.95,d[...,2]); P[...,2]-=fr*ss(.868,.835,P[...,1])*.06      # tuck under the brow
    x,y,z=P[...,0],P[...,1],P[...,2]; az=np.arctan2(x+.020,z+.03)   # parting a little to his right
    # locks run back from the brow and fall to the sides
    side=ss(.03,.09,abs(x)); fl=x*(1-side)*30+side*np.where(x>0,1,-1)*(z*22)
    r1=noise((64,256),(2.6,2.2),41); from scipy.ndimage import map_coordinates as mc
    s_along=(.93-y)*side+(.10-z)*(1-side); big=noise((nr,nc),(nr/9,nc/16),77,True); samp0=big; wav=samp0*1.1
    samp=lambda tab,a,b:mc(tab,[np.mod(a,tab.shape[0]-1),np.mod(b,tab.shape[1]-1)],order=1,mode='wrap')
    lock=samp(r1,s_along*60+8,(fl+wav*.3)*9+120); fine=samp(noise((64,512),(2.2,1.2),43),s_along*60+8,(fl+wav*.3)*30+250)
    amp=.0050*ss(.0,.10,ph)+.0008; h=lock*amp+fine*.0016+big*.0022
    n=d/np.linalg.norm(d,axis=-1)[...,None]; P=P+n*h[...,None]; vol=ss(.86,.93,y)*.006*front.clip(0,1); P[...,1]+=vol
    return P.reshape(-1,3),grid(nr,nc,True),(lock*.6+fine*.4).ravel(),np.stack([s_along,fl+wav],-1).reshape(-1,2)
def assemble(l):
    hi=l==0; parts=[]
    def add(name,P,T,bw,uv=None,ex=None):
        P=np.asarray(P,float); n=normals(P,np.asarray(T)); c=P.mean(0)
        if name.startswith('sleeve') or name.startswith('leg'): h=len(P)//2; m=abs(P[:,1]-P[h,1])<.02; s_=((P[m]-P[m].mean(0))*n[m]).sum()
        elif name in('lapel','flap','welt','shirt','tie','button'): s_=n[:,2].sum() if name!='button' or abs(P[:,0]).max()<.1 else ((P-c)*n).sum()
        elif name in('collar','scollar'): s_=(n[:,0]*P[:,0]+n[:,1]*.03).sum()
        else: s_=((P-c)*n*[1,.0 if name!='hair' else 1,1]).sum()
        if s_<0: T=np.asarray(T)[:,::-1]
        parts.append(dict(name=name,P=P,T=np.asarray(T),bw=np.asarray(bw,float),uv=uv,ex=ex))
    K=kept(l,[cut(0),cut(1)])
    if BERET: return K,parts
    b1=lambda n:np.tile([1,1,255],(n,1))
    if SCARF: q,t,h,fl=haircap(*((84,124) if hi else (26,40))); add('hair',q,t,b1(len(q)),None,(h,fl)); return K,parts
    b0=lambda n:np.tile([0,0,255],(n,1)); b1=lambda n:np.tile([1,1,255],(n,1))
    P,T,v,u=torso(*((104,136) if hi else (44,60))); TPf,_,_,_=torso(130,170); F=Front(TPf)
    # open the front
    x,y,z=P.T; inside=(z>-.02)&(y>VB+.022)&(abs(x)<vx(y)+((.006 if MID else .012) if hi else .0)); T=T[~inside[T].any(1)] if hi else T[~inside[T].all(1)]
    add('jacket',P,T,b0(len(P)),(u,v))
    def pg(name,G,bw=None): R,Cc=G.shape[:2]; q=G.reshape(-1,3); uu,vv=np.meshgrid(np.linspace(0,1,Cc),np.linspace(0,1,R)); add(name,q,grid(R,Cc),b0(len(q)) if bw is None else bw(q),(uu.ravel(),vv.ravel()))
    for g in (1,-1): pg('lapel',lapel(F,g,*((40,12) if hi else (12,4)))[0])
    if not MID: pg('collar',collar2(F,*((64,9) if hi else (20,4))))
    if not MID:
     for g in (1,-1): pg('flap',flap(F,g,8 if hi else 3,20 if hi else 6,.098,.198,.070,.026,.0062,.010))
    if not MID: pg('welt',flap(F,1,4 if hi else 3,16 if hi else 5,.098,.166,.392,.412,.0042,.008,.002))
    pg('shirt',shirt(*((40,16) if hi else (10,5)),F)); MID or pg('tie',tie(*((44,9) if hi else (14,4))))
    pg('scollar',shirtcollar(*((48,7) if hi else (16,3))))
    nr,nc=((26,48) if hi else (6,14)); q=neck(nr,nc); w=ss(.60,.68,q[:,1]); add('neck',q,grid(nr,nc,True),np.stack([np.where(w>.5,1,0),np.where(w>.5,0,1),np.maximum(w,1-w)*255],1))
    if hi and not MID:
        for yb in ((.215,.160,.105,.050) if MID else (.205,.105)):
            zc=F(np.array([.016]),np.array([yb]))[0]; q,t=dome(np.array([.016,yb,zc+.003]),np.array([0,0,1.]),.0105,.0042); add('button',q,t,b0(len(q)))
    for sd in (0,1):
        q,t,v,u,bw=sleeve(sd,*((80,40) if hi else (26,16))); add('sleeve%d'%sd,q,t,bw,(u,v)); 
        if MID: continue
        q,t,bw=shirtcuff(sd,40 if hi else 14); add('cuff',q,t,bw)
        if hi:
            f,L=centre(sd)
            for i in range(3):
                s0=L-.014-i*.0165; c=f(np.array([s0]))[0]; g=1 if sd else -1; n=np.array([g*.72,0,-.69]) if sd else np.array([g*.72,-.55,-.42]); n/=np.linalg.norm(n); q,t=dome(c+n*(.0455+.0012*i),n,.0062,.0030,10); add('button',q,t,armw(q,sd))
    LP=K['P0']; LB=K['BW'][:,0]
    for sd in (() if VEST else (0,1)):
        nr,nc=((98,46) if hi else (20,14)); ys=np.linspace(-.115,-.868,nr); yk=np.array([-.77,-.72,-.66,-.60,-.54,-.48,-.42,-.36,-.30,-.24,-.18,-.13,-.09]); cen=[];ext=[]
        for y_ in yk:
            q=LP[np.isin(LB,[6+sd,8+sd,10+sd])&(abs(LP[:,1]-y_)<.014)]; lo=np.percentile(q[:,[0,2]],1,axis=0); up=np.percentile(q[:,[0,2]],99,axis=0); cen.append((lo+up)/2); ext.append((up-lo)/2)
        cen=np.array(cen); ext=np.array(ext); cen[2:-1]=(cen[1:-2]+2*cen[2:-1]+cen[3:])/4; ext[2:-1]=(ext[1:-2]+2*ext[2:-1]+ext[3:])/4
        c_=PI(np.r_[-.90,yk],np.vstack([cen[0]+[0,.006],cen])); e_=PI(np.r_[-.90,yk],np.vstack([ext[0]+[.006,.016],ext])); th=np.arange(nc)/nc*2*np.pi; k_=nr/92
        kn=np.exp(-((ys+.50)/.09)**2)+.9*np.exp(-((ys+.76)/.07)**2)+.25; d=noise((nr,nc),(2.4*k_,nc/8),60+sd,True)*.0034*kn[:,None]+noise((nr,nc),(9*k_,nc/16),66+sd,True)*.0028
        c2=c_(ys); e2=e_(ys); k=-.012+.015*ss(-.115,-.17,ys)+.0032*(ys<-.823); a_=np.cos(th); b_=np.sin(th); rr=(abs(b_)**2.25+abs(a_)**2.25)**(-1/2.25); cr=.0045*np.exp(-(b_/.13)**2)
        yy=ys[:,None]+.020*a_[None]*ss(-.74,-.86,ys)[:,None]
        q=np.stack([c2[:,:1]+b_*rr*(e2[:,:1]+k[:,None]+d),yy,c2[:,1:]+a_*rr*(e2[:,1:]+k[:,None]+d+cr)],-1); l_=q[-1]; m_=l_.mean(0); q=np.vstack([q.reshape(-1,3),m_+(l_-m_)*[.95,1,.95],m_+(l_-m_)*[.9,1,.9]+[0,.05,0]])
        wk=np.r_[np.repeat(ss(-.42,-.54,ys),nc),np.ones(2*nc)]; add('leg%d'%sd,q,grid(nr+2,nc,True),np.stack([np.where(wk>.5,8,6)+sd,np.where(wk>.5,6,8)+sd,np.maximum(wk,1-wk)*255],1),(np.tile(np.arange(nc)/nc,nr+2),np.repeat(np.r_[np.arange(nr)/(nr-1),1.005,1.01],nc)))
    q,t,h,fl=haircap(*((84,124) if hi else (26,40))); add('hair',q,t,b1(len(q)),None,(h,fl))
    return K,parts
if __name__=='__main__':
    from PIL import Image
    K,parts=assemble(0); cols=dict(jacket=.55,lapel=.62,collar=.62,shirt=.95,scollar=.95,cuff=.95,tie=.4,hair=.9,neck=.75)
    Ps=[K['P']];Ts=[K['T']];Cs=[np.full(len(K['P']),.75)];o=len(K['P'])
    for p in parts: Ps.append(p['P']);Ts.append(p['T']+o);Cs.append(np.full(len(p['P']),cols.get(p['name'],.55)));o+=len(p['P'])
    P=np.vstack(Ps);T=np.vstack(Ts);C=np.concatenate(Cs);N=normals(P,T); print('tris',len(T),{p['name']:len(p['T']) for p in parts},'kept',len(K['T']))
    def sh(yaw,S,W,H,cy,pitch=0,cx=0):
        zb,t,bc=view(P,T,yaw,S,W,H,cy,cx,pitch); m=t>=0; tt=T[t]; n=np.cross(P[tt[...,1]]-P[tt[...,0]],P[tt[...,2]]-P[tt[...,0]]) if 0 else (N[tt]*bc[...,None]).sum(2); n/=np.linalg.norm(n,axis=2)[...,None]+1e-9
        V=np.array([np.sin(yaw),0,np.cos(yaw)]); n=np.where((n@V)[...,None]<0,-n,n); L=np.array([np.sin(yaw+.6)*.7,.55,np.cos(yaw+.6)*.7]); l=np.clip(n@L,0,1)*.8+.2; o=(C[tt]*bc).sum(2)*l; o[~m]=.15; return (np.repeat(o[...,None],3,2)*255).clip(0,255).astype(np.uint8)
    A=[0,.8,1.571,3.14,-.8]
    Image.fromarray(np.hstack([sh(a,1000,400,560,.70) for a in A])).save('/tmp/w/'+('m' if MID else 'b')+'0.png'); Image.fromarray(np.hstack([sh(a,520,400,1000,0) for a in A])).save('/tmp/w/'+('m' if MID else 'b')+'1.png')
