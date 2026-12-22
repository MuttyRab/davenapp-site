# the homepage's films: python films.py [shelf watch window]
import sys,os,glob,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/286183541315/scratchpad/';A='/home/user/davenapp-site/assets/film/'
F={'shelf':('track/{}.png',1200,56),'watch':('turn/{}.png',988,58),'window-desk':('win/desk-{}.png',1382,58),'window-port':('win/port-{}.png',800,56)}
def one(k,i):
    src,w,q=F[k];p=S+src.format(f'{i:02d}');o=A+f'{k}/{i:02d}.avif'
    if not os.path.exists(p) or (os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(p)):return 0
    im=Image.open(p).convert('RGB');im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if im.width!=w else im
    a=np.asarray(im,np.float32)/255;a=a**.93;a=a+.03*np.sin((a-.5)*np.pi)*.8          # open the shadows a touch, keep the snap
    if k.startswith('window') and 9<=i<=27:                                             # daylight a little warmer and clearer than the raw sky
        d=min(1,(i-8)/4,(28-i)/4);l=a.mean(2,keepdims=True);a=l+(a-l)*(1+.28*d);a=a*(1+np.array([.05,.012,-.055],np.float32)*d);a=np.clip(a,0,1);a=a*a*(3-2*a)*.22*d+a*(1-.22*d)
    a+=np.random.default_rng(i).normal(0,.0045,a.shape[:2])[...,None]                  # a breath of grain against banding
    os.makedirs(A+k,exist_ok=True);Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(o,quality=q,speed=5);return os.path.getsize(o)
for k in F:
    if len(sys.argv)>1 and not any(k.startswith(a) for a in sys.argv[1:]):continue
    n={'shelf':40,'watch':28}.get(k,37)
    with ThreadPoolExecutor(3) as e:list(e.map(lambda i:one(k,i),range(n)))
    f=glob.glob(A+k+'/*.avif');print(k,len(f),'files',sum(map(os.path.getsize,f))//1024,'KB')
