# the page with Hebrew alone, as leaves.py makes the page with both: status bar, island, the light of the room
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from device import make
from PIL import Image,ImageDraw
def out(im,o,f):
    d=im.copy();ImageDraw.Draw(d).rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0));o_=d.resize((520,1130),Image.LANCZOS);Image.merge('RGB',[c.point(lambda v,k=k:round(v*f*k)) for c,k in zip(o_.split(),(1,.975,.93))]).save(S+'w30/assets/app/'+o,quality=84,method=6)
make('p-shalom-he','3:40',S+'cap3/leaf-shalom-he.png');make('p-shalom-bi','3:40',S+'cap3/leaf-shalom-bi.png')
out(Image.open(S+'cap3/leaf-shalom-he.png').convert('RGB'),'leaf-shalom-he.webp',.93)
import numpy as np
a=np.asarray(Image.open(S+'cap3/leaf-shalom-bi.png').convert('RGB'),int);b=np.asarray(Image.open(S+'cap3/shalom.png').convert('RGB'),int);print(a.shape,b.shape,np.abs(a-b).max(),(np.abs(a-b)>12).any(2).sum())
