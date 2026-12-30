# The two app pages on the held phone (captures: tools/set41.cjs), with the phone's own status line.
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from device import make
from PIL import Image,ImageDraw
for n in('teh','hag'):
    d=make('q-'+n,'8:10',S+f'cap3/leaf-{n}.png').copy();ImageDraw.Draw(d).rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0));d.save(S+f'handp/s-{n}.png')
# the same two pages for the site, as every other phone's (leaves2.py), sharp enough for a laptop's fine screen
for n in('teh','hag'):
    o=Image.open(S+f'handp/s-{n}.png').convert('RGB').resize((780,1695),Image.LANCZOS);o=Image.merge('RGB',[c.point(lambda v,k=k:round(v*.93*k)) for c,k in zip(o.split(),(1,.975,.93))]);o.save(S+f'w52/assets/app/leaf-{n}.webp',quality=84,method=6)
