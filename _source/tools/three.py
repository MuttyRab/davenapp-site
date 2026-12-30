# the guide's three questions: device screens from cap/on-*.png, set on the three rendered phones, cut in thirds.   three.py <render.png> [draft]
import sys,json;A=sys.argv[1:];sys.argv=['assets2.py','none'];S='/tmp/claude-0/s/286183541315/scratchpad/';sys.path.insert(0,S+'tools')
from PIL import Image,ImageDraw
import numpy as np,cv2
from device import make
import re
ns={};src=open(S+'tools/assets2.py').read();exec("import cv2,numpy as np\n"+src[src.index('def rmask'):src.index('SCR=')],ns)
def screen(k):
    p=S+f'cap/on-{k}.png';i=Image.open(p).convert('RGB');assert i.size==(1206,2334),i.size
    c=Image.new('RGB',(1206,2436),i.getpixel((600,2330)));c.paste(i,(0,0));c.save(S+f'cap/onf-{k}.png');o=make(f'onf-{k}','9:10',S+f'cap3/on-{k}.png')
    d=ImageDraw.Draw(o);d.rounded_rectangle((603-210,2622-39,603+210,2622-24),8,fill=(24,24,22));o.save(S+f'cap3/on-{k}.png')
    s=np.array(o);cv2.rectangle(s,(471,40),(735,148),(0,0,0),-1);[cv2.circle(s,(x,94),54,(0,0,0),-1,cv2.LINE_AA) for x in(471,735)];return s.astype(np.float32)/255
a=np.asarray(Image.open(A[0]).convert('RGB'),np.float32)/255;C=json.load(open(A[0][:-4]+'.json'))
for k in(1,2,3):a=ns['onto'](a,screen(k),C[k-1],b=.95)
im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8));im.save(S+'three/all.png');W,H=im.size
if 'draft' not in A:
    for k in range(3):im.crop((W*k//3,0,W*(k+1)//3,H)).save(f'/tmp/claude-0/s/286183541315/scratchpad/w21/assets/art/ask-{k+1}.avif',quality=62,speed=3)
