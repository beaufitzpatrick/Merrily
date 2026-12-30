# the four sharpened faces side by side in one small picture, art/hx/faces.webp, and where each goes
import numpy as np,json,os; from PIL import Image
at={};L=[];y=0
for n in ('suit','stub','vest','scarf'):
    z=np.load(f'/tmp/w/hd/crop_{n}.npz'); c=z['c']; h,w=c.shape[:2]; at['a'+n]=[0,y,w,h,int(z['at'][0]),int(z['at'][1])]; L.append((y,c)); y+=h
W=max(c.shape[1] for _,c in L); o=np.zeros((y,W,3),np.uint8)
for q,c in L: o[q:q+c.shape[0],:c.shape[1]]=c
os.makedirs('/tmp/w/srv/art/hx',exist_ok=True); Image.fromarray(o).save('/tmp/w/srv/art/hx/faces.webp',quality=90,method=6); print(json.dumps(at),o.shape,os.path.getsize('/tmp/w/srv/art/hx/faces.webp'))
