import sys,json,math,numpy as np; sys.path.insert(0,'/home/user/work'); import mesh

def intri(t,p,r=0.3):
    a,b,cc=t
    def sgn(p1,p2,p3): return (p1[0]-p3[0])*(p2[1]-p3[1])-(p2[0]-p3[0])*(p1[1]-p3[1])
    d1=sgn(p,a,b); d2=sgn(p,b,cc); d3=sgn(p,cc,a)
    return not(((d1<0)or(d2<0)or(d3<0)) and ((d1>0)or(d2>0)or(d3>0)))
P,UV,I,N=mesh.read('/home/user/work/town-ski.png')
T=P[I]; c=T.mean(1); nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); A=np.linalg.norm(nn,axis=1)/2; nz=nn[:,2]/(2*A+1e-12)
J=json.load(open('/mnt/project-files/data/town/model/walk.json')); w=J['ski']; a0=int(w['a0']); b0=int(w['b0'])
rows=[list(r) for r in w['r']]
X0,X1,Y0,Y1=-69,-43,86,113
# solid: projection of any non-ground triangle above 1.2 m (roofs, tower caps)
up=(np.abs(nz)>0.3)&(T[:,:,2].max(1)>1.2)&(c[:,0]>X0-3)&(c[:,0]<X1+3)&(c[:,1]>Y0-3)&(c[:,1]<Y1+3)
gnd=(np.abs(nz)>0.85)&(c[:,2]<0.9)
C=np.array([-57.3,93.3]); ax=np.array([math.cos(math.radians(-137.77)),math.sin(math.radians(-137.77))]); pe=np.array([-ax[1],ax[0]])
changed=0
for y in range(Y0,Y1):
  for x in range(X0,X1):
    ry=y-b0; rx=x-a0
    if not(0<=ry<len(rows) and 0<=rx<len(rows[0])): continue
    if rows[ry][rx]=='!': continue
    pts=[(x+0.5,y+0.5),(x+0.15,y+0.15),(x+0.85,y+0.15),(x+0.15,y+0.85),(x+0.85,y+0.85)]
    solid=False
    for k in np.nonzero(up & (np.abs(c[:,0]-x-0.5)<12) & (np.abs(c[:,1]-y-0.5)<12))[0]:
      if any(intri(T[k,:,:2],p) for p in pts): solid=True; break
    q=np.array([x+0.5,y+0.5])-C
    if abs(q@pe)<1.6 and abs(q@ax)<1.5: solid=False   # the gate passage stays open
    if solid: ch='~'
    else:
      g=gnd&(np.abs(c[:,0]-x-0.5)<1.2)&(np.abs(c[:,1]-y-0.5)<1.2)
      h=float(np.median(c[g][:,2])) if g.any() else 0.0
      ch=chr(35+int(round((np.clip(h,-2,10)+2)/0.15)))
    if rows[ry][rx]!=ch: changed+=1
    rows[ry][rx]=ch
w['r']=[''.join(r) for r in rows]; json.dump(w,open('walk_ski_new.json','w'),separators=(',',':'))
print('changed',changed)
for y in range(112,86,-1): print(y, w['r'][y+2][0:27])
