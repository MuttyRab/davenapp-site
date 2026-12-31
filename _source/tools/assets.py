# turns renders into site assets. usage: assets.py day|screens|spin|art|num [draft]
import sys;sys.path.insert(0,'/tmp/claude-0/s/286183541315/scratchpad/tools')
from grade import *;import cv2,glob
from PIL import Image,ImageFilter
from prev import warp
A='/home/user/davenapp-site/assets/'
what=sys.argv[1];draft='draft' in sys.argv
def save(a,p,q=52,jpg=False):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    i=a if isinstance(a,Image.Image) else Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
    if jpg:i.convert('RGB').save(p,quality=80,optimize=True,progressive=True)
    else:i.save(p,quality=q,speed=4)
def glass(n,w=804):
    s=cv2.imread(S+f'cap3/{n}.png');k=1206
    cv2.rectangle(s,(603-186+54,40),(603+186-54,148),(0,0,0),-1);cv2.circle(s,(471,94),54,(0,0,0),-1,cv2.LINE_AA);cv2.circle(s,(735,94),54,(0,0,0),-1,cv2.LINE_AA)
    return Image.fromarray(cv2.resize(s,(w,round(s.shape[0]*w/1206)),interpolation=cv2.INTER_AREA)[:,:,::-1])
def wwarp(img,scr,c):
    # a watch face, rounded like the glass, onto its corners
    h,w=img.shape[:2];s=np.asarray(Image.open(scr).convert('RGB'),np.float32)/255;sh,sw=s.shape[:2];m=np.zeros((sh,sw),np.float32);r=92
    cv2.rectangle(m,(r,0),(sw-r,sh),1,-1);cv2.rectangle(m,(0,r),(sw,sh-r),1,-1)
    for x in(r,sw-r):
        for y in(r,sh-r):cv2.circle(m,(x,y),r,1,-1)
    k=2;H=cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),np.float32([[x*w*k,y*h*k] for x,y in c]))
    a=cv2.warpPerspective(s*m[...,None],H,(w*k,h*k),flags=cv2.INTER_CUBIC);mm=cv2.warpPerspective(m,H,(w*k,h*k));a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);mm=cv2.resize(mm,(w,h),interpolation=cv2.INTER_AREA)[...,None];return img*(1-mm)+a
if what=='screens':
    for f in glob.glob(S+'cap3/*.png'):
        n=os.path.basename(f)[:-4]
        if n in('omer','pesach','reader','zlist','zlist-dark','cal','tehillim','flat'):continue
        save(glass(n),A+f'screens/{n}-804.avif',60);print(n,os.path.getsize(A+f'screens/{n}-804.avif')//1024)
if what=='day':
    for f in ('desk','port'):
        if len(sys.argv)>2 and sys.argv[-1] in('desk','port') and sys.argv[-1]!=f:continue
        J=json.load(open(S+f'exr/{f}.json'));F=exr(S+f'exr/{f}-fill.exr');C=exr(S+f'exr/{f}-candles.exr')
        have=sorted(int(os.path.basename(p).split('-s')[1].split('of')[0]) for p in glob.glob(S+f'exr/{f}-s*of36.exr'));tot=0
        for i in range(44):
            t=i/35*.86 if i<=35 else .86+(i-35)/8*.14
            # sun pass index by the same fraction of the day; it has set by t=.95
            u=min(1,t/.86)*35;k=int(round(u))
            if k not in have:k=min(have,key=lambda z:abs(z-k))
            x=compose(F,C,exr(S+f'exr/{f}-s{k}of36.exr') if t<.95 else None,t);y=film(bloom(x))
            p=A+f'day/{f}/{i:02d}.avif';save(y,p,50);tot+=os.path.getsize(p)
            if i==0:
                z=warp(y,S+'cap3/fri-am.png',J['c']);save(z,A+f'art/day-{f}.avif',62)
                if f=='desk':save(z,A+'art/day-desk.jpg',jpg=True)
            if i==43:
                z=warp(y,S+'cap3/fri-gate.png',J['c']);save(z,A+f'art/night-{f}.avif',60)
                if f=='desk':save(z,A+'art/night-desk.jpg',jpg=True)
        print(f,have,tot//1024,'KB')
if what=='spin':
    tot=0
    for p in sorted(glob.glob(S+'spin/??.png')):
        n=os.path.basename(p)[:2];i=Image.open(p).convert('RGBA');save(i,A+f'spin/{n}.avif',52);tot+=os.path.getsize(A+f'spin/{n}.avif')
        if n=='00':
            C=json.load(open(S+'exr/spin.json'))['0']['c'];r=np.asarray(i,np.float32)/255
            z=warp(r[...,:3],S+'cap3/chan.png',C);save(Image.fromarray((np.dstack([np.clip(z,0,1),r[...,3]])*255).astype(np.uint8)),A+'spin/still.avif',60)
    print('spin',tot//1024)
if what=='num':
    tot=0
    for p in glob.glob(S+'num/*.png'):
        n=os.path.basename(p)[:-4];i=Image.open(p).convert('RGBA').resize((1000,800),Image.LANCZOS);save(i,A+f'num/{n}.avif',50);tot+=os.path.getsize(A+f'num/{n}.avif')
    print('num',tot//1024)
GR={'night':(.95,1.35),'dawn':(1.15,.92),'netz':(1.25,.95),'day':(1.9,.80),'late':(1.7,.92),'shkiah':(1.2,.95),'dusk':(1.15,.9)}
def blur(a,r):
    return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
TINT={'day':(.84,.98,1.1),'late':(1.04,.92,.74)}
def sky(k):
    a=np.asarray(Image.open(S+f'look/sky-{k}.png').convert('RGB').resize((2000,900),Image.LANCZOS),np.float32)/255;g,m=GR[k];lum=a.mean(2,keepdims=True)
    hot=np.clip((a.min(2,keepdims=True)-.80)/.18,0,1) if k in('netz','shkiah') else 0
    if k=='late':
        y,x=np.mgrid[0:900,0:2000];h=(a.min(2)>.86)&(y<630);hot=blur(np.repeat(h[...,None],3,2).astype(np.float32),2)[...,:1]*0+np.clip((a.min(2,keepdims=True)-.86)/.1,0,1)*(y<630)[...,None]
    a=a**g*m*np.array(TINT.get(k,(1,1,1)),np.float32)
    y=np.linspace(0,1,900,dtype=np.float32)[:,None,None];dk=.52 if k in('netz','shkiah','late') else .74;a=a*(dk+(1-dk)*np.clip((y-.52)/.17,0,1)**1.6)   # the upper sky carries the time in type
    a=a*(1-hot)+hot*np.array([1,.945,.80],np.float32)
    if k in('netz','late','shkiah'):
        d=np.repeat(np.clip(hot,0,1),3,2)
        for r,w in((8,.55),(34,.9),(120,1.5)):a=1-(1-np.clip(a,0,1))*(1-np.clip(blur(d,r)*w,0,1)*np.array([1,.72,.40],np.float32))
    a=np.clip(a,0,1)+np.random.default_rng(1).normal(0,.0035,a.shape[:2])[...,None];save(a,A+f'art/sky-{k}.avif',50)
if what=='sky':
    for k in GR:sky(k)
def menorah(f): return film(bloom(compose(exr(S+f'exr/menorah-{f}-fill.exr'),exr(S+f'exr/menorah-{f}-candles.exr'),None,1.0)))
if what=='art':
    def put(src,name,desk,size=None,q=52):
        if not os.path.exists(src):print('missing',src);return
        i=Image.open(src).convert('RGB');
        if size:i=i.resize(size,Image.LANCZOS)
        save(i,A+f'art/{name}.avif',q)
        if desk:save(i,A+f'art/{name}.jpg',jpg=True)
        print(name,os.path.getsize(A+f'art/{name}.avif')//1024)
    for w in('ash','sef'):
        put(S+f'stone/r-{w}-desk.png',f'{w}-desk',True,(1920,1180));put(S+f'stone/r-{w}-port.png',f'{w}-port',False,(1000,1940))
    for k in('night','dawn','netz','day','late','shkiah','dusk'):sky(k)
    put(S+'look/watch-desk.png','watch-desk',True,(1920,1080));put(S+'look/watch-port.png','watch-port',False,(1000,1200))
    for f,z in(('desk',(1300,1500)),('port',(1000,1160))):
        if os.path.exists(S+f'exr/menorah-{f}-candles.exr'):
            m=menorah(f);save(m,A+f'art/menorah-{f}.avif',56);print('menorah',f)
            if f=='desk':save(m,A+'art/menorah-desk.jpg',jpg=True)
        p=S+f'look/flat-{f}.png'
        if os.path.exists(p):
            r=np.asarray(Image.open(p).convert('RGB').resize(z,Image.LANCZOS),np.float32)/255
            z2=warp(r,S+'cap3/flat.png',json.load(open(S+f'exr/flat-{f}.json'))['c'],.96);save(z2,A+f'art/flat-{f}.avif',58);
            if f=='desk':save(z2,A+'art/flat-desk.jpg',jpg=True)

SP=lambda:json.load(open(S+'exr/spin.json'))
if what=='phones':
    for n,k in(('zlist-dark',29),('cal',3),('zlist',0),('tehillim',0),('chan',3)):
        i=Image.open(S+f'spin/{k:02d}.png').convert('RGBA');r=np.asarray(i,np.float32)/255;z=warp(r[...,:3],S+f'cap3/{n}.png',SP()[str(k)]['c'])
        save(Image.fromarray((np.dstack([np.clip(z,0,1),r[...,3]])*255).astype(np.uint8)),A+f'art/phone-{n}.avif',62);print(n,os.path.getsize(A+f'art/phone-{n}.avif')//1024)
def near(f,t):
    k=round(min(1,t/.86)*35);have=[int(os.path.basename(p).split('-s')[1].split('of')[0]) for p in glob.glob(S+f'exr/{f}-s*of36.exr')];return min(have,key=lambda z:abs(z-k))
def shotat(f,t,scr,flip=False):
    c=json.load(open(S+f'exr/{f}.json'))['c'];x=compose(exr(S+f'exr/{f}-fill.exr'),exr(S+f'exr/{f}-candles.exr'),exr(S+f'exr/{f}-s{near(f,t)}of36.exr') if t<.95 else None,t);y=film(bloom(x))
    if flip:y=y[:,::-1].copy();c=[[1-c[k][0],c[k][1]] for k in(1,0,3,2)]
    return np.clip(warp(y,S+f'cap3/{scr}.png',c),0,1)
def crop(a,w,h,cx=.5,cy=.5,z=1):
    i=a if isinstance(a,Image.Image) else Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8));W,H=i.size;k=min(W/w,H/h)/z;cw,ch=w*k,h*k;x=min(max(cx*W-cw/2,0),W-cw);y=min(max(cy*H-ch/2,0),H-ch);return i.crop((round(x),round(y),round(x+cw),round(y+ch))).resize((w,h),Image.LANCZOS)
if what=='covers':
    for f in('desk','port'):
        for n,t,fl in(('iphone',.24,False),('he',.62,True)):
            a=shotat(f,t,'reader',fl);save(a,A+f'art/{n}-{f}.avif',58)
            if f=='desk':save(a,A+f'art/{n}-desk.jpg',jpg=True)
        if os.path.exists(S+f'look/watch2-{f}.png'):
            r=np.asarray(Image.open(S+f'look/watch2-{f}.png').convert('RGB'),np.float32)/255;r=np.clip(r,0,1)**1.5*np.array([.9,.78,.61],np.float32);a=wwarp(r,'/home/user/davenapp-site/assets/app/watch-siddur.webp',json.load(open(S+f'exr/watch2-{f}.json'))['c']);save(a,A+f'art/wrist-{f}.avif',56)
            if f=='desk':save(a,A+'art/wrist-desk.jpg',jpg=True)
        if os.path.exists(S+f'look/wall-{f}.png'):
            i=np.asarray(Image.open(S+f'look/wall-{f}.png').convert('RGB'),np.float32)/255;i=np.clip(i,0,1)**1.12*np.array([.98,.80,.58],np.float32);save(i,A+f'art/wall-{f}.avif',48)
            if f=='desk':save(i,A+'art/wall-desk.jpg',jpg=True)
    if os.path.exists(S+'exr/candle.exr'):
        y=np.clip(film(bloom(exr(S+'exr/candle.exr')*np.array([2.5,1.36,.56],np.float32))),0,1);a=np.clip(y.max(2)*1.25-.012,0,1);save(Image.fromarray((np.dstack([np.clip(y/np.maximum(a,.02)[...,None],0,1),a])*255).astype(np.uint8)).crop((0,0,600,876)).resize((300,438),Image.LANCZOS),A+'art/candle.avif',60)
if what=='tiles':
    T={'iphone':lambda:crop(shotat('port',.24,'reader'),560,760,.5,.62,1.05),
    'zmanim':lambda:crop(Image.open(A+'art/sky-netz.avif').convert('RGB'),560,760,.29,1),
    'chanukah':lambda:crop(menorah('port'),560,760,.5,.6),
    'tehillim':lambda:tnum()}
    def tnum():
        bg=np.zeros((760,560,3),np.float32);yy,xx=np.mgrid[0:760,0:560];g=np.exp(-(((xx-280)/250)**2+((yy-330)/280)**2))[...,None];bg=np.array([15,12,8],np.float32)/255+g*np.array([.20,.135,.05],np.float32)
        i=Image.fromarray((bg*255).astype(np.uint8)).convert('RGBA');n=Image.open(S+'num/1.png').resize((760,608),Image.LANCZOS);i.alpha_composite(n,(0,0),(100,0)) if False else i.paste(n,(-95,30),n);return i.convert('RGB')
    def tw():
        r=np.asarray(Image.open(S+'look/watch-port.png').convert('RGB'),np.float32)/255;return crop(wwarp(r,'/home/user/davenapp-site/assets/app/watch-now.webp',json.load(open(S+'exr/watch-port.json'))['c']),560,760,.5,.72,1.1)
    T['watch']=tw
    for k,f in T.items():
        try:save(f(),A+f'art/tile-{k}.avif',55);print(k,os.path.getsize(A+f'art/tile-{k}.avif')//1024)
        except FileNotFoundError as e:print('missing',e.filename)

if what=='fine':
    for f in('desk','port'):
        for n,t,k,fl in(('iphone',.24,10,False),('he',.62,25,True)):
            if not os.path.exists(S+f'exr/hi-{f}-s{k}of36.exr') or not os.path.exists(S+f'exr/hi-{f}-fill.exr'):continue
            c=json.load(open(S+f'exr/hi-{f}.json'))['c'];y=film(bloom(compose(exr(S+f'exr/hi-{f}-fill.exr'),0,exr(S+f'exr/hi-{f}-s{k}of36.exr'),t)))
            if fl:y=y[:,::-1].copy();c=[[1-c[z][0],c[z][1]] for z in(1,0,3,2)]
            q=A+f'art/{n}-{f}-fine.avif';save(np.clip(warp(y,S+'cap3/reader.png',c),0,1),q,56);print(q,os.path.getsize(q)//1024)
    for f in('desk','port'):
        if not os.path.exists(S+f'exr/hi-{f}-fill.exr'):print('waiting',f);continue
        J=json.load(open(S+f'exr/hi-{f}.json'));F=exr(S+f'exr/hi-{f}-fill.exr');C=exr(S+f'exr/hi-{f}-candles.exr')
        for i,k in((0,0),(17,17),(33,33),(43,None)):
            t=i/35*.86 if i<=35 else 1;y=film(bloom(compose(F,C,exr(S+f'exr/hi-{f}-s{k}of36.exr') if k is not None else None,t)))
            if i:q=A+f'day/{f}/fine-{i}.avif';save(y,q,54);print(q,os.path.getsize(q)//1024)
            else:q=A+f'art/day-{f}-fine.avif';save(warp(y,S+'cap3/fri-am.png',J['c']),q,58);print(q,os.path.getsize(q)//1024)
            if i==43:q=A+f'art/night-{f}-fine.avif';save(warp(y,S+'cap3/fri-gate.png',J['c']),q,56);print(q,os.path.getsize(q)//1024)
if what=='books':
    def up(im,w,h): return im if im.size==(w,h) else im.resize((w,h),Image.LANCZOS)
    for f,(w,h) in(('desk',(1920,1080)),('port',(1000,1100))):
        a=np.asarray(up(Image.open(S+f'look/free-{f}.png').convert('RGB'),w,h)).astype(np.float32)/255
        z=warp(a,S+'cap3/reader.png',json.load(open(S+f'exr/free-{f}.json'))['c'],.98);save(z,A+f'art/free-{f}.avif',58)
        if f=='desk':save(z,A+'art/free-desk.jpg',jpg=True)
    for f,(w,h) in(('desk',(1920,900)),('port',(1000,1000))):
        a=np.asarray(up(Image.open(S+f'look/set-{f}.png').convert('RGB'),w,h)).astype(np.float32)/255;save(a,A+f'art/set-{f}.avif',58)
        if f=='desk':save(a,A+'art/set-desk.jpg',jpg=True)
    for f,(w,h) in(('desk',(1300,1500)),('port',(1000,1160))):
        p=S+f'look/desk-{f}.png'
        if not os.path.exists(p):continue
        a=np.asarray(up(Image.open(p).convert('RGB'),w,h)).astype(np.float32)/255
        z=warp(a,S+'cap3/flat.png',json.load(open(S+f'exr/flatd-{f}.json'))['c'],.96);save(z,A+f'art/flat-{f}.avif',56)
        if f=='desk':save(z,A+'art/flat-desk.jpg',jpg=True)
if what=='board':
    i=Image.open(S+'look/panel.png').convert('RGBA');i=i.crop(i.getbbox()).resize((1200,900),Image.LANCZOS);save(i,A+'art/board.avif',62)
    # the same leather as the Kedusha page, made to repeat
    import cv2
    a=np.asarray(Image.open(S+'stone/d-ash-desk.png').convert('L').resize((1920,1180),Image.LANCZOS)).astype(np.float32)/255
    n,ov=300,70;t=a[20:20+n+ov,900:900+n+ov];t=t-cv2.GaussianBlur(t,(0,0),9);w=np.linspace(0,1,ov,dtype=np.float32);w=w*w*(3-2*w);k=np.sqrt(w*w+(1-w)**2)
    x=t[:,:n].copy();x[:,:ov]=(t[:,:ov]*w+t[:,n:n+ov]*(1-w))/k
    o=x[:n].copy();o[:ov]=(x[:ov]*w[:,None]+x[n:n+ov]*(1-w)[:,None])/k[:,None]
    o=o/o.std()*.0095;o=np.array([23,17,11],np.float32)/255+o[...,None]*np.array([1.05,.9,.7],np.float32);save(np.clip(o,0,1),A+'art/grain.avif',60);print('board',os.path.getsize(A+'art/board.avif')//1024,'grain',os.path.getsize(A+'art/grain.avif')//1024)
if what=='slate':
    for w in('ash','sef'):
        for f,(W,H) in(('desk',(1920,1180)),('port',(1000,1940))):
            p=S+f'stone/d-{w}-{f}.png'
            if not os.path.exists(p):print('no',p);continue
            i=np.asarray(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS),np.float32)/255;g=np.clip((i[...,0]-i[...,2]-.16)/.16,0,1)[...,None];i=i*g*np.array([1.04,1,.94],np.float32)+(1-g)*i**1.16*np.array([1.06,.88,.70],np.float32);save(np.clip(i,0,1),A+f'art/{w}-{f}.avif',52);print(w,f,os.path.getsize(A+f'art/{w}-{f}.avif')//1024)
            if f=='desk':save(i,A+f'art/{w}-desk.jpg',jpg=True)
if what=='small':
    os.makedirs(A+'num/small',exist_ok=True);tot=0
    for n in range(1,31):
        q=A+f'num/small/{n}.avif';save(Image.open(S+f'num/{n}.png').convert('RGBA').resize((300,240),Image.LANCZOS),q,50);tot+=os.path.getsize(q)
    print('small',tot//1024)
