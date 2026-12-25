# the pages on the phone beside the shelf, as they lie under its glass: status bar and time from device.py, the island over it. python leaves.py
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from device import make
from PIL import Image,ImageDraw
P=[('kol','m-kol','3:20'),('selichos','m-sel','5:40'),('kinnos','m-kin','9:10'),('daf','m-daf','9:10'),('shalom',None,None)]
for n,cap,t in P:
    im=make(cap,t,S+f'cap3/leaf-{n}.png') if cap else Image.open(S+'cap3/shalom.png').convert('RGB')
    k=2;d=im.resize((1206*k//2,2622*k//2)).copy();g=ImageDraw.Draw(d);g.rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0))
    o=d.resize((520,1130),Image.LANCZOS);R,G_,B_=o.split();o=Image.merge('RGB',[c.point(lambda v,k=k:round(v*.93*k)) for c,k in((R,1),(G_,.975),(B_,.93))]);o.save(S+f'next21/leaf-{n}.webp',quality=84,method=6)
import glob,os;print({os.path.basename(f):os.path.getsize(f)//1024 for f in glob.glob(S+'next21/leaf-*.webp')})
