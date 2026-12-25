#!/usr/bin/env python3
# pack.py <folder with png> <folder for avif>: the pictures at the width the site draws them (1600 and 880, area filter, as in tools/roll.py), 4:4:4,
# at 41.5 dB or better against the picture they were made from; the site's own files are near 34 dB. The full-size PNGs stay on the disk
import sys,os,glob,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
a,b=sys.argv[1:3];os.makedirs(b,exist_ok=True);cv2.setNumThreads(1);W=dict(desk=1600,port=880)
def one(f):
    n=os.path.basename(f)[:-4];o=f"{b}/{n}.avif";w=W[n[:4]]
    if os.path.exists(o):return None
    m=np.asarray(Image.open(f).convert('RGB'))
    if m.shape[1]>w:m=cv2.resize(m,(w,round(m.shape[0]*w/m.shape[1]/2)*2),interpolation=cv2.INTER_AREA)
    for q in(86,90,94,97):
        Image.fromarray(m).save(o+'.part',format='AVIF',quality=q,subsampling='4:4:4',speed=5);d=np.asarray(Image.open(o+'.part').convert('RGB')).astype(float)-m;p=10*np.log10(65025/max(1e-9,(d**2).mean()))
        if p>=41.5:break
    os.replace(o+'.part',o);return p,os.path.getsize(o)
r=[x for x in T(min(8,os.cpu_count() or 4)).map(one,sorted(f for f in glob.glob(a+'/*.png') if '.part' not in f)) if x]
if r:print(f'{len(r)} masters, PSNR least {min(x[0] for x in r):.1f} dB, mean {sum(x[1] for x in r)/len(r)/1e3:.0f} KB',flush=True)
