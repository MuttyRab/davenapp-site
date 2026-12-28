# the two pages of the last lines of Premium: a yahrzeit in the calendar, the list of cholim (captures: set18.cjs). As leaves.py
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from device import make
from PIL import Image,ImageDraw
for n,cap,t in(('yahrzeit','x-cal','8:20'),('cholim','x-chol','8:20')):
    im=make(cap,t,S+f'cap3/leaf-{n}.png');d=im.copy();ImageDraw.Draw(d).rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0))
    o=d.resize((520,1130),Image.LANCZOS);o=Image.merge('RGB',[c.point(lambda v,k=k:round(v*.93*k)) for c,k in zip(o.split(),(1,.975,.93))]);o.save(S+f'w23/assets/app/leaf-{n}.webp',quality=84,method=6)
