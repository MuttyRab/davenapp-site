# The two app pages on the held phone (captures: tools/set41.cjs), with the phone's own status line.
import sys;S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from device import make
from PIL import Image,ImageDraw
for n in('teh','hag'):
    d=make('q-'+n,'8:10',S+f'cap3/leaf-{n}.png').copy();ImageDraw.Draw(d).rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0));d.save(S+f'handp/s-{n}.png')
