import sys,glob,numpy as np; from PIL import Image
for a in sorted(glob.glob(sys.argv[1]+'/*_a.png')):
    x,y=[np.asarray(Image.open(f).convert('RGB')).astype(int) for f in (a,a.replace('_a.png','_b.png'))]; d=abs(x-y).max(2); print(a.split('/')[-1],'max',d.max(),'over 8:',(d>8).sum(),'over 30:',(d>30).sum(),'of',d.size)
