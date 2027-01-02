# final packs for the game, squeezed to fit the canal page
import numpy as np, io
from PIL import Image
P=Image.open('plants.webp').convert('RGBA'); M=np.concatenate([np.fromfile(f'out/m{k}.f32','<f4').reshape(1024,1024,4) for k in range(7)])
alb=Image.fromarray((np.clip(M[...,:3],0,1)**(1/2.2)*255+0.5).astype('uint8')); h=Image.fromarray((M[...,3]*255+0.5).astype('uint8'))
P.save('p.webp','WEBP',quality=62,alpha_quality=55,method=6); alb.save('s.webp','WEBP',quality=68,method=6); h.save('h.webp','WEBP',quality=45,method=6)
alb.resize((512,3584)).save('m2.jpg',quality=88)
