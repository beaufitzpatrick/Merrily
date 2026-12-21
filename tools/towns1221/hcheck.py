import sys,json,numpy as np; sys.path.insert(0,'/home/user/work'); import mesh
t=sys.argv[1]
P,UV,I,N=mesh.read('/home/user/merrily/art/town-%s.png'%t)
T=P[I]; nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(nn,axis=1)/2; nz=nn[:,2]/(2*A+1e-12)
s=open('/home/user/work/full4.html').read(); i=s.index('TM_WALK=')+8; d,e=json.JSONDecoder().raw_decode(s[i:]); G=d[t]; a0=int(G['a0']); b0=int(G['b0']); w=G['w']; h=G['h']
# rasterise ground-ish triangles (near-horizontal, z<1.2): top height per sample point at cell centres + 4 offsets
top=np.full((h,w),-9.0); cnt=np.zeros((h,w),int)
g=np.nonzero((np.abs(nz)>0.8)&(T[:,:,2].max(1)<1.5))[0]
for k in g:
    tri=T[k]; x0=int(np.floor(tri[:,0].min()-a0)); x1=int(np.floor(tri[:,0].max()-a0)); y0=int(np.floor(tri[:,1].min()-b0)); y1=int(np.floor(tri[:,1].max()-b0))
    a,b,c=tri[:,:2]; den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    if abs(den)<1e-12: continue
    for y in range(max(0,y0),min(h-1,y1)+1):
        for x in range(max(0,x0),min(w-1,x1)+1):
            px=x+a0+0.5; py=y+b0+0.5
            l1=((b[1]-c[1])*(px-c[0])+(c[0]-b[0])*(py-c[1]))/den; l2=((c[1]-a[1])*(px-c[0])+(a[0]-c[0])*(py-c[1]))/den; l3=1-l1-l2
            if l1>=-1e-6 and l2>=-1e-6 and l3>=-1e-6:
                z=l1*tri[0,2]+l2*tri[1,2]+l3*tri[2,2]
                if z>top[y,x]: top[y,x]=z
                cnt[y,x]+=1
diff=np.full((h,w),np.nan)
for y in range(h):
    for x in range(w):
        ch=G['r'][y][x]
        if ch in '!~': continue
        wh=(ord(ch)-35)*0.15-2
        if top[y,x]>-8: diff[y,x]=wh-top[y,x]
m=~np.isnan(diff); print(t,'cells',m.sum(),'no mesh ground under walkable',sum(1 for y in range(h) for x in range(w) if G['r'][y][x] not in '!~' and top[y,x]<-8))
print('diff pct',np.nanpercentile(diff,[1,5,25,50,75,95,99]).round(2))
np.save('/home/user/work/top_%s.npy'%t,top)
if len(sys.argv)>2:
    for y in range(h-1,-1,-1):
        print('%3d '%(y+b0)+''.join(' ' if np.isnan(diff[y,x]) else ('.' if abs(diff[y,x])<0.1 else ('+' if diff[y,x]>0 else '-') if abs(diff[y,x])<0.25 else ('H' if diff[y,x]>0 else 'L')) for x in range(w)))
