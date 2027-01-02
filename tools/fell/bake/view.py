import numpy as np,sys; from PIL import Image
def shade(H,c=2.,L=(-.55,.62,-.35)):
    gz,gx=np.gradient(H,c); n=np.stack([-gx,np.ones_like(H),-gz],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); l=np.array(L)/np.linalg.norm(L); return np.clip(n@l,0,1)
