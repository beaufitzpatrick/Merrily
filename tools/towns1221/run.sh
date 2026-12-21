#!/bin/bash
# mesh world sx n
cd /home/user/work; python3 pick.py $1 $4 > v_$1.json
WORLD=$2 MESH=$1 SX=$3 TAG=c_$1 WT=3500 VIEWS="$(cat v_$1.json)" timeout 900 node ttown.js 2>&1 | grep -v '^$' | tail -2
python3 -c "
from PIL import Image
import glob
fs=sorted(glob.glob('shots/c_$1_*.png'),key=lambda f:int(f.split('_')[-1][:-4]))
ims=[Image.open(f).resize((550,340)) for f in fs]
s=Image.new('RGB',(1100,340*((len(ims)+1)//2)))
for i,im in enumerate(ims): s.paste(im,((i%2)*550,(i//2)*340))
s.save('shots/c_$1.jpg',quality=85)"
