# the homepage's films: python films.py [shelf watch window]
import sys,os,glob,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/286183541315/scratchpad/';A='/home/user/davenapp-site/assets/film/'
F={'shelf':('track3/{}.png',1200,56),'watch':('turn3/{}.png',1200,58),'window-desk':('win/desk-{}.png',1382,58),'window-port':('win/port-{}.png',800,56),'gold':('gold/{}.png',1440,56)}
BIG={('shelf',0):2000,('shelf',39):2000,('watch',27):2000}                                # the pictures the camera rests on are drawn larger
TRACK4=False;GRAIN=.0045;QUAL=0
def glass(a,i,j=None):
    # the app screen is laid on afterwards from the capture itself, so the text is the app's own, sharp where the lens is
    import cv2,json
    h,w=a.shape[:2];j=j or json.load(open(S+(f'track4/{i if os.path.exists(S+f"track4/{i:03d}.json") else i//3*3:03d}.json' if TRACK4 else f'track3/{i:02d}.json')));c=j['c']
    if max(x for x,_ in c)<0 or min(x for x,_ in c)>1:return a
    s=cv2.imread(S+'cap3/shalom.png');cv2.rectangle(s,(603-186+54,40),(603+186-54,148),(0,0,0),-1)
    for x in(471,735):cv2.circle(s,(x,94),54,(0,0,0),-1,cv2.LINE_AA)
    s=s[:,:,::-1].astype(np.float32)/255;sh,sw=s.shape[:2];r=179;k=2 if w>1500 else 3;m=np.zeros((sh,sw),np.uint8);cv2.rectangle(m,(r,0),(sw-r,sh),255,-1);cv2.rectangle(m,(0,r),(sw,sh-r),255,-1)
    for x in(r,sw-r-1):
        for y in(r,sh-r-1):cv2.circle(m,(x,y),r,255,-1)
    m=m.astype(np.float32)/255;H=cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),np.float32([[x*w*k,y*h*k] for x,y in c]))
    f=max(1,sw/((c[1][0]-c[0][0])*w*k));lin=cv2.GaussianBlur(s**2.2,(0,0),f*.42)*m[...,None] if f>1 else s**2.2*m[...,None]
    L=cv2.resize(cv2.warpPerspective(lin,H,(w*k,h*k)),(w,h),interpolation=cv2.INTER_AREA);M=cv2.resize(cv2.warpPerspective(m,H,(w*k,h*k)),(w,h),interpolation=cv2.INTER_AREA)
    soft=(1-j['f'])*3.2*w/1200
    if soft>.25:L=cv2.GaussianBlur(L,(0,0),soft);M=cv2.GaussianBlur(M,(0,0),soft)
    return a*(1-M[...,None])+np.clip(L,0,1)**(1/2.2)*.93*np.array([1,.975,.93],np.float32)
PANES={}
def panes(k):
    # where the glass is: whatever is ever lit between the black bars of the window
    if k in PANES:return PANES[k]
    import cv2
    src=F[k][0];m=0
    for i in range(0,37,3):m=np.maximum(m,np.asarray(Image.open(S+src.format(f'{i:02d}')).convert('RGB'),np.float32).max(2)/255)
    lit=(m>.17).astype(np.uint8);lit=cv2.morphologyEx(lit,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n,lab,st,cen=cv2.connectedComponentsWithStats(lit,connectivity=4);h,w=lit.shape
    keep=np.zeros_like(lit)
    for j in range(1,n):
        x,y,a,b,area=st[j]
        if area>.004*h*w and area<.2*h*w and x>=GLASS[k][0]*w and x+a<=GLASS[k][1]*w and y+b<=GLASS[k][2]*h:keep|=cv2.medianBlur(cv2.morphologyEx((lab==j).astype(np.uint8)*255,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)),7)//255
    # the panes are plain shapes: every row is whole from side to side, but for the siddur standing at the foot of the lowest one
    n,lab,st,cen=cv2.connectedComponentsWithStats(keep,connectivity=4);low=max(range(1,n),key=lambda j:st[j][1]);keep[:]=0
    for j in range(1,n):
        q=(lab==j);x,y,a,b,_=st[j];c=q.sum(1);foot=y+b*(.6 if j==low else 1.1)
        for r in range(y,y+b):
            if y>st[1:,1].min()+5 and c[r]<.6*a:continue
            if r<foot:v=np.flatnonzero(q[r]);keep[r,v[0]:v[-1]+1]=1
            else:keep[r]|=q[r]
    PANES[k]=keep.astype(np.float32);return PANES[k]
GLASS={'window-desk':(.06,.44,.90),'window-port':(.19,.78,.76)}
def lens(a,k):
    # the room is in focus, the city is not: a round aperture, in linear light, only through the glass
    import cv2
    m=panes(k);r=6.2*a.shape[1]/1382*(1 if 'desk' in k else 1.9);R=int(r+2);y,x=np.mgrid[-R:R+1,-R:R+1];disc=np.clip(r+.5-np.hypot(x,y),0,1).astype(np.float32);disc/=disc.sum()
    l=a.astype(np.float32)**2.2;t=l.max(2);u=cv2.GaussianBlur(t*m,(0,0),r*2.6)/np.maximum(cv2.GaussianBlur(m,(0,0),r*2.6),1e-3);l=l*(1+1.5*np.clip((t-u-.12)/.3,0,1)*np.clip((.62-u)/.3,0,1))[...,None];f=lambda q:cv2.filter2D(q,-1,disc,borderType=cv2.BORDER_REPLICATE)
    b=f(l*m[...,None])/np.maximum(f(m),1e-3)[...,None];b=np.clip(b,0,1)**(1/2.2);g=cv2.GaussianBlur(m,(0,0),.7)[...,None];return a*(1-g)+b*g
def one(k,i):
    src,w,q=F[k];n=f'{i:02d}' if k!='gold' else i;w=BIG.get((k,i),w);p=S+src.format(n if k!='gold' else i[:-1]+'0'+i[-1]);o=A+f'{k}/{n}.avif'
    if not os.path.exists(p) or (os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(p)):return 0
    im=Image.open(p).convert('RGB');im=im.resize((w if 'port' not in str(i) or k!='gold' else 800,round(im.height*(w if 'port' not in str(i) or k!='gold' else 800)/im.width)),Image.LANCZOS)
    a=np.asarray(im,np.float32)/255;a=a**.93;a=a+.03*np.sin((a-.5)*np.pi)*.8          # open the shadows a touch, keep the snap
    if k=='gold':
        a=np.clip(a,0,1)
        if 'port' in i:a=a[-round(a.shape[1]*1000/800):]
        g=np.clip((a[...,0]-a[...,2]-.12)/.16,0,1)[...,None];l=a**1.42;l=l*np.array([.98,.97,.80],np.float32);y=l.mean(2,keepdims=True);l=y+(l-y)*.92;a=np.clip(a*g*1.08+(1-g)*l,0,1)
    if k.startswith('window') and 9<=i<=27:                                             # daylight a little warmer and clearer than the raw sky
        d=min(1,(i-8)/4,(28-i)/4);l=a.mean(2,keepdims=True);a=l+(a-l)*(1+.28*d);a=a*(1+np.array([.05,.012,-.055],np.float32)*d);a=np.clip(a,0,1);a=a*a*(3-2*a)*.22*d+a*(1-.22*d)
    if k.startswith('window'):a=lens(np.clip(a,0,1),k)
    if k=='shelf':a=glass(a,i)
    a=a+np.random.default_rng(i if isinstance(i,int) else 7).normal(0,GRAIN,a.shape[:2])[...,None]                  # a breath of grain against banding
    os.makedirs(A+k,exist_ok=True);Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(o,quality=QUAL or q,speed=5);return os.path.getsize(o)
for k in F:
    if len(sys.argv)>1 and not any(k.startswith(a) for a in sys.argv[1:]):continue
    n={'shelf':range(40),'watch':range(28),'gold':[f'{a}-{b}-{c}' for a in('ash','sef') for b in('desk','port') for c in range(9)]}.get(k,range(37))
    with ThreadPoolExecutor(3) as e:list(e.map(lambda i:one(k,i),n))
    f=glob.glob(A+k+'/*.avif');print(k,len(f),'files',sum(map(os.path.getsize,f))//1024,'KB')
