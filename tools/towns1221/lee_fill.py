# Leeds: the rebuilt ground is one big sheet of 1 m squares whose outer row is every other square only (a comb of 1 m teeth),
# so the game's lawn showed between the teeth as a ladder of narrow strips. Each missing square is filled with the same paving.
import sys,json,numpy as np; sys.path.insert(0,'/home/user/work'); import mesh
src=sys.argv[1]; dst=sys.argv[2]; walk_in=sys.argv[3]; walk_out=sys.argv[4]
P,UV,I,N=mesh.read(src)
T=P[I]; nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(nn,axis=1)/2; nz=nn[:,2]/(2*A+1e-12)
G=json.load(open(walk_in)); a0=int(G['a0']); b0=int(G['b0']); w=G['w']; h=G['h']
top=np.full((h,w),-9.0); src_tri=np.full((h,w),-1)
for k in np.nonzero((np.abs(nz)>0.8)&(T[:,:,2].max(1)<1.5))[0]:
    tri=T[k]; a,b,c=tri[:,:2]; den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    if abs(den)<1e-12: continue
    for y in range(max(0,int(np.floor(tri[:,1].min()-b0))),min(h-1,int(np.floor(tri[:,1].max()-b0)))+1):
        for x in range(max(0,int(np.floor(tri[:,0].min()-a0))),min(w-1,int(np.floor(tri[:,0].max()-a0)))+1):
            px=x+a0+0.5; py=y+b0+0.5
            l1=((b[1]-c[1])*(px-c[0])+(c[0]-b[0])*(py-c[1]))/den; l2=((c[1]-a[1])*(px-c[0])+(a[0]-c[0])*(py-c[1]))/den; l3=1-l1-l2
            if l1>=-1e-6 and l2>=-1e-6 and l3>=-1e-6:
                z=l1*tri[0,2]+l2*tri[1,2]+l3*tri[2,2]
                if z>top[y,x]: top[y,x]=z; src_tri[y,x]=k
g=top>-8; rows=[list(r) for r in G['r']]; newP=[]; newN=[]; newU=[]; newI=[]; nv=len(P); fills=[]
for y in range(1,h-1):
    for x in range(1,w-1):
        if g[y,x]: continue
        if g[y,x-1] and g[y,x+1]: nb=[(x-1,y),(x+1,y)]
        elif g[y-1,x] and g[y+1,x]: nb=[(x,y-1),(x,y+1)]
        else: continue
        # only the comb round the outside: the square must look out onto open land on one side
        if not any(rows[yy][xx]=='!' and not g[yy,xx] for xx,yy in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]): continue
        z=float(np.mean([top[b_,a_] for a_,b_ in nb])); k=src_tri[nb[0][1],nb[0][0]]; u=UV[I[k]].mean(0)
        X=x+a0; Y=y+b0
        for q in [(X,Y),(X+1,Y),(X+1,Y+1),(X,Y+1)]: newP.append([q[0],q[1],z]); newN.append([0,0,1]); newU.append(u)
        newI+=[[nv,nv+1,nv+2],[nv,nv+2,nv+3]]; nv+=4; fills.append((x,y,nb))
        ch=[rows[b_][a_] for a_,b_ in nb if rows[b_][a_] not in '!~']
        if ch and rows[y][x]=='!': rows[y][x]=ch[0]
print('filled',len(fills),'squares; vertices',len(P),'->',nv)
mesh.write(np.vstack([P,np.array(newP)]),np.vstack([N,np.array(newN,float)]),np.vstack([UV,np.array(newU)]),np.vstack([I,np.array(newI)]),dst)
G['r']=[''.join(r) for r in rows]; json.dump(G,open(walk_out,'w'),separators=(',',':'))
