# the wide wall behind the Tehillim letters, in the letters' own tone (see assets2.py num)
import numpy as np
from PIL import Image
S='/tmp/claude-0/s/286183541315/scratchpad/';A='/home/user/davenapp-site/assets/num/'
a=np.asarray(Image.open(S+'num3/wall.png').convert('RGB'),np.float32)/255;n=np.asarray(Image.open(S+'num3/13.png').convert('RGB'),np.float32)/255
x,y=1760-500,730-400;d=np.abs(a[y:y+800,x:x+1000]-n)*255;print('edges',d[:24].mean(),d[-24:].mean(),d[:,:24].mean(),d[:,-24:].mean())
g=np.random.default_rng(3).normal(0,.0035,a.shape[:2])[...,None];Image.fromarray((np.clip(a*1.12+g,0,1)*255+.5).astype(np.uint8)).save(A+'wall.avif',quality=58,speed=3)
import os;print(os.path.getsize(A+'wall.avif')//1024,'KB')
