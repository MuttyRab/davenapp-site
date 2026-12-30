# the daf at the full size of its capture: the camera goes up to it until it can be read. python leafdaf.py <out>
import sys,os;S='/tmp/claude-0/s/286183541315/scratchpad/'
from PIL import Image,ImageDraw
im=Image.open(S+'cap3/leaf-daf.png').convert('RGB');print(im.size)
d=im.resize((1206,2622),Image.LANCZOS);g=ImageDraw.Draw(d);g.rounded_rectangle((603-186,40,603+186,148),54,fill=(0,0,0))
o=d.resize((1040,2260),Image.LANCZOS);o=Image.merge('RGB',[c.point(lambda v,k=k:round(v*.93*k)) for c,k in zip(o.split(),(1,.975,.93))])
o.save(sys.argv[1]+'.t','WEBP',quality=78,method=6);os.replace(sys.argv[1]+'.t',sys.argv[1]);print(os.path.getsize(sys.argv[1])//1024,'KB')
