import json,sys,math,numpy as np
from scipy import ndimage
m=sys.argv[1]; N=int(sys.argv[2]); s=open('/home/user/site/index.html').read(); i=s.index('TM_WALK=')+8; W,e=json.JSONDecoder().raw_decode(s[i:]); W=W[m]
g=np.array([[ch not in '!~' for ch in r] for r in W['r']]); d=ndimage.distance_transform_edt(g)
rs=np.random.default_rng(7); ys,xs=np.nonzero(d>2.5); pts=[]; out=[]
for j in rs.permutation(len(xs)):
    x=xs[j]+W['a0']+.5; y=ys[j]+W['b0']+.5
    if y<5 or any(math.hypot(x-p[0],y-p[1])<14 for p in pts): continue
    a=rs.uniform(-math.pi,math.pi); pts.append((x,y))
    out.append({'foot':[0,20,round(a,2)],'ev':"(()=>{const T=tmW().find(t=>t.mesh==='%s'); const q=tmInv(T,%.2f,%.2f); S.foot.s=q[0]; S.foot.l=q[1];})()"%(m,x,y)})
    if len(out)>=N: break
print(json.dumps(out))
