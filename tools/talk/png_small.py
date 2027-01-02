import sys,os,subprocess,zlib,struct,io,hashlib
from multiprocessing import Pool
import zopfli.png,numpy as np
from PIL import Image
def f(a):
    src,dst=a; b=open(src,'rb').read(); o=zopfli.png.optimize(b,num_iterations=2,num_iterations_large=1,keepchunks=('gAMA','sRGB','iCCP','cHRM','sBIT'))
    A,B=Image.open(io.BytesIO(b)),Image.open(io.BytesIO(o)); same=A.mode==B.mode and np.array_equal(np.array(A),np.array(B)) or np.array_equal(np.array(A.convert('RGBA')),np.array(B.convert('RGBA')))
    if same and len(o)<len(b): os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,'wb').write(o)
    return src,len(b),len(o),bool(same)
if __name__=='__main__':
    R='/home/user/merrily/'; J=[(R+d+x,'/home/user/w/png/'+d+x) for d in('art/','l3/') for x in os.listdir(R+d) if x.endswith('.png')]
    with Pool(3) as p:
        t=u=0
        for s,a,b,k in p.imap_unordered(f,sorted(J,key=lambda j:os.path.getsize(j[0]))): t+=a; u+=min(a,b) if k else a; print(s[20:],a,b,k,t-u,flush=True)
