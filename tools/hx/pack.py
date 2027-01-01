import numpy as np
from PIL import Image
import io
old=np.asarray(Image.open('/tmp/w/up/atlas.png').convert('RGBA')).astype('f4')/255
W=np.array([0.3,0.59,0.11]); PALE={0,1,2,5,6,16,18,19,20,21,22,40,41,42,44,45,46,47,48,49,51,52,53,54,55,58,59,60,61}
A=np.zeros((4096,4096,4),'f4'); ref={0:48,16:51,18:55,19:49,20:44,21:45,22:46,41:52,42:53,1:47,40:47,2:54}
def lum(c): a=c[...,3]>0.6; return float(((c[...,:3]**2)[a]@W).mean()) if a.any() else 0
for i in range(63):
    q=np.fromfile(f'out/c{i:02d}.f32','<f4').reshape(512,512,4).copy(); k=ref.get(i,i); y,x=(k//8)*512,(k%8)*512; o=lum(old[y:y+512,x:x+512]); n=float((q[...,:3][q[...,3]>0.6]@W).mean())
    s=o/n if o else 1; s=np.clip(s*(1 if i in PALE else 0.8),0.5,2.4); q[...,:3]=np.sqrt(np.clip(q[...,:3]*s,0,1)); print(i,round(o,2),round(n,2),round(float(s),2),end=' | '); y,x=(i//8)*512,(i%8)*512; A[y:y+512,x:x+512]=q
A[3584:,3584:]=old[3584:,3584:]
im=Image.fromarray((A*255+0.5).astype('uint8'),'RGBA')
for qv in (72,80): b=io.BytesIO(); im.save(b,'WEBP',quality=qv,alpha_quality=70,method=5); print(qv,len(b.getvalue()))
open('plants.webp','wb').write(b.getvalue())
M=np.concatenate([np.fromfile(f'out/m{k}.f32','<f4').reshape(1024,1024,4) for k in range(7)]); 
alb=Image.fromarray((np.clip(M[...,:3],0,1)**(1/2.2)*255+0.5).astype('uint8')); h=Image.fromarray((M[...,3]*255+0.5).astype('uint8'))
for n,i,q in (('surf.webp',alb,78),('surfh.webp',h,72)): i.save(n,'WEBP',quality=q,method=6)
