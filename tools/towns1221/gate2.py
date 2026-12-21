import sys,numpy as np,math; sys.path.insert(0,'/home/user/work'); import mesh
P,UV,I,N=mesh.read('/home/user/merrily/art/town-ski.png'); sel=np.load('gsel.npy')
t1=np.array([-58.1,102.1]); t2=np.array([-54.7,95.2]); C=(t1+t2)/2
ROT=math.radians(float(sys.argv[1])); SH=np.array([float(sys.argv[2]),float(sys.argv[3])])
vs=np.unique(I[sel]); used_other=np.zeros(len(P),bool); used_other[np.unique(I[~sel])]=True
shared=vs[used_other[vs]]; print('shared verts',len(shared))
P=P.copy(); N=N.copy(); UV=UV.copy()
if len(shared):
    nid=np.arange(len(P),len(P)+len(shared)); mp=dict(zip(shared,nid))
    P=np.vstack([P,P[shared]]); N=np.vstack([N,N[shared]]); UV=np.vstack([UV,UV[shared]])
    Is=I[sel]; Is=np.vectorize(lambda v: mp.get(v,v))(Is); I=I.copy(); I[sel]=Is
vs=np.unique(I[sel]); cs,sn=math.cos(ROT),math.sin(ROT); R=np.array([[cs,-sn],[sn,cs]])
P[vs,:2]=(P[vs,:2]-C)@R.T+C+SH; P[vs,2]-=0.13
N[vs,:2]=N[vs,:2]@R.T
mesh.write(P,N,UV,I,'/home/user/work/town-ski.png')
print('new centre',C+SH, 'axis deg', math.degrees(math.atan2(*(t2-t1)[::-1]))+math.degrees(ROT))
