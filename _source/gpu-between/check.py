#!/usr/bin/env python3
# check.py <fetched folder> <folder for the PNGs>: unpacks every master, proves that its pixels are the ones that left the card, and says whether the disk may go
import sys,os,json,hashlib,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));a,b=sys.argv[1:3];os.makedirs(b,exist_ok=True);SIZE={'desk':(1600,900),'port':(1080,1000)};TINY=os.environ.get('TINY');ALL=os.environ.get('NAMES','').split() or open(H+'/frames.txt').read().split();bad=[];ok=0
for n in ALL:
    try:
        h,mode,w,t,x=open(f'{a}/full/{n}.sum').read().split();e=open(f'{a}/full/{n}.exr','rb').read();assert hashlib.sha256(e).hexdigest()==x,'other layers';im=Image.open(f'{a}/full/{n}.webp');im.load();im=im if im.mode==mode else im.convert(mode);assert im.size==(int(w),int(t))==(SIZE[n[:4]] if not TINY else tuple(v//10 for v in SIZE[n[:4]])),'size '+str(im.size)
        assert hashlib.sha256(repr((im.mode,im.size)).encode()+np.asarray(im).tobytes()).hexdigest()==h,'other pixels';assert np.asarray(im.convert('RGB')).std()>3,'empty';j=json.load(open(f'{a}/full/{n}.json'));assert {'c','f','screen','camera'}<=set(j),'its .json'
        if not os.path.exists(f'{b}/{n}.png'):im.save(f'{b}/{n}.part',format='PNG');os.replace(f'{b}/{n}.part',f'{b}/{n}.png');json.dump(j,open(f'{b}/{n}.json','w'));open(f'{b}/{n}.exr','wb').write(e)
        ok+=1
    except Exception as e:bad.append(f'{n}: {e}')
print(f'{ok} of {len(ALL)} lossless masters are here, every pixel as it left the card');print('\n'.join(bad[:12]));print('THE DISK IS NOT NEEDED ANY MORE' if not bad else 'KEEP THE DISK');sys.exit(bool(bad))
