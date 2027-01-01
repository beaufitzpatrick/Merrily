import numpy as np,sys,glob,os
from PIL import Image
def load(i):
    f=f'out/c{i:02d}.f32'
    return np.fromfile(f,'<f4').reshape(512,512,4) if os.path.exists(f) else None
if __name__=='__main__':
    ids=[int(x) for x in sys.argv[3:]] or range(64); S=int(sys.argv[2]); n=8 if len(ids)>16 else 4
    c=np.zeros((((len(ids)+n-1)//n)*S,n*S,3),np.uint8)
    for k,i in enumerate(ids):
        a=load(i)
        if a is None: continue
        bg=np.array([0.10,0.13,0.18]); im=np.clip(a[...,:3],0,1)*a[...,3:]+bg*(1-a[...,3:]); im=Image.fromarray((np.clip(im,0,1)**(1/2.2)*255).astype('uint8')).resize((S,S),Image.LANCZOS); y,x=divmod(k,n); c[y*S:y*S+S,x*S:x*S+S]=np.array(im)
    Image.fromarray(c).save(sys.argv[1],quality=88)
