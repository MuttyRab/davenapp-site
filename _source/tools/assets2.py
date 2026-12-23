# encodes the second set of scenes. usage: assets2.py flame|glass|film|stills|sky|num|watch|leather|tiles [names]
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools')
from grade import *;import cv2,glob
from PIL import Image
A='/home/user/davenapp-site/assets/';what=sys.argv[1];only=[x for x in sys.argv[2:] if x!='draft'];DRAFT='draft' in sys.argv
ready=lambda j:DRAFT or os.path.exists(S+f'state/{j}.done')
RNG=np.random.default_rng(5)
def save(a,p,q=56,jpg=False,grain=.0045):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not isinstance(a,Image.Image):
        a=np.clip(a,0,1)
        if grain and a.shape[2]==3:a=np.clip(a+RNG.normal(0,grain,a.shape[:2])[...,None]*(1-a.mean(2,keepdims=True)),0,1)   # a breath of grain so dark walls do not band
        a=Image.fromarray((a*255+.5).astype(np.uint8))
    if jpg:a.convert('RGB').save(p,quality=80,optimize=True,progressive=True)
    else:a.save(p,quality=q,speed=4,subsampling='4:4:4' if a.mode=='RGBA' or q>=60 else '4:2:0')
    return os.path.getsize(p)//1024
def screen(n):
    s=cv2.imread(S+f'cap3/{n}.png');cv2.rectangle(s,(603-186+54,40),(603+186-54,148),(0,0,0),-1)
    for x in(471,735):cv2.circle(s,(x,94),54,(0,0,0),-1,cv2.LINE_AA)
    return s[:,:,::-1].astype(np.float32)/255
def rmask(h,w,r):
    k=4;m=np.zeros((h*k,w*k),np.uint8);R=r*k;cv2.rectangle(m,(R,0),(w*k-R-1,h*k),255,-1);cv2.rectangle(m,(0,R),(w*k,h*k-R-1),255,-1)
    for x in(R,w*k-R-1):
        for y in(R,h*k-R-1):cv2.circle(m,(x,y),R,255,-1)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def onto(img,s,c,r=179,b=.97,fall=0):
    # the screen gives its own light; what the glass reflects stays on top of it
    h,w=img.shape[:2];sh,sw=s.shape[:2];m=rmask(sh,sw,r);k=3
    if fall:s=s*(1-fall*np.linspace(0,1,sh,dtype=np.float32)[:,None,None])
    H=cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),np.float32([[x*w*k,y*h*k] for x,y in c]))
    L=(s**2.2)*m[...,None];a=cv2.warpPerspective(L,H,(w*k,h*k),flags=cv2.INTER_AREA);a=np.clip(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),0,1)**(1/2.2)*b
    mm=cv2.resize(cv2.warpPerspective(m,H,(w*k,h*k)),(w,h),interpolation=cv2.INTER_AREA)[...,None]
    g=np.minimum(img,.30)*mm+img*(1-mm);return 1-(1-g)*(1-a)
SCR={'day-tue':'tue','day-chan':'chan','day-purim':'purim','day-av':'av','day-teshuva':'teshuva','day-hoshana':'hoshana','lean':'reader','kos':'reader','lie':'zlist-dark','stack':'cal','teh':'tehillim','nun':'chan','share':'reader'}
def load(p):return np.asarray(Image.open(p).convert('RGB'),np.float32)/255
if what=='flame':
    N,W,H=16,120,300;st=np.zeros((H*3,N*W*3,3),np.float32);w,h=W*3,H*3
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=(h*.88-yy)/(h*.70);x=(xx-w/2)/w
    for i in range(N):
        t=2*np.pi*i/N;hh=1+.045*np.sin(t+.6)+.03*np.sin(2*t+2.1);u=v/hh;c=np.clip(u,0,1.2)
        dx=c**1.8*(.050*np.sin(t-1.6*c)+.034*np.sin(2*t+1.3-2.6*c)+.014*np.sin(3*t+.4-5*c))
        r=.150*np.clip(u+.05,0,None)**.40*np.clip(1.0-u,0,None)**.98*1.86*(1+.035*np.sin(2*t+c*4));r=np.where((u<-.05)|(u>1.02),0,r)
        # how deep a point sits inside the flame decides how much light it gives; the colour follows from that alone, as in a photograph
        q=np.clip(1-np.abs(x-dx)/np.maximum(r,1e-4),0,1)*(r>.004);fade=np.clip((1.02-c)/.55,0,1)
        body=np.clip((c-.03)/.24,0,1);body=body*body*(3-2*body);cone=np.exp(-((x-dx)/.040)**2-((c-.09)/.12)**2)
        I=(1-np.exp(-(q/.30)**1.35))*(.10+2.9*body)*(1-.55*cone)*(.42+.58*fade)
        col=1-np.exp(-I[...,None]*np.array([2.5,1.42,.74],np.float32));col=cv2.GaussianBlur(col,(0,0),w*.006)
        sk=np.exp(-((c-.035)/.055)**2)*np.clip(q*1.6,0,1);col+=sk[...,None]*np.array([.03,.05,.13],np.float32)
        halo=cv2.GaussianBlur(col,(0,0),w*.11)*.34*np.array([1,.60,.27],np.float32);st[:,i*w:(i+1)*w]=np.clip(col,0,1)+halo
    # nothing may touch the frame's own edge
    f=np.minimum(np.clip(np.minimum(xx,w-1-xx)/(w*.16),0,1),np.clip(np.minimum(yy,h-1-yy)/(h*.07),0,1));f=f*f*(3-2*f);st*=np.tile(f,(1,N))[...,None]
    o=cv2.resize(np.clip(st,0,1),(N*W,H),interpolation=cv2.INTER_AREA);np.save(S+'flame.npy',o[:, :W]);al=np.clip(o.max(2,keepdims=True)*1.02,0,1);al=np.where(al<.006,0,al);c=np.where(al>0,o/np.maximum(al,1e-3),0);print('flame',save(Image.fromarray((np.clip(np.concatenate([c,al],2),0,1)*255+.5).astype(np.uint8)),A+'art/flame.avif',66))
def bakeflames(img,F):
    f=np.load(S+'flame.npy');H,W=img.shape[:2];o=img.copy()
    for x,y,k in F:
        fh=k/.70*H;fw=fh*.4;q=cv2.resize(f,(max(2,round(fw)),max(2,round(fh))),interpolation=cv2.INTER_AREA);x0,y0=round(x*W-q.shape[1]/2),round(y*H-.88*q.shape[0]);a0,b0=max(0,x0),max(0,y0);a1,b1=min(W,x0+q.shape[1]),min(H,y0+q.shape[0])
        if a1>a0 and b1>b0:p=q[b0-y0:b1-y0,a0-x0:a1-x0];o[b0:b1,a0:a1]=1-(1-o[b0:b1,a0:a1])*(1-p)
    return o
if what=='glass':
    # live screens: rounded and with a clear margin, so the browser can lay them on the glass without a stepped edge
    for f in glob.glob(S+'cap3/*.png'):
        n=os.path.basename(f)[:-4]
        if n in('omer','pesach','flat'):continue
        s=cv2.resize(screen(n),(804,1748),interpolation=cv2.INTER_AREA);o=np.zeros((1760,816,4),np.float32);e=s[[0,-1]];o[...,:3]=0;o[6:-6,6:-6,:3]=s;o[:6,6:-6,:3]=s[0];o[-6:,6:-6,:3]=s[-1];o[:,:6,:3]=o[:,6:7,:3];o[:,-6:,:3]=o[:,-7:-6,:3];o[6:-6,6:-6,3]=rmask(1748,804,119)
        print(n,save(Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)),A+f'screens/{n}.avif',62))
if what=='film':
    for f in('desk','port'):
        F,G=exr(S+f'exr/{f}-fill.exr'),exr(S+f'exr/{f}-glow.exr');tot=0
        for i in range(44):
            if only and str(i) not in only:continue
            t=i/35*.86 if i<=35 else .86+(i-35)/8*.14;k=int(round(min(1,t/.86)*35))
            tot+=save(film(bloom(compose(F,G,exr(S+f'exr/{f}-s{k}of36.exr') if t<.95 else None,t))),A+f'day/{f}/{i:02d}.avif',52 if i<34 else 58,grain=.003 if i<34 else .006)
        print(f,tot,'KB')
if what=='night':
    for f in('desk','port'):
        F,G=exr(S+f'exr/{f}-fill.exr'),exr(S+f'exr/{f}-glow.exr');c=json.load(open(S+f'exr/{f}.json'))['c'];fl=json.load(open(S+f'exr/fl-{f}.json'))['f']
        for tag,(a,b) in {'':(F,G),'-fine':(exr(S+f'exr/hi-{f}-fill.exr'),exr(S+f'exr/hi-{f}-glow.exr'))}.items():
            if tag and not os.path.exists(S+f'exr/hi-{f}-glow.exr'):continue
            y=onto(np.clip(film(bloom(compose(a,b,None,1.0))),0,1),screen('fri-gate'),c);print('night',f,tag,save(y,A+f'art/night-{f}{tag}.avif',60,grain=.006))
            if f=='desk' and not tag:save(bakeflames(y,fl),A+'art/night-desk.jpg',jpg=True)
        for tag in('','-fine'):
            p='hi-' if tag else '';y=onto(np.clip(film(bloom(compose(exr(S+f'exr/{p}{f}-fill.exr'),0,exr(S+f'exr/{p}{f}-s0of36.exr'),0))),0,1),screen('fri-am'),c);print('day',f,save(y,A+f'art/day-{f}{tag}.avif',60))
            if f=='desk' and not tag:save(y,A+'art/day-desk.jpg',jpg=True)
        m=np.clip(film(bloom(compose(exr(S+f'exr/menorah-{f}-fill.exr'),exr(S+f'exr/menorah-{f}-glow.exr'),None,1.0))),0,1);print('menorah',save(m,A+f'art/menorah-{f}.avif',58,grain=.006))
        if f=='desk':save(bakeflames(m,json.load(open(S+'exr/menorah-desk.json'))['f']),A+'art/menorah-desk.jpg',jpg=True)
GRADE={'day-chan':(.92,1.10),'day-av':(.92,1.05)}
if what=='stills':
    for p in sorted(glob.glob(S+'look/st-*.png')):
        n=os.path.basename(p)[3:-4];base,f=n.rsplit('-',1)
        if (only and base not in only) or not ready('st-'+n):continue
        a=load(p);j=json.load(open(S+f'exr/st-{n}.json'));g,m=GRADE.get(base,(1,1));a=np.clip(a**g*m,0,1)
        a=np.asarray(Image.fromarray((a*255+.5).astype(np.uint8)).resize(((1920 if f=='desk' else 1000),round((1920 if f=='desk' else 1000)*a.shape[0]/a.shape[1])),Image.LANCZOS),np.float32)/255
        if 1:
            if 'c' in j:a=onto(a,screen(SCR[base]),j['c'],b=.93)
            if 'c2' in j:a=onto(a,screen('fri-am'),j['c2'],b=.93)
        q=save(a,A+f'art/{base}-{f}.avif',58);print(n,q)
        if f=='desk':save(bakeflames(a,[q for q in j.get('f',[]) if 'c' not in j or not min(p[0] for p in j['c'])<q[0]<max(p[0] for p in j['c'])]),A+f'art/{base}-desk.jpg',jpg=True)
        if base=='lie':
            m=np.asarray(Image.open(p).convert('RGB').resize((a.shape[1],a.shape[0]),Image.LANCZOS),np.float32)[:,::-1]/255;c=[[1-j['c'][z][0],j['c'][z][1]] for z in(1,0,3,2)];m=np.clip(m**.94*np.array([.96,1,1.06],np.float32),0,1);m=onto(m,screen('zlist'),c,b=.93);print('lie2',save(m,A+f'art/lie2-{f}.avif',58))
            if f=='desk':save(m,A+'art/lie2-desk.jpg',jpg=True)
def SUN(k,a):
    # low winter sun: glare round the disc, warm air under it, gilt on what stands near it
    P={'day':(.755,.10,1.0),'morning':(.111,.344,1.0),'late':(.803,.645,.55)}.get(k)
    if not P:return a
    x0,y0,g=P;H,W=a.shape[:2];y,x=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot(x/W-x0,(y/H-y0)*H/W)
    wide=np.exp(-(r/(.21 if k!='late' else .30))**1.2)[...,None];near=np.exp(-(r/.085)**1.05)[...,None];core=np.exp(-(r/.013)**2)[...,None];low=np.clip(((y/H)-.30)/.46,0,1)[...,None]**1.6*np.where(y/H<.785,1,.55)[...,None]
    l=a.mean(2,keepdims=True);warm=np.array([1.26,.99,.66],np.float32);a=a*(1-.62*wide*g)+l*warm*.62*wide*g
    a=a*(1-.42*low*g)+np.clip(l*1.10,0,1)*np.array([1.22,.98,.70],np.float32)*.42*low*g
    add=near*np.array([.62,.42,.20],np.float32)*g+np.exp(-(r/.040)**1.5)[...,None]*np.array([2.4,1.9,1.25],np.float32)*(g>.9)+wide*np.array([.10,.055,.012],np.float32)*g+core*1.2*g
    if k=='late':add*=np.where(y/H<.785,1,.25)[...,None]
    if k!='late':  # and its road across the water
        v=np.clip((y/H-.79)/.21,0,1);road=np.exp(-((x/W-x0)/(.035+.07*v))**2)*(y/H>.79)*(1-.55*v);add+=road[...,None]*(l/max(float(l[int(H*.82):].mean()),1e-3))**2.2*np.array([.50,.36,.19],np.float32)
    return 1-(1-np.clip(a,0,1))*np.exp(-add)
if what=='sky':
    # exponent (depth), saturation, how far the upper sky is brought down so the figures read
    G={'day':(2.0,1.6,.70),'morning':(1.9,1.5,.72),'late':(1.95,1.40,.76),'netz':(1.5,1.22,.80),'shkiah':(1.35,1.25,.84),'dawn':(1.15,1.15,.88),'dusk':(1.12,1.0,.92),'night':(1.0,1.05,1)}
    for k,(e,st,d) in G.items():
        p=S+f'look/sky2-{k}.png'
        if not (os.path.exists(p) and ready('sky2-'+k)):print('wait',k);continue
        a=load(p);a=a**e;y=np.linspace(0,1,a.shape[0],dtype=np.float32)[:,None,None];w=np.clip((.74-y)/.30,0,1);w=w*w*(3-2*w);a=a*(1-(1-d)*w);l=a.mean(2,keepdims=True);a=np.clip(l+(a-l)*st,0,1);a=SUN(k,a);print(k,save(a,A+f'art/sky-{k}.avif',58))
if what=='num':
    t=0
    for n in range(1,31):
        p=S+f'num3/{n}.png'
        if not os.path.exists(p):continue
        a=load(p);a=np.clip(a*1.12,0,1);i=Image.fromarray((a*255+.5).astype(np.uint8));t+=save(a,A+f'num/{n}.avif',56);t+=save(np.asarray(i.resize((400,320),Image.LANCZOS),np.float32)/255,A+f'num/small/{n}.avif',52)
    print('num',t)
def wonto(img,name,c):
    return onto(img,load(S+f'{name}') if '/' in name else np.asarray(Image.open(A+f'app/watch-{name}.webp').convert('RGB'),np.float32)/255,c,r=92)
if what=='watch':
    for f in('desk','port'):
        if ready('watchB-'+f):
            a=load(S+f'look/watch-{f}.png');a=np.clip(a**.90*np.array([1.06,1,.92],np.float32),0,1);a=wonto(a,'now',json.load(open(S+f'exr/watch-{f}.json'))['c']);print('watch',save(a,A+f'art/watch-{f}.avif',66,grain=.007))
            if f=='desk':save(a,A+'art/watch-desk.jpg',jpg=True)
        if ready('watch2B-'+f):
            a=load(S+f'look/watch2-{f}.png');a=np.clip(a**1.42*np.array([.94,.82,.66],np.float32),0,1);a=wonto(a,'siddur',json.load(open(S+f'exr/watch2-{f}.json'))['c']);print('wrist',save(a,A+f'art/wrist-{f}.avif',60))
            if f=='desk':save(a,A+'art/wrist-desk.jpg',jpg=True)
def mask(g,n,W):
    # where the gilding is, so a light can be passed along it
    m=(np.clip(g[...,0]*1.15,0,1)*255).astype(np.uint8);h=round(W*m.shape[0]/m.shape[1]);m=cv2.GaussianBlur(cv2.resize(m,(W,h),interpolation=cv2.INTER_AREA),(0,0),.7);a=np.full((h,W,4),255,np.uint8);a[...,3]=m;Image.fromarray(a).save(A+f'art/{n}-mask.webp',quality=1,alpha_quality=60,method=6)
if what=='leather':
    for w in('ash','sef'):
        i=load(S+f'stone/d-{w}-port.png');mask(np.clip((i[...,0]-i[...,2]-.16)/.16,0,1)[...,None],f'{w}-port',750)
    p=S+'stone/d-blank-desk.png'
    if os.path.exists(p):a=load(p);a=np.clip(a**1.25*np.array([1.0,.84,.68],np.float32)*.92,0,1);print('leather',save(a,A+'art/leather.avif',50))
    for w in('ash','sef'):
        if not os.path.exists(S+f'state/slateB-{w}.done'):continue
        i=load(S+f'stone/d-{w}-desk.png');g=np.clip((i[...,0]-i[...,2]-.16)/.16,0,1)[...,None];i=i*g*np.array([1.04,1,.94],np.float32)+(1-g)*i**1.16*np.array([1.06,.88,.70],np.float32);print(w,save(i,A+f'art/{w}-desk.avif',56),i.shape);mask(g,f'{w}-desk',1440);save(i,A+f'art/{w}-desk.jpg',jpg=True)
def crop(a,w,h,cx=.5,cy=.5,z=1):
    i=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8));W,H=i.size;k=min(W/w,H/h)/z;cw,ch=w*k,h*k;x=min(max(cx*W-cw/2,0),W-cw);y=min(max(cy*H-ch/2,0),H-ch);return np.asarray(i.crop((round(x),round(y),round(x+cw),round(y+ch))).resize((w,h),Image.LANCZOS),np.float32)/255
if what=='tiles':
    J=lambda n:json.load(open(S+f'exr/{n}.json'))
    def still(n,scr=None):
        j=J('st-'+n+'-port');a=load(S+f'look/st-{n}-port.png');return onto(a,screen(scr or SCR[n]),j['c'],b=.93)
    def lift(a,h):
        # the table goes on below the picture and into the dark, where the name of the guide stands
        n=h-a.shape[0];b=cv2.GaussianBlur(np.repeat(a[-6:].mean(0,keepdims=True),n,0),(0,0),9)*np.linspace(1,.35,n,dtype=np.float32)[:,None,None];return np.concatenate([a,b])
    T={'iphone':lambda:lift(crop(still('lean','fri-am'),560,600,.56,.98,1.02),760),'zmanim':lambda:crop(load(S+'win/port-30.png'),560,760,.5,.62,1.12),
       'tehillim':lambda:crop(load(S+'num3/1.png'),560,760,.5,.5),
       'watch':lambda:crop(wonto(np.clip(load(S+'look/watch2-port.png')**1.42*np.array([.94,.82,.66],np.float32),0,1),'now',J('watch2-port')['c']),560,760,.5,.72,1.1),
       'chanukah':lambda:crop(bakeflames(np.clip(film(bloom(compose(exr(S+'exr/menorah-port-fill.exr'),exr(S+'exr/menorah-port-glow.exr'),None,1.0))),0,1),J('menorah-port')['f']),560,760,.5,.6)}
    for k,f in T.items():
        if only and k not in only:continue
        try:print(k,save(f(),A+f'art/tile-{k}.avif',58))
        except FileNotFoundError as e:print('wait',k,e.filename)
if what=='books':
    for f in('desk','port'):
        a=load(S+f'look/free-{f}.png');a=onto(a,screen('reader'),json.load(open(S+f'exr/free-{f}.json'))['c'],b=.87,fall=.2);print('free',save(a,A+f'art/free-{f}.avif',60))
        if f=='desk':save(a,A+'art/free-desk.jpg',jpg=True)
if what=='candle':
    # one candle for counting with: ivory wax lit from its own flame, and the same flame as everywhere else
    W,H=300,438;y=np.clip(film(exr(S+'exr/candle.exr')*np.array([3.0,1.95,1.02],np.float32)),0,1);h0=round(y.shape[1]*H/W);print(y.shape)
    y=cv2.resize(y[:h0],(W,H),interpolation=cv2.INTER_AREA);l=y.max(2);top=int(150*H/438);y[:top]=0;v=np.clip((np.arange(H)-top)/(H-top),0,1)[:,None,None];y=y*(1.25-.75*v**.7)
    y=np.clip(y,0,1);a=np.clip(l*1.6-.02,0,1);a[:top]=0;base=np.zeros((H,W,3),np.float32);f=bakeflames(base,[(.4985,(top-1)/H,.335)]);yy,xx=np.mgrid[0:H,0:W];g=np.exp(-(((xx-W/2)/62)**2+((yy-top+45)/80)**2)*1.2)[...,None]*np.array([.42,.22,.07],np.float32)
    e=np.minimum(np.clip(np.minimum(xx,W-1-xx)/40,0,1),np.clip(yy/30,0,1))[...,None];o=1-(1-y)*(1-f)*(1-g*e*(1-a[...,None]*.6));A2=np.clip(np.maximum(a,o.max(2)),0,1);A2=np.where(A2<.01,0,A2)
    Image.fromarray((np.dstack([np.clip(o/np.maximum(A2,.02)[...,None],0,1),A2])*255+.5).astype(np.uint8)).save(A+'art/candle.avif',quality=62)
