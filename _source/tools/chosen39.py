# the calendar with the day of the yahrzeit chosen (capture: set39b.cjs), made exactly as leaf-eve-yahrzeit was
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from device import make
from PIL import Image,ImageDraw
import numpy as np
def leaf(cap,out,**k):
    im=make(cap,'6:20',out);d=im.copy();ImageDraw.Draw(d).rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0));return d.resize((520,1130),Image.LANCZOS)
ref=np.asarray(Image.open(S+'w39/assets/app/leaf-eve-yahrzeit.webp').convert('RGB')).astype(int)
a=np.asarray(leaf('e-yahr0',S+'v/tmp/lv0.png')).astype(int);print('the same page as it stands on the site: mean',np.abs(a-ref).mean(),'max',np.abs(a-ref).max(),a.shape)
# the tone it was given there
for c in range(3):
    m=a[...,c]>60;print(np.median(ref[...,c][m]/a[...,c][m]),end=' ')
o=leaf('e-yahr20',S+'cap3/eve-chosen.png');b=np.asarray(o).astype(int);d=np.abs(b-a).max(2)>20;ys,xs=np.where(d);print('\nwhat the tap changes: x',xs.min(),xs.max(),'y',ys.min(),ys.max());o.save(S+'w39/assets/app/leaf-eve-chosen.webp',quality=88,method=6)
rows=np.where(d.any(1))[0];print([ (int(g[0]),int(g[-1])) for g in np.split(rows,np.where(np.diff(rows)>12)[0]+1)])
