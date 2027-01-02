import numpy as np, json, numba as nb
@nb.njit(cache=True)
def rast(P,T,H,W):
    zb=np.full((H,W),-1e9); tid=np.full((H,W),-1,np.int32); bc=np.zeros((H,W,3),np.float32)
    for i in range(len(T)):
        a=P[T[i,0]];b=P[T[i,1]];c=P[T[i,2]]
        d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d)<1e-12: continue
        x0=max(0,int(np.floor(min(a[0],b[0],c[0])-.5)));x1=min(W-1,int(np.ceil(max(a[0],b[0],c[0])-.5)))
        y0=max(0,int(np.floor(min(a[1],b[1],c[1])-.5)));y1=min(H-1,int(np.ceil(max(a[1],b[1],c[1])-.5)))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                px=x+.5;py=y+.5
                v=((px-a[0])*(c[1]-a[1])-(py-a[1])*(c[0]-a[0]))/d; w=((b[0]-a[0])*(py-a[1])-(b[1]-a[1])*(px-a[0]))/d; u=1-v-w
                if u<-1e-6 or v<-1e-6 or w<-1e-6: continue
                z=u*a[2]+v*b[2]+w*c[2]
                if z>zb[y,x]: zb[y,x]=z;tid[y,x]=i;bc[y,x,0]=u;bc[y,x,1]=v;bc[y,x,2]=w
    return zb,tid,bc
def view(P,T,yaw,S,W,H,cy=0.,cx=0.,pitch=0.):
    c,s=np.cos(yaw),np.sin(yaw); x=P[:,0]*c-P[:,2]*s; z=P[:,0]*s+P[:,2]*c; y=P[:,1]
    cp,sp=np.cos(pitch),np.sin(pitch); y,z=y*cp-z*sp, y*sp+z*cp
    Q=np.stack([(x-cx)*S+W/2,H/2-(y-cy)*S,z],1); return rast(Q,T.astype(np.int64),H,W)
def loadlod(i):
    d=json.load(open(f'/tmp/w/a/l{i}.json')); r=lambda k,n:np.array(d[k]).reshape(-1,n)
    return r('p',3)/32000.,r('n',3)/127.,r('c',3),r('bw',3),r('t',3),d['tc']
